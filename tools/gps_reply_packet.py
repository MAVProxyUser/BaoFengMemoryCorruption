#!/usr/bin/env python3
"""Build and decode an ordinary, bounded APRS/GPS reply DMR message."""
import argparse,hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
sys.path.insert(0,str(R/'lib'))
import dmr_packets as D
PREFIX=bytes.fromhex('0000000012277e277e')
def validate(raw):
 b=raw.strip();body,check=b[1:].rsplit(b'*',1)
 if not b.startswith((b'$GPRMC,',b'$GNRMC,',b'$BDRMC,')) or len(b)>120:raise ValueError('expected a bounded RMC sentence')
 crc=0
 for v in body:crc^=v
 if len(check)!=2 or int(check,16)!=crc:raise ValueError('NMEA checksum mismatch')
 fields=body.decode('ascii').split(',')
 if len(fields)<10 or fields[2]!='A':raise ValueError('RMC does not contain a valid fix')
 if len(fields[3])>12 or len(fields[5])>13:raise ValueError('coordinate field exceeds ordinary NMEA bounds')
 return b+b'\r\n',{'utc':fields[1],'latitude':fields[3]+fields[4],'longitude':fields[5]+fields[6],'date':fields[9]}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--nmea',type=Path,required=True);p.add_argument('--reply-to',type=int,required=True);p.add_argument('--source-id',type=int,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();sentence,fix=validate(a.nmea.read_bytes());blocks=D.split_blocks(D.build_payload_P(PREFIX+sentence));records=[D.build_confirmed_header(len(blocks),a.reply_to,a.source_id,group=False)]+[D.make_confirmed_block(b,i)for i,b in enumerate(blocks)];raw=b''.join(records);a.out.mkdir(parents=True,exist_ok=False);(a.out/'dmr-records.bin').write_bytes(raw);(a.out/'manifest.json').write_text(json.dumps({'boundary':'ordinary data-message encoder; native GPS query and RF return remain to be validated','destination':a.reply_to,'source':a.source_id,'confirmed_blocks':len(blocks),'sha256':hashlib.sha256(raw).hexdigest(),'nmea':sentence.decode(),'fix':fix},indent=2)+'\n');print(json.dumps(fix,indent=2))
if __name__=='__main__':main()
