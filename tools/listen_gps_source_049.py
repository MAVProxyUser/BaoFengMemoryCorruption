#!/usr/bin/env python3
"""Passively observe GPS returns received by the original radio; sends no bytes."""
import argparse,datetime,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
TAG=b'\x06GPS049$';SIZE=576
FIELDS='magic phase next record repeat batches queued error setup tick headers blocks replies rx_blocks rx_mask rx_source'.split()
def decode(raw):
 if len(raw)!=SIZE or raw[:8]!=TAG:return None
 v=raw[8:];s=dict(zip(FIELDS,struct.unpack('<16I',v[:64])))
 if s['magic']!=0x31515347:return None
 s.update(nmea=v[224:352].split(b'\0')[0].decode('ascii','replace'),last_tick=struct.unpack_from('<I',v,352)[0],crc_errors=struct.unpack_from('<I',v,356)[0]);s.update(dict(zip('screen_second rx_restores l2_control l2_sloton l2_txrx call_state call_aux queue_head queue_tail own_id rx_hz tx_hz'.split(),struct.unpack_from('<12I',v,364))));s.update(dict(zip('status_messages no_fix_messages latest_status status_changes'.split(),struct.unpack_from('<4I',v,412))));s.update(last_valid_nmea=v[428:556].split(b'\0')[0].decode('ascii','replace'),message_source=struct.unpack_from('<I',v,556)[0],last_valid_tick=struct.unpack_from('<I',v,560)[0],last_valid_source=struct.unpack_from('<I',v,564)[0]);return s

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=600);p.add_argument('--stop-after-replies',type=int,default=0);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True);port=Port(a.port);buf=b'';end=time.monotonic()+a.seconds;last=None;n=0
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
     n+=1;log.write(json.dumps({'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'state':s})+'\n');log.flush();key=tuple(s[k]for k in ('phase','batches','error','replies','nmea'))
     if key!=last:print(json.dumps({k:s[k]for k in ('tick','phase','batches','queued','error','headers','blocks','replies','nmea','crc_errors','rx_restores','l2_control','l2_sloton','l2_txrx','call_state','call_aux','own_id','status_messages','no_fix_messages','latest_status','status_changes','message_source','last_valid_nmea')}),flush=True);last=key
     if a.stop_after_replies and s['replies']>=a.stop_after_replies:return 0
 finally:port.close()
 return 0 if n else 1
if __name__=='__main__':raise SystemExit(main())
