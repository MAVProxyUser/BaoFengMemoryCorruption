#!/usr/bin/env python3
"""Trace the stock APRS field decoder and popup's real stack copy in QEMU."""
import argparse,json,struct
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,put,reg,until,read_mem,read_all_regs,word
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--content',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
 data=a.content.read_bytes();done=0x4f000;top=0x48000
 with machine(ROOT/'firmware/dm32-01.01.032-emulator.bin',a.out.with_suffix('.qemu.log')) as (c,_):
  put(c,done,bytes.fromhex('3c78'));reg(c,89,0x80000000);reg(c,90,0x10000)
  # Same bytes/offset supplied by the ordinary APRS receive path. The genuine
  # decoder, comma scanner and memcpy produce the stored record.
  put(c,0x3f83c,data[5:]+bytes(128));put(c,0x3e694,bytes(128))
  for n,v in [(14,top),(15,done),(0,1234502),(1,0x3f83c),(2,min(len(data)-5,67)),(3,0x3e694),(72,0x305ca5c)]:reg(c,n,v)
  until(c,done);length=read_all_regs(c)['r0'];record=read_mem(c,0x3e694,length)
  # Run the real popup prologue, comma scanning and overflowing field copy.
  for n,v in [(14,top),(15,done),(72,0x3062970)]:reg(c,n,v)
  until(c,0x30629aa);before=read_all_regs(c);dst=before['r0'];src=before['r1'];n=before['r2'];sp=before['r14']
  saved_before=read_mem(c,sp+100,36);until(c,0x30629ae);saved_after=read_mem(c,sp+100,36)
  r={'boundary':'stock decoded APRS display bytes, no RF PHY modeled','content_hex':data.hex(),'record_length':length,'record_hex':record.hex(),'copy_pc':0x30629aa,'destination':dst,'source':src,'length':n,'frame_sp':sp,'saved_registers_before':saved_before.hex(),'saved_registers_after':saved_after.hex(),'saved_pc':word(c,sp+132),'field_to_saved_r4':20,'field_to_saved_r15':52}
 a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
