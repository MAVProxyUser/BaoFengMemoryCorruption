#!/usr/bin/env python3
"""Run a screen candidate through stock decoded RX and the natural UI task."""
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
from qemu_runtime import machine,state
from qemu_runtime import ROOT,read_mem,word,ok,pause_after
from qemu_runtime import receiver,cps_query
from build_lcd_pwned import build,DRAWS,DRAW_TCB,PHASE,DEFCB

# RGB565 pixels of the stock .032 font rendering PWNED at row 290, column 6.
# Established from the visually inspected pristine-stock GRAM capture.
PWNED_PIXELS_SHA256='46023c4d0cacf2e002704dd54cb7d90ab3c8ed09337ea786d67cc482bae6977a'
def screen_text_hash(path):
 raw=path.read_bytes()
 if len(raw)!=256*320*2:return None
 return hashlib.sha256(b''.join(raw[(y*256+6)*2:(y*256+66)*2] for y in range(290,314))).hexdigest()

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--image',type=Path,required=True);ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 plan=json.loads(a.plan.read_text());raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)]
 code,body,layout=build();gram=a.out.resolve()/'gram.raw';r={'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'layout':layout,'plan_frame_sha256':plan['frame_bytes_sha256']}
 assert (a.plan.parent/'rx-installer.bin').read_bytes()==code
 env={'DM32_GRAMDUMP':gram,'DM32_GRAMQUIET':50,'DM32_GRAMSEQ':1,'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin'}
 with machine(a.image,a.out/'qemu.log',env) as (c,serial):
  pause_after(c,4);r['before']=state(c)
  if gram.exists():shutil.copyfile(gram,a.out/'before.raw')
  saved=c.command('g');r['trace']=receiver(c,frames,plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved)
  r['samples']=[]
  for _ in range(8):
   pause_after(c,.65);r['samples'].append({'state':state(c),'draws':word(c,DRAWS),'draw_tcb':word(c,DRAW_TCB),'phase':word(c,PHASE),'defcb':word(c,DEFCB)})
  r['resident_matches']=read_mem(c,layout['resident'],len(body))==body
  if gram.exists():shutil.copyfile(gram,a.out/'after.raw')
  r['cps_reply_hex']=cps_query(c,serial).hex()
  tcb=word(c,DRAW_TCB);r['draw_tcb']=tcb
  if tcb:
   name=word(c,tcb+0x20);r['draw_task_name']=read_mem(c,name,32).split(b'\0')[0].decode('ascii','replace')
  r['screen_text_sha256']=screen_text_hash(a.out/'after.raw') if (a.out/'after.raw').exists() else None
  r['screen_text_matches']=r['screen_text_sha256']==PWNED_PIXELS_SHA256
  r['passed']=r['resident_matches'] and r['samples'][-1]['draws']>1 and r['cps_reply_hex']=='06524345464c4147' and r['screen_text_matches']
 for name in ('before','after'):
  if (a.out/(name+'.raw')).exists():subprocess.run([sys.executable,str(ROOT/'tools/render_framebuffer.py'),'--scale','2',str(a.out/(name+'.raw')),str(a.out/(name+'.png'))],check=True,stdout=subprocess.DEVNULL)
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r.get(k) for k in ('passed','resident_matches','draw_task_name','draw_tcb','cps_reply_hex')},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
