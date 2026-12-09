#!/usr/bin/env python3
"""Read the stock CPS identity/version, then explicitly leave the CPS session."""
import argparse,datetime,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'lib'))
import serial
import dm32_cps_common as C
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 s=serial.Serial(port=None,baudrate=115200,timeout=3,exclusive=True);s.port=a.port;s.rts=False;s.dtr=False;s.open()
 try:
  C.settle_after_open(s);model=C.handshake(s);version=C.decode_vframe(1,C.query_vframe(s,1));s.write(b'E');s.flush()
 finally:s.close()
 r={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'model':model,'firmware':version,'responsive':True,'method':'stock CPS handshake, version read, explicit session exit'};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
