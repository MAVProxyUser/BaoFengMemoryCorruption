#!/usr/bin/env python3
"""Compare DSD-FME confirmed-data records with the measured .049 screen packets."""
import argparse,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('log',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--bitmap',type=Path,default=R/'payloads/bitmap-screen-049-status');p.add_argument('--qr',type=Path,default=R/'payloads/qr-screen-049-steady');a=p.parse_args();folders=[a.bitmap/n for n in ('load-00','load-01','load-02','load-03','load-04','activate')]+[a.qr];expected={}
 for f in folders:
  raw=(f/'dmr-records.bin').read_bytes()[-1008:];expected[f.name]=[raw[i+2:i+12]for i in range(12,1008,12)]
 if a.log.suffix=='.jsonl':
  records=[]
  for line in a.log.read_text().splitlines():
   item=json.loads(line)
   if item.get('direction')!='sender-to-receiver':continue
   b=bytes.fromhex(item['wire_hex'])
   if len(b)==36 and b[:4]==b'DMR2' and b[10] in (6,7):records.append(b[12:24] if b[10]==6 else b[14:24])
  boundary='two native QEMU modem endpoints; every ten-byte confirmed-block payload compared'
 else:
  records=[bytes.fromhex(''.join(re.findall(r'\[([0-9A-F]{2})\]',line)))for line in a.log.read_text(errors='replace').splitlines()if'DMR PDU Payload'in line]
  boundary='independent HackRF IQ decoded by DSD-FME; every ten-byte confirmed-block payload compared'
 packets=[]
 for i,h in enumerate(records):
  if len(h)!=12 or h[0]&15!=3 or h[1]>>4!=3 or h[8]&127!=83:continue
  got=records[i+1:i+84];scores={name:sum(x==y for x,y in zip(got,want))for name,want in expected.items()};name=max(scores,key=scores.get);packets.append({'header_hex':h.hex(),'group':bool(h[0]&128),'destination':int.from_bytes(h[2:5],'big'),'source':int.from_bytes(h[5:8],'big'),'send_sequence':h[9]>>4&7,'best_payload':name,'matching_blocks':scores[name],'complete':got==expected[name],'decoded_data_sha256':hashlib.sha256(b''.join(got)).hexdigest()})
 r={'boundary':boundary,'decoded_records':len(records),'packets':packets,'complete_payloads':sorted({x['best_payload']for x in packets if x['complete']})};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
