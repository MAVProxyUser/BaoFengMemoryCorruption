#!/usr/bin/env python3
"""Decode a recorded packet plan, validate its CRCs, and trace sequential copies."""
import argparse, hashlib, json, struct
from pathlib import Path
import compile_dmr_packet as L

def frame_path(path):
    return path.with_name(path.name.removesuffix('plan.json')+'dmr-records.bin')

def read_plan(path):
    meta=json.loads(path.read_text()); raw=frame_path(path).read_bytes()
    if len(raw)%12: raise ValueError('partial 12-byte record')
    if hashlib.sha256(raw).hexdigest()!=meta['frame_bytes_sha256']: raise ValueError('frame hash mismatch')
    frames=[raw[i:i+12] for i in range(0,len(raw),12)]
    kinds=meta.get('frame_kinds')
    if kinds is None:
        per=1+meta['sent_blocks_per_copy']
        kinds=['DATA_HEAD' if i%per==0 else '1/2_DATA' for i in range(len(frames))]
    if len(kinds)!=len(frames): raise ValueError('frame-kind count mismatch')
    return meta,frames,kinds

def printable(raw): return ''.join(chr(c) if 32<=c<127 else '.' for c in raw)

def burst_fields(record,kind,cc=1):
    encoded=L.C.bptc_encode(record)
    burst=L.C.build_data_burst(encoded,kind,cc,'MS')
    recovered=burst[:98]+burst[166:264]
    if L.C.bptc_decode(recovered)!=record:raise ValueError('BPTC roundtrip differs')
    return {'bits':len(burst),'left98':burst[:98].to01(),'slot_first10':burst[98:108].to01(),
            'sync48_hex':burst[108:156].tobytes().hex(),'slot_last10':burst[156:166].to01(),
            'right98':burst[166:].to01(),'burst_hex':burst.tobytes().hex()}

def inspect(path,code=False):
    meta,frames,kinds=read_plan(path); groups=[]; current=None; warm=[]
    for wire,(f,kind) in enumerate(zip(frames,kinds)):
        if kind=='DATA_HEAD':
            crc=int.from_bytes(f[10:],'big')
            current={'wire_index':wire,'hex':f.hex(),'ascii':printable(f),'group':bool(f[0]&128),
                     'response_requested':bool(f[0]&64),'dpf':f[0]&15,'sap':f[1]>>4,
                     'destination':int.from_bytes(f[2:5],'big'),'source':int.from_bytes(f[5:8],'big'),
                     'first_try':bool(f[8]&128),'declared_blocks':f[8]&127,'send_seq':(f[9]>>4)&7,
                     'pad_octets':((f[0]&16)<<0)|(f[1]&15),'resynchronize':bool(f[9]&128),'fragment_seq':f[9]&15,'header_crc16':f'{crc:04x}','header_crc_ok':crc==L.C.crc16_ccitt(f[:10],init=0,mask=0x3333),'blocks':[]}
            groups.append(current)
        elif kind=='1/2_DATA':
            n=f[0]>>1; crc=((f[0]&1)<<8)|f[1]
            b={'wire_index':wire,'dbsn':n,'crc9':f'{crc:03x}','crc9_ok':crc==L.A.block_crc9(f[2:],n),'hex':f.hex(),'data_hex':f[2:].hex(),'ascii':printable(f[2:])}
            (current['blocks'] if current is not None else warm).append(b)
        else: raise ValueError('unsupported record type '+kind)
    for g in groups:
        blocks=g['blocks']; data=b''.join(bytes.fromhex(b['data_hex']) for b in blocks)
        sequential=[b['dbsn'] for b in blocks]==list(range(len(blocks)))
        g['sequential']=sequential;g['payload_sha256']=L.sha(data)
        g['complete']=sequential and len(blocks)==g['declared_blocks']
        g['payload_crc32_ok']=(int.from_bytes(data[-4:],'little')==L.A.payload_crc32(data[:-4])) if g['complete'] and len(data)>=4 else None
        # This is deliberately only the ordinary, complete first-pass path.
        # Firmware's F=0 retry/missing-block behavior needs its real state.
        if not(g['first_try'] and sequential): continue
        offset=0
        for b in blocks:
            dst=(meta.get('prefix_write_start',L.BUFFER)+offset)&0xffffffff; raw=bytes.fromhex(b['data_hex'])
            b['copy_address']=f'0x{dst:08x}';b['copy_length']=len(raw)
            counter=meta.get('counter_and_adjacent_write_start',L.COUNTER)
            if dst<=counter and dst+len(raw)>=counter+4:
                offset=struct.unpack_from('<I',raw,counter-dst)[0]
                b['overwritten_counter']=f'0x{offset:08x}'
            offset=(offset+len(raw))&0xffffffff
            b['counter_after']=f'0x{offset:08x}'
    import packet_code as PC
    machine=PC.annotate(path,meta) if code else None
    for g in groups:
        for b in g['blocks']:b['meaning']=PC.block_notes(meta,b['dbsn']*10,10,machine)
    valid=all(g['header_crc_ok'] and all(b['crc9_ok'] for b in g['blocks']) and g['payload_crc32_ok'] is not False for g in groups) and all(b['crc9_ok'] for b in warm)
    return {'schema':'dm32-packet-inspect/1','plan':str(path),'frame_bytes_sha256':meta['frame_bytes_sha256'],
            'color_code':meta['cc'],'warmup_records':len(warm),'warmup_crc9_ok':all(b['crc9_ok'] for b in warm),
            'target':f"0x{meta['target']:08x}",'staged_address':None if meta.get('staged_address') is None else f"0x{meta['staged_address']:08x}",
            'staged_length':len(bytes.fromhex(meta.get('staged_hex',''))),'machine_code':machine,'messages':groups,'passed':valid}

def header_layout():
    return ['Confirmed-data header (12 decoded bytes):',
      '  +00 GI:7 A:6 reserved:5 PAD[4]:4 DPF:3..0',
      '  +01 SAP:7..4 PAD[3:0]:3..0',
      '  +02..04 destination ID (big-endian u24)',
      '  +05..07 source ID (big-endian u24)',
      '  +08 F:7 blocks-to-follow:6..0',
      '  +09 resynchronize:7 send-sequence:6..4 fragment-sequence:3..0',
      '  +10..11 CRC16 (big-endian, confirmed-data mask 0x3333)',
      'Confirmed half-rate block: +00 DBSN:7..1 CRC9[8]:0; +01 CRC9[7:0]; +02..11 data[10].']

def render(r):
    lines=[f"Plan: {r['plan']}",f"SHA256 frames12: {r['frame_bytes_sha256']}",f"CC={r['color_code']} acquisition={r['warmup_records']} target={r['target']} stage={r['staged_address']} bytes={r['staged_length']}"]
    lines += header_layout()
    for i,g in enumerate(r['messages']):
        lines += [f"Message {i}: {g['hex']} |{g['ascii']}|",f"  DPF={g['dpf']} SAP={g['sap']} GI={int(g['group'])} A={int(g['response_requested'])} DST={g['destination']} SRC={g['source']} F={int(g['first_try'])} NB={g['declared_blocks']} SEQ={g['send_seq']} PAD={g['pad_octets']} RESYNC={int(g['resynchronize'])} FRAG={g['fragment_seq']} CRC16={g['header_crc16']} valid={g['header_crc_ok']}",f"  complete={g['complete']} CRC32={g['payload_crc32_ok']} payloadSHA256={g['payload_sha256']}","  DBSN wire CRC9  twelve-byte record                 |data ASCII| copy address / result"]
        for b in g['blocks']:
            note=b.get('copy_address','retry-state-dependent')
            if 'overwritten_counter' in b:note+=' counter<-'+b['overwritten_counter']
            if 'counter_after' in b:note+=' next-offset='+b['counter_after']
            lines.append(f"  {b['dbsn']:3d} {b['wire_index']:4d} {b['crc9']} {' '.join(b['hex'][j:j+2] for j in range(0,24,2))} |{b['ascii']}| {note}{(' ; '+b['meaning']) if b.get('meaning') else ''}")
    lines.append(f"CRC checks passed: {r['passed']}")
    if r.get('machine_code'):
        from packet_code import render_code
        lines += ['',render_code(r['machine_code']).rstrip()]
    return '\n'.join(lines)+'\n'

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('plan',type=Path);p.add_argument('--json',action='store_true');p.add_argument('--code',action='store_true',help='disassemble identified CK803 regions at their execution addresses');p.add_argument('--out',type=Path);p.add_argument('--burst',type=int,help='zero-based transmitted record to expand into the 264 on-air bits');a=p.parse_args()
    r=inspect(a.plan,code=a.code)
    if a.burst is not None:
        m,f,k=read_plan(a.plan);r['selected_burst']=burst_fields(f[a.burst],k[a.burst],m['cc'])
    s=json.dumps(r,indent=2)+'\n' if a.json else render(r)+(json.dumps(r['selected_burst'],indent=2)+'\n' if 'selected_burst' in r else '')
    if a.out:a.out.write_text(s)
    else:print(s,end='')
    if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
