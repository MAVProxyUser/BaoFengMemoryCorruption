#!/usr/bin/env python3
"""Read an RF-installed bitmap resident's CPS status response."""
import argparse,json,struct,time
from pathlib import Path
from cps_client import Port,printable

def decode(raw):
 if len(raw)!=52 or raw[:4]!=b'\x06BMP':return {'valid':False,'reply_hex':raw.hex(),'reply_ascii':printable(raw)}
 actual,expected,draws,idle,deferred,tick=struct.unpack('<6I',raw[8:32])
 return {'valid':True,'firmware_suffix':raw[4:7].decode('ascii'),'actual_fnv':f'{actual:08x}','expected_fnv':f'{expected:08x}','bitmap_matches':actual==expected,'draws':draws,'idle_hook':hex(idle),'deferred_callback':hex(deferred),'tick':tick,'chunk_fnv':[f'{v:08x}' for v in struct.unpack('<5I',raw[32:52])],'reply_hex':raw.hex()}
def query_socket(c,port,timeout=4):
 import serial
 s=serial.serial_for_url('socket://127.0.0.1:'+str(port),115200,timeout=.05)
 c.send_packet('c')
 try:
  s.reset_input_buffer();s.write(b'PSEARCH');s.flush();raw=bytearray();deadline=time.monotonic()+timeout
  while len(raw)<52 and time.monotonic()<deadline:raw.extend(s.read(52-len(raw)))
  return decode(bytes(raw))
 finally:s.close();c.sock.sendall(b'\x03');c.read_packet()

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path);p.add_argument('--timeout',type=float,default=3);a=p.parse_args();s=Port(a.port)
 try:raw=s.exchange(b'PSEARCH',52,a.timeout)
 finally:s.close()
 r=decode(raw)
 if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps(r,indent=2));raise SystemExit(0 if r['valid'] else 1)
if __name__=='__main__':main()
