#!/usr/bin/env python3
"""Deliver .049 decoded DMR records, then observe the natural UI and LCD GRAM."""
import argparse,hashlib,json,shutil,struct,subprocess,sys
from pathlib import Path
from build_led_049 import ROOT,BASE,BUFFER,COUNTER,IDLE,TICK,STAGE
from qemu_runtime import machine,pause_after,until,ok,put,reg,word,read_mem

def receive(c,folder):
 plan=json.loads((folder/'plan.json').read_text());raw=(folder/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)]
 saved=c.command('g');done=0x4f000;put(c,done,bytes.fromhex('3c78'));reg(c,89,0x80000000);reg(c,90,0x10000)
 oldid=word(c,0x33cd0);put(c,0x33cd0,struct.pack('<I',plan['dst']));put(c,0x3c5fe,read_mem(c,0x33cb1,1))
 def invoke(pc,f,kind):
  put(c,0x160004b0,f);reg(c,14,0x4e000);reg(c,15,done);reg(c,0,kind);reg(c,72,pc);until(c,done)
 warm=plan.get('warmup_blocks',0)
 for f in frames[:warm]:invoke(0x302542c,f,7)
 invoke(0x3024e28,frames[warm],6);trace=[]
 for i,f in enumerate(frames[warm+1:]):
  before=word(c,COUNTER);invoke(0x302542c,f,7);trace.append({'block':i,'before':before,'after':word(c,COUNTER)})
 assert word(c,IDLE)==STAGE;assert read_mem(c,STAGE,len(bytes.fromhex(plan['staged_hex'])))==bytes.fromhex(plan['staged_hex'])
 put(c,0x33cd0,struct.pack('<I',oldid));ok(c,'G'+saved)
 return {'frame_bytes_sha256':plan['frame_bytes_sha256'],'trace':trace}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.049-emulator.bin');p.add_argument('--packet',type=Path,required=True);p.add_argument('--after-bitmap',type=Path,help='first receive this complete bitmap bundle, then replace it');p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);plan=json.loads((a.packet/'plan.json').read_text());layout=plan['qr_payload'];body=(a.packet/'resident-code.bin').read_bytes();gram=a.out.resolve()/'gram.raw'
 r={'firmware':plan['firmware'],'boundary':'decoded RXBUF; genuine stock handlers; natural idle and UI callbacks','image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest()}
 with machine(a.image,a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin','DM32_GRAMDUMP':gram,'DM32_GRAMQUIET':20}) as (c,_):
  pause_after(c,2)
  if a.after_bitmap:
   bm=json.loads((a.after_bitmap/'manifest.json').read_text());r['bitmap_receive']=[]
   for name in bm['messages']:
    r['bitmap_receive'].append(receive(c,a.after_bitmap/name));pause_after(c,.3)
    if name!='activate':assert word(c,IDLE)==0,'bitmap loader did not finish'
   pause_after(c,2);r['bitmap_draws_before_replace']=word(c,bm['layout']['draw_count']);assert r['bitmap_draws_before_replace']>0
  if gram.exists():shutil.copyfile(gram,a.out/'before.raw')
  r['receive']=receive(c,a.packet);until(c,layout['poll']);samples=[]
  for _ in range(8):
   pause_after(c,.5);samples.append({'tick':word(c,TICK),'draws':word(c,layout['draw_count']),'deferred_callback':word(c,layout['deferred_callback'])})
  r['samples']=samples;r['resident_matches']=read_mem(c,layout['resident'],len(body))==body;r['idle_hook']=word(c,IDLE)
  if 'restore_cps_tx' in layout:
   r['cps_transmit_callback']=word(c,0x18000a88);assert r['cps_transmit_callback']==layout['restore_cps_tx']
  if gram.exists():shutil.copyfile(gram,a.out/'after.raw')
 raw=(a.out/'after.raw').read_bytes();assert len(raw)==256*320*2
 bits=bytes.fromhex(layout['packed_hex']);size=layout['qr_size'];scale=layout['scale'];left=layout['left'];top=layout['top'];wrong=[]
 for y in range(-4*scale,(size+4)*scale):
  for x in range(-4*scale,(size+4)*scale):
   qx,qy=x//scale,y//scale;black=0<=qx<size and 0<=qy<size and bool(bits[(qy*size+qx)//8]&(1<<((qy*size+qx)%8)));want=0 if black else 65535;got=struct.unpack_from('<H',raw,2*((top+y)*256+left+x))[0]
   if got!=want:wrong.append((left+x,top+y,got,want))
 r['qr_pixel_mismatches']=len(wrong);r['first_pixel_mismatches']=wrong[:8];r['screen_sha256']=hashlib.sha256(raw).hexdigest();r['passed']=r['resident_matches'] and samples[-1]['draws']>0 and not wrong
 for n in ('before','after'):
  if (a.out/(n+'.raw')).exists():subprocess.run([sys.executable,str(ROOT/'tools/render_framebuffer.py'),'--scale','2',str(a.out/(n+'.raw')),str(a.out/(n+'.png'))],check=True,stdout=subprocess.DEVNULL)
 import zxingcpp
 from PIL import Image
 r['decoded_urls']=[x.text for x in zxingcpp.read_barcodes(Image.open(a.out/'after.png'))];r['passed']=r['passed'] and r['decoded_urls']==[layout['url']]
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ('receive','bitmap_receive','samples')},indent=2));assert r['passed']
if __name__=='__main__':main()
