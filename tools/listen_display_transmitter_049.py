#!/usr/bin/env python3
"""Passively record sender telemetry; sends no serial bytes and enters no CPS session."""
import argparse,datetime,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
FIELDS='magic phase channel_index display packet repeat record next_due started wait_until completed error setup_result records_queued last_tick channel rx_hz tx_hz destination source group cc slot screen_second channel_count beeps prng configured_source'.split()
TAG=b'\x06TWS049!';SIZE=120
def decode(raw):
 if len(raw)!=SIZE or raw[:8]!=TAG:return None
 s=dict(zip(FIELDS,struct.unpack('<28I',raw[8:])))
 return s if s['magic']==0x31535754 else None
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=600);p.add_argument('--stop-after-batches',type=int,default=0);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True);port=Port(a.port);buf=b'';end=time.monotonic()+a.seconds;last=None;n=0
 try:
  with a.out.open('x')as log:
   while time.monotonic()<end:
    buf+=port.read(4096,min(.5,max(0,end-time.monotonic())))
    while True:
     i=buf.find(TAG)
     if i<0:buf=buf[-7:];break
     if len(buf)<i+SIZE:buf=buf[i:];break
     raw=buf[i:i+SIZE];buf=buf[i+SIZE:];s=decode(raw)
     if s is None:continue
     n+=1;row={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'state':s};log.write(json.dumps(row)+'\n');log.flush();key=tuple(s[k]for k in ('phase','display','packet','repeat','completed','error'))
     if key!=last:print(json.dumps({k:s[k]for k in ('last_tick','phase','channel','display','packet','repeat','record','completed','error','records_queued')}),flush=True);last=key
     if a.stop_after_batches and s['phase']==1 and s['completed']>=a.stop_after_batches:return 0
 finally:port.close()
 return 0 if n else 1
if __name__=='__main__':raise SystemExit(main())
