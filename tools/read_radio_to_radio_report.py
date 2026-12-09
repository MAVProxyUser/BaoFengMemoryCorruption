#!/usr/bin/env python3
"""Read the finite one-hop job report from the source radio's stock CPS port."""
import argparse,json,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();s=Port(a.port)
 try:
  s.write(b'PSEARCH');head=s.read(8,3);raw=head+s.read(24,3) if head==b'\x06HOPDBG1' else head
 finally:s.close()
 r={'reply_hex':raw.hex()}
 if len(raw)==32 and raw[:8]==b'\x06HOPDBG1':
  r.update(zip(('phase','queued','data_fnv','rx_10hz','tx_10hz','reserved'),struct.unpack('<6I',raw[8:])))
  r['phase_name']={0:'awaiting validation',1:'channel switch scheduled',2:'streaming',3:'all records queued',4:'staged-data hash rejected',5:'frequency guard rejected',6:'staging-only preflight passed',7:'stock call setup rejected'}.get(r['phase'],'unknown')
  r['data_fnv_hex']=f"{r['data_fnv']:08x}"
 else:r['error']='no complete one-hop report'
 a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
 if 'error' in r:raise SystemExit(1)
if __name__=='__main__':main()
