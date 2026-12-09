#!/usr/bin/env python3
"""Send the hash-identified stock .049 update through the vendor bootloader."""
import argparse,binascii,datetime,hashlib,json,math,sys
from pathlib import Path
import serial
ROOT=Path(__file__).resolve().parents[1]
EXPECTED='03107b6f600e7fa95105af8324cff349c0f17fe30db249c14d11e79baa8da97a'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.049-update.bin');p.add_argument('--port',required=True);p.add_argument('--log',type=Path,required=True);p.add_argument('--flash',action='store_true');a=p.parse_args();raw=a.image.read_bytes();body=raw[256:];digest=hashlib.sha256(raw).hexdigest()
 if digest!=EXPECTED or raw[:9]!=b'BFUV32-V2' or b'DM32.01.01.049' not in body:raise SystemExit('Expected the bundled stock DM32.01.01.049 vendor update')
 report={'firmware':'DM32.01.01.049','sha256':digest,'container_bytes':len(raw),'application_bytes':len(body),'port':a.port,'blocks':math.ceil(len(body)/1024),'flashing':a.flash,'protocol_reference':'https://github.com/rogerclarkmelbourne/DM32/blob/main/python/DM32_firmware_loader.py'}
 print(json.dumps(report,indent=2),flush=True)
 if not a.flash:return
 a.log.parent.mkdir(parents=True,exist_ok=True)
 with a.log.open('x') as log:
  def event(**kw):log.write(json.dumps({'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),**kw})+'\n');log.flush()
  s=serial.Serial(port=None,baudrate=115200,timeout=.5);s.port=a.port;s.rts=False;s.dtr=False;s.open()
  def expect(data):
   got=s.read(len(data))
   if got!=data:raise RuntimeError('bootloader reply '+got.hex()+' != '+data.hex())
  def exchange(send,receive):s.write(send);s.flush();expect(receive)
  def crc(data):return binascii.crc_hqx(data,0).to_bytes(2,'big')
  try:
   event(event='begin',**report);exchange(b'R',b'\x06');exchange(bytes.fromhex('4d00000001'),bytes.fromhex('4d0109'));exchange(b'\x06',b'BFUV32-V2');exchange(bytes.fromhex('4500000000'),b'\x06');exchange(b'1',b'C');exchange(b'\x01',b'C')
   metadata=(b'OpenDM32\0'+str(len(raw)).encode()).ljust(128,b'\0');s.timeout=20;exchange(b'\x00\xff'+metadata+crc(metadata),b'\x06C');s.timeout=2;event(event='erase_acknowledged')
   for number,off in enumerate(range(0,len(body),1024),1):
    block=body[off:off+1024].ljust(1024,b'\0');exchange(b'\x02',b'C');n=number&255;exchange(bytes([n,255-n])+block+crc(block),b'\x06')
    if number%32==0 or off+1024>=len(body):event(event='progress',acknowledged_blocks=number);print(f'{number}/{report["blocks"]} blocks',flush=True)
   s.write(b'\x04');s.flush();event(event='complete',reboot_command_sent=True)
  except BaseException as exc:event(event='error',error=str(exc));raise
  finally:s.close()
 print('Update sent. Power-cycle normally, release the bootloader buttons, and verify .049 on the radio.',flush=True)
if __name__=='__main__':main()
