#!/usr/bin/env python3
"""Decode and verify an APRS packet's actual DMR records."""
import argparse,json
from pathlib import Path
from compile_dmr_packet import A,C,BUFFER,sha
def inspect(packet,code=False):
 packet=Path(packet);plan=json.loads((packet/'plan.json').read_text());raw=(packet/'dmr-records.bin').read_bytes();frames=[raw[i:i+12] for i in range(0,len(raw),12)];warm=plan.get('warmup_blocks',0);h=frames[warm];blocks=frames[warm+1:];data=b''.join(b[2:] for b in blocks)
 checks={'record_alignment':len(raw)%12==0,'frames_sha256':sha(raw)==plan['frame_bytes_sha256'],'header_matches':h.hex()==plan['header_hex'],'header_crc16':int.from_bytes(h[10:],'big')==C.crc16_ccitt(h[:10],init=0,mask=0x3333),'declared_blocks':h[8]&127==len(blocks),'crc9':all((b[0]>>1)==i and (((b[0]&1)<<8)|b[1])==A.block_crc9(b[2:],i) for i,b in enumerate(blocks)),'crc32':int.from_bytes(data[-4:],'little')==A.payload_crc32(data[:-4]),'ordinary_reassembly':len(data)<=810,'message_file':data==(packet/'dmr-message.bin').read_bytes(),'content_file':(packet/'aprs-content.bin').read_bytes()==bytes.fromhex(plan['content_hex']) and data.startswith(bytes.fromhex(plan['content_hex']))}
 import packet_code as PC
 machine=PC.annotate(packet/'plan.json',plan) if code else None
 return {'machine_code':machine,'passed':all(checks.values()),'header_hex':h.hex(),'frame_bytes_sha256':sha(raw),'dpf':h[0]&15,'sap':h[1]>>4,'group':bool(h[0]&128),'destination':int.from_bytes(h[2:5],'big'),'source':int.from_bytes(h[5:8],'big'),'sequence':(h[9]>>4)&7,'warmup_records':warm,'data_blocks':len(blocks),'message_bytes':len(data),'checks':checks,'message_sha256':sha(data),'blocks':[{'dbsn':i,'record':warm+1+i,'crc9':((b[0]&1)<<8)|b[1],'wire':b.hex(),'destination':BUFFER+i*10,'data':b[2:].hex(),'meaning':PC.block_notes(plan,i*10,10,machine),'ascii':''.join(chr(x) if 32<=x<127 else '.' for x in b[2:])} for i,b in enumerate(blocks)]}
def render(r):
 from inspect_dmr_packet import header_layout
 rows=header_layout()+[f"Header {r['header_hex']}: DPF={r['dpf']} SAP={r['sap']} private={not r['group']} destination={r['destination']} source={r['source']} sequence={r['sequence']} blocks={r['data_blocks']}",f"Acquisition records={r['warmup_records']}; message bytes={r['message_bytes']}; checks={r['checks']}",'DBSN RECORD CRC9 WIRE (12 bytes)          RAM       DATA ASCII']
 rows.extend(f"{b['dbsn']:03d}  {b['record']:03d}    {b['crc9']:03x}  {b['wire']} {b['destination']:08x}  |{b['ascii']}| {b['meaning']}" for b in r['blocks'])
 if r.get('machine_code'):
  from packet_code import render_code
  rows+=['',render_code(r['machine_code']).rstrip()]
 return '\n'.join(rows)+'\n'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('packet',type=Path);p.add_argument('--out',type=Path);p.add_argument('--code',action='store_true');a=p.parse_args();r=inspect(a.packet,code=a.code)
 if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n')
 print(render(r),end='')
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
