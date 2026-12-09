#!/usr/bin/env python3
"""Reproduce any recorded packet-lab plan, optionally changing DMR addressing."""
import argparse,copy,json,shutil
from pathlib import Path
import compile_dmr_packet as L
from inspect_dmr_packet import read_plan,inspect

def rebuild(source,out,dst=None,src=None,seq=None,iq=None,amp=None):
    original,frames,kinds=read_plan(source);p=copy.deepcopy(original)
    if not inspect(source)['passed']:raise ValueError('source packet CRC failure')
    if dst is not None and not 0<dst<0x1000000:raise ValueError('destination must be 1..0xffffff')
    if src is not None and not 0<src<0x1000000:raise ValueError('source must be 1..0xffffff')
    if seq is not None and not 0<=seq<8:raise ValueError('sequence must be 0..7')
    for i,kind in enumerate(kinds):
        if kind!='DATA_HEAD':continue
        h=bytearray(frames[i][:10])
        if dst is not None:h[2:5]=dst.to_bytes(3,'big')
        if src is not None:h[5:8]=src.to_bytes(3,'big')
        if seq is not None:h[9]=(h[9]&0x8f)|(seq<<4)
        crc=L.C.crc16_ccitt(h,init=0,mask=0x3333);frames[i]=bytes(h)+crc.to_bytes(2,'big')
    for key,value in [('dst',dst),('src',src),('send_seq',seq)]:
        if value is not None:p[key]=value
    p['frame_kinds']=kinds;p['frame_bytes_sha256']=L.sha(b''.join(frames))
    recorded_iq=p.pop('iq',None);out.mkdir(parents=True,exist_ok=False)
    for name in ('dmr-message.bin','resident-code.bin'):
        q=source.parent/name
        if q.exists():
            if name=='dmr-message.bin' and L.sha(q.read_bytes())!=p['content_sha256']:raise ValueError('content hash mismatch')
            shutil.copy2(q,out/name)
    (out/'rx-installer.bin').write_bytes(bytes.fromhex(p.get('staged_hex','')))
    (out/'dmr-records.bin').write_bytes(b''.join(frames))
    if iq:
        if p['cc']!=1:raise ValueError('bundled IQ encoder supports color code 1')
        amplitude=amp if amp is not None else (recorded_iq or {}).get('amplitude',.9)
        p['iq']=L.encode_iq(p,frames,out/('transmit.'+iq),iq,amplitude);p['iq']['path']='transmit.'+iq
        if dst is src is seq is amp is None and recorded_iq and iq==recorded_iq['format']:
            if p['iq']['sha256']!=recorded_iq['sha256']:raise ValueError('exact IQ reproduction differs')
    p['reproduced_from']={'plan':str(source),'frame_bytes_sha256':original['frame_bytes_sha256']}
    (out/'plan.json').write_text(json.dumps(p,indent=2)+'\n')
    if not inspect(out/'plan.json')['passed']:raise ValueError('rebuilt packet CRC failure')
    return p
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('plan',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--dst',type=int);p.add_argument('--src',type=int);p.add_argument('--seq',type=int);p.add_argument('--iq',choices=['cs8','sc16q11']);p.add_argument('--amp',type=float)
    a=p.parse_args();r=rebuild(a.plan,a.out,a.dst,a.src,a.seq,a.iq,a.amp);print(json.dumps({'frames_sha256':r['frame_bytes_sha256'],'iq':r.get('iq')},indent=2))
if __name__=='__main__':main()
