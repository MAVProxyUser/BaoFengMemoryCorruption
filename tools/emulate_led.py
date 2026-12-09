#!/usr/bin/env python3
"""Observe sustained LED phases after complete decoded-RX delivery in QEMU."""
import argparse,hashlib,json
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,pause_after,word,read_mem,ok
from qemu_runtime import receiver
from build_led_cps import build,IDLE,RESIDENT,COUNT
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,required=True);p.add_argument('--plan',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 plan=json.loads(a.plan.read_text());raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];code,body,layout=build();assert code==(a.plan.parent/'rx-installer.bin').read_bytes()
 result={'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'layout':layout,'boundary':'Complete stock decoded RX handlers; physical LED visibility is a separate hardware observation.'}
 with machine(a.image,a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin'}) as (c,serial):
  pause_after(c,4);saved=c.command('g');result['trace']=receiver(c,[raw[i:i+12] for i in range(0,len(raw),12)],plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved)
  samples=[]
  for _ in range(30):
   pause_after(c,.2);samples.append({'tick':word(c,0x42408),'counter':word(c,COUNT),'gpio_b_dr':word(c,0x14100000)})
  result.update(samples=samples,idle_hook=word(c,IDLE),resident_matches=read_mem(c,RESIDENT,len(body))==body)
 phases=[s['gpio_b_dr']&3 for s in samples];expected=[1+((s['tick']>>7)&1) for s in samples]
 # Other stock tasks also update LEDs. Preserve those interleaved samples and
 # require a long-running, overwhelmingly matching tick-derived sequence.
 matches=[x==y for x,y in zip(phases,expected)];valid=[x for x,ok_ in zip(phases,matches) if ok_];changes=sum(x!=y for x,y in zip(valid,valid[1:]));result['observed_phase_changes']=changes;result['phase_matches_expected']=matches;result['other_stock_led_samples']=[s for s,ok_ in zip(samples,matches) if not ok_]
 result['passed']=result['resident_matches'] and result['idle_hook']==RESIDENT and set(valid)=={1,2} and sum(matches)>=27 and changes>=3 and samples[-1]['tick']-samples[0]['tick']>=500 and samples[-1]['counter']>samples[0]['counter']>0
 (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ('passed','idle_hook','resident_matches','observed_phase_changes')},indent=2))
 if not result['passed']:raise SystemExit(1)
if __name__=='__main__':main()
