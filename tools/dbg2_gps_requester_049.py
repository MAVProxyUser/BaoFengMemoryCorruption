#!/usr/bin/env python3
"""Read the instrumented GPS requester's native receive state without CPS."""
import argparse,datetime,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from dbg2 import Link,Dbg
from listen_gps_source_049 import decode,TAG
def snapshot(d):
 raw=struct.pack('<142I',*d.readw(0x18007400,142));lower=d.readw(0x18007800,15)
 return {'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'state':decode(TAG+raw),'dispatch':{'total':lower[0],'types':lower[1:9],'last_status':lower[9],'radio_flags':lower[10],'call_flags':lower[11],'wire_hex':struct.pack('<3I',*lower[12:]).hex()},'modem_status':d.readw(0x3beb0,1)[0],'receive_state':d.readw(0x3be8c,8),'call_state':d.readw(0x3ba38,8),'channel_config':d.readw(0x33cac,10),'l2_registers':d.readw(0x11000380,8),'rf_readback':{f'{n:02x}':d.readw(0x18007d2c+2*n,1,2)[0]for n in(0x0c,0x62,0x65,0x67)}}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=0);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True);l=Link(a.port,timeout=2,retries=5);d=Dbg(l,chunk=32)
 try:
  assert d.ping()==b'UCOS-DBG1';end=time.monotonic()+a.seconds
  with a.out.open('x')as f:
   while True:
    r=snapshot(d);f.write(json.dumps(r)+'\n');f.flush();print(json.dumps({'state':{k:r['state'][k]for k in('phase','headers','blocks','status_messages','queued','error')},'dispatch':r['dispatch']}),flush=True)
    if time.monotonic()>=end:break
    time.sleep(.5)
 finally:l.close()
if __name__=='__main__':main()
