#!/usr/bin/env python3
"""Load a finite one-hop transmit job into the source radio over channel 8."""
import argparse,json,subprocess,sys,os,shutil
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--fire',action='store_true');p.add_argument('--device',default=os.environ.get('BLADERF_DEVICE'));p.add_argument('--bladerf-cli',default=os.environ.get('BLADERF_CLI') or shutil.which('bladeRF-cli') or str(ROOT/'dependencies/bladerf-host/build/output/bladeRF-cli'));p.add_argument('--gain',type=int,default=45);a=p.parse_args();
 if not a.device:p.error('--device or BLADERF_DEVICE is required')
 a.out.mkdir(parents=True,exist_ok=False)
 layout=json.loads((a.bundle/'manifest.json').read_text());assert layout['frequency_hz']==144125000 and layout['destination']==123 and layout['max_hops']==1
 for name in layout.get('loads',['load-0','load-1','load-2']):
  cmd=[sys.executable,str(ROOT/'tools/transmit_iq.py'),str(a.bundle/name/'plan.json'),'--radio','bladerf','--bladerf-cli',a.bladerf_cli,'--device',a.device,'--frequency','145525000','--gain',str(a.gain),'--reps','1','--log',str(a.out/f'{name}.jsonl')]
  if a.fire:cmd.append('--fire')
  subprocess.run(cmd,check=True)
if __name__=='__main__':main()
