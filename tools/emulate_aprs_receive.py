#!/usr/bin/env python3
"""Replay decoded APRS DMR blocks through the stock handlers and scheduler."""
import argparse,json,struct,hashlib
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import receiver
from qemu_runtime import ROOT,read_mem,read_all_regs,ok,word,pause_after,until
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--packet',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.032-emulator.bin');p.add_argument('--dataflash',type=Path,required=True,help='SPI data-flash image captured from the configured bench radio');p.add_argument('--break-popup',action='store_true');p.add_argument('--entry',type=lambda s:int(s,0));a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
 plan=json.loads((a.packet/'plan.json').read_text());raw=(a.packet/'dmr-records.bin').read_bytes();frames=[raw[i:i+12] for i in range(0,len(raw),12)]
 with machine(a.image,a.out.with_suffix('.qemu.log'),{'DM32_SPINOR':a.dataflash.resolve()}) as (c,_):
  pause_after(c,3);saved=c.command('g');r={'boundary':'decoded DMR RXBUF; genuine stock handlers and natural scheduler','image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'dataflash_sha256':hashlib.sha256(a.dataflash.read_bytes()).hexdigest(),'trace':receiver(c,frames,1,plan['warmup_blocks'])};ok(c,'G'+saved)
  if a.break_popup:
   until(c,0x3062970);r['popup_entry']=read_all_regs(c);r['record']=read_mem(c,0x3e694,110).hex();until(c,0x30629ae);r['after_copy']=read_all_regs(c);sp=r['after_copy']['r14'];r['saved_pc']=word(c,sp+132);r['saved_registers']=read_mem(c,sp+100,36).hex()
   if a.entry:
    ok(c,f'Z0,{a.entry:x},2');c.sock.settimeout(8)
    try:c.command('c');r['entry_reached']=read_all_regs(c)['pc']==a.entry
    except TimeoutError:
     c.sock.sendall(b'\x03');c.read_packet();r['entry_reached']=False
    finally:ok(c,f'z0,{a.entry:x},2')
    r['progress_regs']=read_all_regs(c)
    if r['entry_reached']:
     until(c,0x3047d02);r['idle_hook']=word(c,0x423fc);r['samples']=[]
     for _ in range(5):pause_after(c,.4);r['samples'].append({'tick':word(c,0x42408),'counter':word(c,0x43200),'gpio':word(c,0x14100000)})
  else:pause_after(c,3)
  r['compose']=read_mem(c,0x3ed78,0x120).hex();r['position']=read_mem(c,0x3e694,110).hex();r['tick']=word(c,0x42408)
 a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='trace'},indent=2))
if __name__=='__main__':main()
