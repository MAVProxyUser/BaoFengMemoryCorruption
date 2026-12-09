#!/usr/bin/env python3
"""Validate GPS/status messages independently decoded from captured RF by DSD-FME."""
import argparse,hashlib,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'lib'))
import dmr_packets as D
def decode(path):
 current=None;messages=[];headers=[];incomplete=[];pdus=0
 for lineno,line in enumerate(path.read_text(errors='replace').splitlines(),1):
  if 'DMR PDU Payload' not in line:continue
  b=bytes.fromhex(''.join(re.findall(r'\[([0-9A-Fa-f]{2})\]',line)));pdus+=1
  if len(b)==12 and b[0]&15==3:
   n=b[8]&127;dst=int.from_bytes(b[2:5],'big');src=int.from_bytes(b[5:8],'big')
   want=D.build_confirmed_header(n,dst,src,group=bool(b[0]&128),sap=b[1]>>4,first_try=bool(b[8]&128),send_seq=b[9]>>4&7)
   if b!=want:continue
   if current and current['data']:incomplete.append({k:v for k,v in current.items()if k!='data'}|{'received_blocks':len(current['data'])})
   headers.append({'line':lineno,'source':src,'destination':dst,'blocks':n,'hex':b.hex()})
   current={'header_line':lineno,'source':src,'destination':dst,'blocks':n,'header_hex':b.hex(),'data':[]} if 0<n<=16 else None
  elif len(b)==10 and current:
   current['data'].append(b)
   if len(current['data'])!=current['blocks']:continue
   raw=b''.join(current.pop('data'));body=raw[9:-4].rstrip(b'\0');crc=D.payload_crc32(raw[:-4]);good=crc==int.from_bytes(raw[-4:],'little');nmea=body.strip().decode('ascii','replace');nmea_ok=False
   if body.startswith(b'$') and b'*'in body:
    text,check=body[1:].strip().rsplit(b'*',1);v=0
    for c in text:v^=c
    try:nmea_ok=len(check)==2 and int(check,16)==v
    except ValueError:pass
   messages.append(current|{'end_line':lineno,'payload_hex':raw.hex(),'payload_sha256':hashlib.sha256(raw).hexdigest(),'payload_crc32_valid':good,'nmea':nmea,'nmea_checksum_valid':nmea_ok});current=None
 if current and current['data']:incomplete.append({k:v for k,v in current.items()if k!='data'}|{'received_blocks':len(current['data'])})
 return {'boundary':'DSD-FME demodulated RF; header CRC16 and complete payload CRC32 independently checked; DSD-FME strips confirmed-block CRC9 bytes','pdu_count':pdus,'confirmed_headers':headers,'messages':messages,'incomplete_messages':incomplete,'valid_gps_status_messages':sum(m['payload_crc32_valid']and m['nmea_checksum_valid']for m in messages)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('log',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();r=decode(a.log);a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'pdu_count':r['pdu_count'],'headers':len(r['confirmed_headers']),'complete_messages':len(r['messages']),'valid_gps_status_messages':r['valid_gps_status_messages'],'status':[m['nmea']for m in r['messages']if m['payload_crc32_valid']]},indent=2))
if __name__=='__main__':main()
