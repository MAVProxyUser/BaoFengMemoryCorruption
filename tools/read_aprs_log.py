#!/usr/bin/env python3
"""Read the current APRS Info flash page through the stock CPS protocol."""
import argparse,json,sys,time
from pathlib import Path
from build_aprs_packet import ROOT,H,ReadOnly,sha
sys.path.insert(0,str(ROOT/'lib'))
import dm32_cps_common as C
import serial
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',default='/dev/cu.usbserial-2120');p.add_argument('--stock',action='store_true',help='find the APRS page using only stock CPS metadata reads');p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 blocks=None
 if not a.stock:
  l=ReadOnly(a.port);d=H.Dbg(l)
  try:m=d.peek(0x2fe48,256)
  finally:l.close()
  blocks=[i for i in range(1,256) if m[i]==1]
  if len(blocks)!=1:raise RuntimeError(f'APRS mapping is not unique: {blocks}')
  # Release only the debug UART owner; no application memory is changed.
  l=H.Link(a.port)
  try:H.Dbg(l).quiet(10000)
  finally:l.close()
 s=serial.Serial(port=None,baudrate=115200,timeout=3);s.port=a.port;s.rts=False;s.dtr=False;s.open()
 try:
  C.settle_after_open(s);model=C.handshake(s);firmware=C.decode_vframe(1,C.query_vframe(s,1));region=C.decode_vframe(10,C.query_vframe(s,10));C.enter_programming_mode(s)
  if a.stock:
   last=min(255,region['end_addr']//4096);blocks=[i for i in range(1,last+1) if C.read_logical_block_id(s,i*4096)==1]
   if len(blocks)!=1:raise RuntimeError(f'APRS CPS mapping is not unique: {blocks}')
  addr=blocks[0]*4096
  b=b''.join(C.read_memory(s,addr+i,256) for i in range(0,4096,256));s.write(b'E');s.flush()
 finally:s.close()
 (a.out/'aprs-log-sector.bin').write_bytes(b);count=int.from_bytes(b[:2],'little')
 r={'model':model,'firmware':firmware,'access':'stock CPS metadata and block reads' if a.stock else 'read-only mapping followed by stock CPS reads','physical_address':addr,'logical_tag':b[-1],'count':count,'sha256':sha(b),'records':[{'index':i,'hex':b[16+80*i:96+80*i].hex()} for i in range(min(count,50))]}
 (a.out/'log.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='records'},indent=2))
if __name__=='__main__':main()
