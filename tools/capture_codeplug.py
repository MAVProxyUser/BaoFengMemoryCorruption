#!/usr/bin/env python3
"""Privately capture the owned source radio's CPS region for faithful QEMU boot."""
import argparse,json,sys,hashlib
from pathlib import Path
import serial
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'lib'))
import dm32_cps_common as C
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);s=serial.Serial(port=None,baudrate=115200,timeout=3);s.port=a.port;s.rts=False;s.dtr=False;s.open()
 try:
  C.settle_after_open(s);model=C.handshake(s);region=C.decode_vframe(10,C.query_vframe(s,10));C.enter_programming_mode(s);end=region['end_addr']+1;assert end%4096==0
  for addr in range(0,end,4096):
   path=a.out/f'page-{addr:06x}.bin'
   if path.exists():assert path.stat().st_size==4096;continue
   b=b''.join(C.read_memory(s,addr+i,256) for i in range(0,4096,256));assert len(b)==4096;path.write_bytes(b)
   if addr%0x10000==0:print(f'{addr:06x}/{end:06x}',flush=True)
  s.write(b'E');s.flush()
 finally:s.close()
 raw=b''.join((a.out/f'page-{addr:06x}.bin').read_bytes() for addr in range(0,end,4096));b=bytearray((ROOT/'firmware/emulator-dataflash.bin').read_bytes());b[:end]=raw;image=a.out/'QEMU_ONLY_private_datachip.bin';image.write_bytes(b)
 (a.out/'manifest.json').write_text(json.dumps({'scope':'private read-only CPS capture from the authorized source radio; do not publish device data','model':model,'region':region,'captured_bytes':len(raw),'capture_sha256':hashlib.sha256(raw).hexdigest(),'qemu_image_sha256':hashlib.sha256(b).hexdigest()},indent=2)+'\n')
 print('Saved private QEMU data chip',image)
if __name__=='__main__':main()
