#!/usr/bin/env python3
"""Exercise the genuine .049 decoded-DMR handlers and natural idle callback."""
import argparse,json,struct,sys
from pathlib import Path
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,TICK,STAGE,RESIDENT,COUNT
sys.path.insert(0,str(RELEASE/'tools'))
from qemu_runtime import machine,pause_after,until,ok,put,reg,word,read_mem,read_all_regs

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.049-emulator.bin');p.add_argument('--dataflash',type=Path,default=ROOT/'firmware/emulator-dataflash.bin');p.add_argument('--packet',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();raw=(a.packet/'dmr-records.bin').read_bytes();frames=[raw[i:i+12] for i in range(0,len(raw),12)];plan=json.loads((a.packet/'plan.json').read_text());a.out.parent.mkdir(parents=True,exist_ok=True)
 with machine(a.image,a.out.with_suffix('.qemu.log'),{'DM32_SPINOR':a.dataflash.resolve()}) as (c,_):
  saved=c.command('g');done=0x4f000;put(c,done,bytes.fromhex('3c78'));reg(c,89,0x80000000);reg(c,90,0x10000)
  oldid=word(c,0x33cd0);put(c,0x33cd0,struct.pack('<I',plan['dst']));put(c,0x3c5fe,read_mem(c,0x33cb1,1))
  def invoke(pc,f,kind):
   put(c,0x160004b0,f);reg(c,14,0x4e000);reg(c,15,done);reg(c,0,kind);reg(c,72,pc);until(c,done)
  for f in frames[:64]:invoke(0x302542c,f,7)
  invoke(0x3024e28,frames[64],6);trace=[]
  for i,f in enumerate(frames[65:]):
   before=word(c,COUNTER);invoke(0x302542c,f,7);trace.append({'block':i,'before':before,'after':word(c,COUNTER)})
  assert word(c,IDLE)==STAGE,hex(word(c,IDLE));assert read_mem(c,STAGE,len(bytes.fromhex(plan['staged_hex'])))==bytes.fromhex(plan['staged_hex'])
  put(c,0x33cd0,struct.pack('<I',oldid));ok(c,'G'+saved);until(c,RESIDENT);samples=[]
  for _ in range(6):pause_after(c,.4);samples.append({'tick':word(c,TICK),'counter':word(c,COUNT),'gpio':word(c,0x14100000)})
  r={'firmware':plan['firmware'],'boundary':'decoded RXBUF, genuine header/block handlers and natural scheduler','frame_bytes_sha256':plan['frame_bytes_sha256'],'trace':trace,'idle_hook':word(c,IDLE),'resident_matches':read_mem(c,RESIDENT,(a.packet/'resident-code.bin').stat().st_size)==(a.packet/'resident-code.bin').read_bytes(),'samples':samples}
  r['passed']=r['idle_hook']==RESIDENT and r['resident_matches'] and samples[-1]['counter']>samples[0]['counter'] and {1,2}<={x['gpio']&3 for x in samples}
 a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='trace'},indent=2));assert r['passed']
if __name__=='__main__':main()
