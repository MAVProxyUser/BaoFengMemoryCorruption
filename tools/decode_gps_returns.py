#!/usr/bin/env python3
"""Decode bounded confirmed GPS returns from a bidirectional DMR2 capture."""
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT;sys.path.insert(0,str(R/'lib'))
import dmr_packets as D
from gps_reply_packet import validate

def decode(path):
 current=None;out=[]
 for line in path.read_text().splitlines():
  row=json.loads(line)
  if row.get('direction')!='receiver-to-sender':continue
  wire=bytes.fromhex(row['wire_hex'])
  if len(wire)!=36 or wire[:4]!=b'DMR2' or wire[11]!=12:continue
  kind=wire[10];b=wire[12:24]
  if kind==6 and b[0]&15==3:
   n=b[8]&127;dst=int.from_bytes(b[2:5],'big');src=int.from_bytes(b[5:8],'big');expected=D.build_confirmed_header(n,dst,src,group=bool(b[0]&128),sap=b[1]>>4,first_try=bool(b[8]&128),send_seq=b[9]>>4&7)
   if b!=expected or not 0<n<=16:current=None;continue
   current={'header':b.hex(),'source':src,'destination':dst,'blocks':n,'start_ns':row.get('host_monotonic_ns'),'records':{}}
  elif kind==7 and current:
   seq=b[0]>>1
   if seq>=current['blocks']or D.make_confirmed_block(b[2:],seq)!=b:continue
   current['records'][seq]=b
   if len(current['records'])!=current['blocks']:continue
   data=b''.join(current['records'][i][2:]for i in range(current['blocks']));assert D.payload_crc32(data[:-4])==int.from_bytes(data[-4:],'little');body=data[9:-4].rstrip(b'\0');nmea=body.strip().decode('ascii');fix=None
   if body.startswith((b'$GPRMC,',b'$GNRMC,',b'$BDRMC,')):_,fix=validate(body)
   current.update(nmea=nmea,fix=fix,records=[current['records'][i].hex()for i in range(current['blocks'])],end_ns=row.get('host_monotonic_ns'),crc_checks_passed=True);out.append(current);current=None
 return out

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('capture',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();messages=decode(a.capture);a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps({'messages':messages,'valid_positions':sum(x['fix']is not None for x in messages)},indent=2)+'\n');print('Decoded',len(messages),'messages;',sum(x['fix']is not None for x in messages),'valid positions')
if __name__=='__main__':main()
