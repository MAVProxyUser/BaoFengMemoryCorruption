#!/usr/bin/env python3
"""Read-only physical-radio verification of the APRS LED candidate."""
import argparse,json,time
from pathlib import Path
from build_aprs_packet import H,ReadOnly,sha
from build_led_cps import resident,RESIDENT,IDLE,COUNT
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--port',default='/dev/cu.usbserial-2120');p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
 body,n,_=resident();body=body[:n];l=ReadOnly(a.port,timeout=2,retries=3);r={'expected_resident_sha256':sha(body),'samples':[]}
 try:
  d=H.Dbg(l);r['info']=d.info();r['idle_hook']=d.readw(IDLE,1)[0];r['resident_sha256']=sha(d.peek(RESIDENT,n));r['position_hex']=d.peek(0x3e694,80).hex();r['compose_length']=d.readw(0x3ed78,1,2)[0]
  for i in range(5):
   if i:time.sleep(.8)
   v=d.rdlist([(0x42408,4),(COUNT,4),(0x14100000,4),(0x3fc20,4)])
   r['samples'].append(dict(tick=v[0][3],counter=v[1][3],gpio=v[2][3],ui=v[3][3]))
  r['after_info']=d.info();r['passed']=r['idle_hook']==RESIDENT and r['resident_sha256']==r['expected_resident_sha256'] and r['samples'][-1]['counter']>r['samples'][0]['counter'] and r['samples'][-1]['tick']>r['samples'][0]['tick'] and {x['gpio']&3 for x in r['samples']}>={1,2}
 finally:r['transport']=l.stats;l.close();a.out.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps(r,indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
