#!/usr/bin/env python3
"""Receive all bitmap messages in .049 QEMU and compare the complete visible LCD."""
import argparse,hashlib,json,shutil,struct,subprocess,sys
from pathlib import Path
from build_led_049 import ROOT,IDLE,TICK,STAGE
from qemu_runtime import machine,pause_after,until,word,read_mem,read_all_regs
from emulate_display_049 import receive

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.049-emulator.bin');p.add_argument('--bundle',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);m=json.loads((a.bundle/'manifest.json').read_text());layout=m['layout'];body=(a.bundle/'resident-code.bin').read_bytes();pixels=(a.bundle/'screen-grey2.bin').read_bytes();gram=a.out.resolve()/'gram.raw';r={'firmware':m['firmware'],'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'bitmap_sha256':hashlib.sha256(pixels).hexdigest(),'boundary':'decoded RXBUF; genuine stock handlers; natural idle and UI callbacks','messages':[]}
 with machine(a.image,a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin','DM32_GRAMDUMP':gram,'DM32_GRAMQUIET':20}) as (c,serial):
  pause_after(c,2)
  if gram.exists():shutil.copyfile(gram,a.out/'before.raw')
  for name in m['messages'][:-1]:
   folder=a.bundle/name;p=json.loads((folder/'plan.json').read_text());r['messages'].append(receive(c,folder));pause_after(c,.2);q=p['screen_load']
   for attempt in range(8):
    if word(c,IDLE)==0:break
    pause_after(c,.2)
   if word(c,IDLE)!=0:raise RuntimeError('loader did not return: '+json.dumps(read_all_regs(c))+' idle='+hex(word(c,IDLE)))
   got=read_mem(c,q['address'],q['length']);assert hashlib.sha256(got).hexdigest()==q['sha256'];assert word(c,IDLE)==0;print(name,'received and copied',flush=True)
  r['image_matches_before_activation']=read_mem(c,layout['image_address'],len(pixels))==pixels;assert r['image_matches_before_activation'];r['messages'].append(receive(c,a.bundle/m['messages'][-1]));pause_after(c,.2);samples=[]
  for _ in range(8):pause_after(c,.5);samples.append({'tick':word(c,TICK),'draws':word(c,layout['draw_count']),'observed_hash':word(c,layout['observed_hash'])})
  r['samples']=samples;r['resident_matches']=read_mem(c,layout['resident'],len(body))==body;r['idle_hook']=word(c,IDLE)
  # CPS opens its own UI. Preserve the visible artwork before entering that mode.
  if gram.exists():shutil.copyfile(gram,a.out/'after.raw')
  if 'cps_wrapper' in layout:
   from query_bitmap_status import query_socket
   r['cps_status']=query_socket(c,serial)
 raw=(a.out/'after.raw').read_bytes();assert len(raw)==256*320*2;wrong=[]
 for y in range(320):
  for x in range(240):
   i=((2*y+1)//5)*96+(2*x+1)//5;v=((pixels[i//4]>>((i&3)*2))&3)*85;want=((v>>3)<<11)|((v>>2)<<5)|(v>>3);got=struct.unpack_from('<H',raw,2*(y*256+x))[0]
   if got!=want:wrong.append((x,y,got,want))
 r['pixel_mismatches']=len(wrong);r['first_pixel_mismatches']=wrong[:8];r['screen_sha256']=hashlib.sha256(raw).hexdigest();r['passed']=('cps_status' not in r or r['cps_status'].get('bitmap_matches') is True) and r['resident_matches'] and samples[-1]['draws']>0 and samples[-1]['observed_hash']==layout['image_fnv'] and not wrong
 for n in ('before','after'):
  if (a.out/(n+'.raw')).exists():subprocess.run([sys.executable,str(ROOT/'tools/render_framebuffer.py'),'--scale','2',str(a.out/(n+'.raw')),str(a.out/(n+'.png'))],check=True,stdout=subprocess.DEVNULL)
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ('messages','samples')},indent=2));assert r['passed']
if __name__=='__main__':main()
