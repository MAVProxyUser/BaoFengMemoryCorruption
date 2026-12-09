#!/usr/bin/env python3
"""Demodulate the independently recorded second-hop DMR data channel."""
import argparse,hashlib,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('capture',type=Path);p.add_argument('--start',type=float,default=0);p.add_argument('--end',type=float,default=50);p.add_argument('--expected-frames',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 subprocess.run([sys.executable,str(ROOT/'tools/iq_to_discriminator.py'),str(a.capture),'--start',str(a.start),'--end',str(a.end),'--out',str(a.out)],check=True)
 out=a.out.resolve();cmd=['docker','run','--rm','-v',str(out)+':/work','-w','/work','baofeng-dsd-fme:cb579258','-fs','-Z','-i','discriminator.wav','-o','null']
 with (out/'dsd.log').open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 (out/'command.json').write_text(json.dumps(cmd,indent=2)+'\n')
 if a.expected_frames:
  raw=a.expected_frames.read_bytes();assert len(raw)==1008
  expected=[raw[i:i+12] for i in range(0,len(raw),12)]
  lines=(out/'dsd.log').read_text().splitlines();observed=[bytes.fromhex(''.join(re.findall(r'\[([0-9A-F]{2})\]',line))) for line in lines if 'DMR PDU Payload' in line]
  start=observed.index(expected[0]) if expected[0] in observed else -1
  blocks=observed[start+1:start+84] if start>=0 else [];want=[x[2:] for x in expected[1:]]
  report={'exact_header_seen':start>=0,'confirmed_blocks':len(blocks),'expected_blocks':83,'all_block_payloads_equal':blocks==want,'decoded_payload_sha256':hashlib.sha256(b''.join(blocks)).hexdigest(),'expected_payload_sha256':hashlib.sha256(b''.join(want)).hexdigest(),'scope':'DSD-FME removes the two confirmed-block serial/CRC9 bytes; all ten data bytes are compared'}
  (out/'packet-comparison.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
  if not report['all_block_payloads_equal']:raise SystemExit('Decoded second-hop packet differs')
 print('Inspect',out/'dsd.log','for the received header, block count and payload bytes.')
if __name__=='__main__':main()
