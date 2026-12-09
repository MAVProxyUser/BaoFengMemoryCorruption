#!/usr/bin/env python3
"""Exercise .049 DBG2 reads and software entry to the unchanged vendor loader."""
import argparse,json,socket,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
sys.path[:0]=[str(R/'tools'),str(ROOT/'tools')]
from qemu_runtime import machine,read_mem,word
from dbg2 import Link,Dbg
def receive(s,n):
 b=b''
 while len(b)<n:
  p=s.recv(n-len(b))
  if not p:break
  b+=p
 return b
def main():
 p=argparse.ArgumentParser();p.add_argument('--build',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);result={'boundary':'DBG2 serial protocol and vendor loader handshake; debugger reads/control only'}
 with machine(a.build/'QEMU_ONLY_DO_NOT_FLASH.bin',a.out/'qemu.log',{'DM32_SPINOR':a.spinor.resolve()})as(c,port):
  c.send_packet('c');time.sleep(3);link=Link('socket://127.0.0.1:'+str(port),timeout=2,retries=5);d=Dbg(link)
  try:
   result['ping']=d.ping().decode();result['info']=d.info();result['tick']=d.readw(0x426d0,1)[0];result['rf_trace']=d.readw(0x18007c00,7);result['registers']=d.regs();assert result['ping']=='UCOS-DBG1' and result['rf_trace'][0]==0x39544652
   st,pl=link.xfer(0x5f,struct.pack('<I',0x544f4f42),retry=False);result['loader_command_status']=st;assert st==0 and not pl
  finally:link.close()
  time.sleep(2)
  with socket.create_connection(('127.0.0.1',port),timeout=5)as s:
   s.settimeout(5);s.sendall(b'R');r1=receive(s,1);s.sendall(b'M\0\0\0\1');r2=receive(s,3);s.sendall(b'\x06');r3=receive(s,9);result['loader_handshake']=[x.hex()for x in (r1,r2,r3)];assert(r1,r2,r3)==(b'\x06',b'M\x01\x09',b'BFUV32-V2')
 result['passed']=True;(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k]for k in ('passed','ping','tick','rf_trace','loader_handshake')},indent=2))
if __name__=='__main__':main()
