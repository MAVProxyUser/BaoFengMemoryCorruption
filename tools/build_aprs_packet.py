#!/usr/bin/env python3
"""Build ordinary APRS DMR packets and collect read-only dbg2 observations."""
import argparse, datetime, hashlib, json, struct, sys, time
from pathlib import Path
from compile_dmr_packet import A, encode_iq, ROOT
sys.path.insert(0,str(ROOT/'lib'))
import debuglink as H

ALLOWED={H.CMD[n] for n in ('PING','INFO','PEEK','READW','RDLIST','REGS','FAULT_GET')}
class ReadOnly(H.Link):
    def xfer(self,cmd,payload=b'',**kw):
        if cmd not in ALLOWED: raise RuntimeError('non-reading debugger command')
        return super().xfer(cmd,payload,**kw)
def sha(b):return hashlib.sha256(b).hexdigest()
def sentence(fields):
    body=b','.join(x if isinstance(x,bytes) else x.encode('ascii') for x in fields);s=0
    for x in body:s^=x
    return b'$'+body+b'*%02X\r\n'%s
def build(a):
    fields=['GPRMC','123519.00','A','4807.0380','N','01131.0020','E','000.0','000.0','081226','','','A']
    if a.compact:
        for i in range(1,13):fields[i]=''
    if a.field is not None:fields[a.field]=a.fill*a.length
    if a.field_hex is not None:
        if a.field is None:raise ValueError('--field-hex requires --field')
        fields[a.field]=bytes.fromhex(a.field_hex)
    content=bytes.fromhex('0000000012277e277e')+sentence(fields)
    if a.field is None and a.length:
        if a.length<len(content):raise ValueError('requested length shorter than complete NMEA sentence')
        content+= (a.fill.encode()*a.length)[:a.length-len(content)]
    if a.append:
        if len(content)>a.append_offset:raise ValueError('NMEA overlaps appended stage')
        content=content.ljust(a.append_offset,b'\0')+a.append.read_bytes()
    p=A.build_payload_P(content);blocks=A.split_blocks(p)
    if len(blocks)>=82:raise ValueError('ordinary APRS experiment must not reach reassembly counter overwrite')
    frames=[A.build_confirmed_header(len(blocks),a.dst,a.src,group=False,send_seq=a.seq)]
    frames += [A.make_confirmed_block(b,i) for i,b in enumerate(blocks)]
    header=frames[0]
    frames=[A.make_confirmed_block(bytes(10),i) for i in range(64)]+frames
    a.out.mkdir(parents=True,exist_ok=False)
    (a.out/'aprs-content.bin').write_bytes(content);(a.out/'dmr-message.bin').write_bytes(p)
    raw=b''.join(frames);(a.out/'dmr-records.bin').write_bytes(raw)
    plan=dict(schema='dm32-aprs-experiment/1',dst=a.dst,src=a.src,cc=1,send_seq=a.seq,
              content_length=len(content),message_length=len(p),sent_blocks_per_copy=len(blocks),
              header_hex=header.hex(),content_hex=content.hex(),frame_bytes_sha256=sha(raw),
              warmup_blocks=64,frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*len(blocks),
              field=a.field,field_length=len(fields[a.field]) if a.field is not None else None)
    if not a.no_iq:plan['iq']=encode_iq(plan,frames,a.out/'transmit.sc16q11','sc16q11',.65)
    (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
    print(json.dumps({k:v for k,v in plan.items() if k not in ('content_hex','iq','frame_kinds')},indent=2))
def snapshot(a):
    a.out.mkdir(parents=True,exist_ok=False);link=ReadOnly(a.port,timeout=2,retries=3)
    r={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'regions':{}}
    try:
        d=H.Dbg(link);r['info']=d.info();r['regs']=d.regs()
        regions=[('channel',0x33a40,0x60),('reassembly',0x3bfd4,0x3b0),('accumulator',0x3b834,0x270),('received_position',0x3e694,0x90),('compose',0x3ed78,0x330),('display',0x3f83c,0x300),('flash_map',0x2fe48,256)]
        if a.full:regions.insert(0,('ram',0x2f000,0x16000))
        for name,addr,n in regions:
            b=d.peek(addr,n);(a.out/(name+'.bin')).write_bytes(b)
            r['regions'][name]={'address':addr,'length':n,'sha256':sha(b)}
        r['fault_current_hex']=(d.fault_get(0) or b'').hex();r['fault_previous_hex']=(d.fault_get(1) or b'').hex()
        points=[(x,4) for x in (0x42408,0x3fc20,0x3e904,0x3fdbc,0x3e8b4,0x3fbd0,0x3fb24,0x423fc,0x423ec)]
        r['liveness_before']=d.rdlist(points);time.sleep(1.3);r['liveness_after']=d.rdlist(points)
        r['info_after']=d.info()
    finally:r['transport']=link.stats;link.close()
    (a.out/'snapshot.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'directory':str(a.out),'halt':r['info']['halt'],'fault_seq':r['info']['fault_seq'],'tick':r['info']['os_tick'],'tick_after':r['info_after']['os_tick'],'compose_length':int.from_bytes((a.out/'compose.bin').read_bytes()[:2],'little')},indent=2))
def stacks(a):
    a.out.mkdir(parents=True,exist_ok=False);link=ReadOnly(a.port,timeout=2,retries=3);r={}
    try:
        d=H.Dbg(link,chunk=500);r['info']=d.info();r['regs']=d.regs()
        for name,addr,n in [('menu_top',0x326c0,0x190),('isr_queue_stack',0x419b0,0x200),('led_tcb',0x3fb90,0x40),('led_stack',0x338c0,0x108)]:
            b=d.peek(addr,n);(a.out/(name+'.bin')).write_bytes(b);print(name,len(b),flush=True)
        r['fault_hex']=(d.fault_get() or b'').hex()
    finally:r['transport']=link.stats;link.close();(a.out/'snapshot.json').write_text(json.dumps(r,indent=2)+'\n')
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='command',required=True)
    q=s.add_parser('build');q.add_argument('--dst',type=int,default=123);q.add_argument('--no-iq',action='store_true');q.add_argument('--length',type=int,default=0);q.add_argument('--field',type=int,choices=range(1,13));q.add_argument('--fill',default='A');q.add_argument('--field-hex');q.add_argument('--compact',action='store_true');q.add_argument('--append',type=Path);q.add_argument('--append-offset',type=int,default=200);q.add_argument('--src',type=int,default=1234567);q.add_argument('--seq',type=int,default=0);q.add_argument('--out',type=Path,required=True)
    q=s.add_parser('snapshot');q.add_argument('--port',default='/dev/cu.usbserial-2120');q.add_argument('--full',action='store_true');q.add_argument('--out',type=Path,required=True)
    q=s.add_parser('stacks');q.add_argument('--port',default='/dev/cu.usbserial-2120');q.add_argument('--out',type=Path,required=True)
    a=p.parse_args();{'build':build,'snapshot':snapshot,'stacks':stacks}[a.command](a)
if __name__=='__main__':main()
