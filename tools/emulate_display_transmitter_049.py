#!/usr/bin/env python3
"""Observe an unmodified three-minute scheduler through natural QEMU boot."""
import argparse,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];R=ROOT
sys.path.insert(0,str(R/'tools'))
from qemu_runtime import machine,pause_after,read_mem,word
NAMES=['magic','phase','channel_index','display','packet','repeat','record','next_due','started','wait_until','completed','error','setup_result','records_queued','last_tick']
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=int,default=410);p.add_argument('--require-full-drain',action='store_true');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);r={'boundary':'natural boot, unmodified 18000-tick timer and genuine stock UI/TX queue; RF is not synthesized','samples':[]}
 env={'DM32_SPINOR':a.spinor.resolve(),'DM32_MODEM_LOG':(a.out/'modem.log').resolve()}
 with machine(a.bundle/'QEMU_ONLY_DO_NOT_FLASH.bin',a.out/'qemu.log',env) as(c,_):
  for i in range(a.seconds):
   pause_after(c,1);v=dict(zip(NAMES,struct.unpack('<15I',read_mem(c,0x18007400,60))));v['os_tick']=word(c,0x426d0);v['frequency_hz']=word(c,0x3e1dc)*10;r['samples'].append(v)
   if i%15==0 or v['error']:print(json.dumps(v),flush=True)
   if v['completed']>=2 or v['error']:break
  r['final']=v;r['native_start_passed']=any(x['started']==18000 and x['frequency_hz']==144125000 and x['records_queued']>=50 for x in r['samples']);r['full_modem_drain_passed']=v['completed']>=2 and not v['error'] and v['records_queued']==14*151;r['passed']=r['full_modem_drain_passed'] if a.require_full_drain else r['native_start_passed']
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'passed':r['passed'],'final':v},indent=2));raise SystemExit(0 if r['passed'] else 1)
if __name__=='__main__':main()
