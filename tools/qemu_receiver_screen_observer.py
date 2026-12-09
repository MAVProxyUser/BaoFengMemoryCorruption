#!/usr/bin/env python3
"""Receive the CPS-only screen observer through the native .049 modem path."""
import argparse,hashlib,json,socket,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
sys.path.insert(0,str(R/'tools'))
from qemu_runtime import machine,read_mem,word
sys.path.insert(0,str(ROOT/'tools'))
from receiver_screen_observer import decode
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 raw=(a.bundle/'dmr-records.bin').read_bytes();assert len(raw)==1776
 env={'DM32_SPINOR':a.spinor.resolve(),'DM32_DMR_LINK_BIND':41201,'DM32_DMR_LINK_PEER':41202,'DM32_MODEM_LOG':(a.out/'modem.log').resolve()}
 with machine(ROOT/'firmware/dm32-01.01.049-emulator.bin',a.out/'qemu.log',env)as(c,serial):
  before=(read_mem(c,0x18006000,3072),read_mem(c,0x56000,552),word(c,0x426c4));c.send_packet('c')
  with socket.socket(socket.AF_INET,socket.SOCK_DGRAM)as tx:
   for n in [*range(64),64,64,64,64,*range(65,148)]:tx.sendto(b'DMR2'+struct.pack('>I',145525000)+bytes([1,0,6 if n==64 else 7,12])+raw[n*12:n*12+12]+bytes(12),('127.0.0.1',41201));time.sleep(.06)
  time.sleep(1)
  with socket.create_connection(('127.0.0.1',serial))as port:
   port.settimeout(4);port.sendall(b'PSEARCH');reply=b''
   while len(reply)<72:
    part=port.recv(72-len(reply))
    if not part:break
    reply+=part
   port.sendall(b'E')
  c.sock.sendall(b'\x03');c.read_packet();after=(read_mem(c,0x18006000,3072),read_mem(c,0x56000,552),word(c,0x426c4));r=decode(reply);r.update(boundary='native stock receive and CPS paths; debugger reads only',bitmap_unchanged=before[0]==after[0],resident_unchanged=before[1]==after[1],idle_unchanged=before[2]==after[2],cps_restored=word(c,0x18000a88)==0x302b72c)
 r['passed']=r['valid']and all(r[k]for k in ('bitmap_unchanged','resident_unchanged','idle_unchanged','cps_restored'));(a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));return 0 if r['passed']else 1
if __name__=='__main__':raise SystemExit(main())
