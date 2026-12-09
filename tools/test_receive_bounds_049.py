#!/usr/bin/env python3
"""Execute bounds-patch boundary cases and the real .049 LED RX sequence in QEMU."""
import argparse,json,struct
from pathlib import Path
from qemu_runtime import machine,put,reg,word,read_mem,read_all_regs,until,pause_after,ok
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--build',type=Path,required=True);p.add_argument('--aprs-packet',type=Path,default=ROOT/'payloads/aprs-led');p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);manifest=json.loads((a.build/'manifest.json').read_text());rows=[]
 with machine(a.build/'QEMU_ONLY_DO_NOT_FLASH.bin',a.out/'qemu.log',{'DM32_SPINOR':a.spinor.resolve()})as(c,_):
  done=0x4f000;sp=0x4e000;src=0x4d000;dst=0x4c000;put(c,done,bytes.fromhex('3c78'));reg(c,89,0x80000000);reg(c,90,0x10000)
  def invoke(pc,args,end=done,stack=sp):
   reg(c,14,stack);reg(c,15,done)
   for n,v in enumerate(args):reg(c,n,v)
   reg(c,72,pc);until(c,end)
  put(c,src,b'A'*128)
  # Execute the actual patched branch instructions; rejected blocks jump to
  # the stock handler epilogue, before any subsequent counter/CRC operation.
  for site in [0x30254c6,0x3025510,0x30258f4]:
   for off,n,accepted in [(0,10,True),(790,10,True),(799,1,True),(800,0,True),(800,1,False),(791,10,False),(0xffffffff,10,False),(0,0xffffffff,False)]:
    put(c,0x3c2b6,b'Z'*810);put(c,0x3c5e0,struct.pack('<I',off));put(c,0x3be8c,b'\x00');put(c,0x3c606,b'\x01');before=read_mem(c,0x3c2b6,810)
    invoke(site,[(0x3c2b6+off)&0xffffffff,src,n],site+4 if accepted else 0x3025ad0)
    got=read_mem(c,0x3c2b6,810);assert got==(before[:off]+b'A'*n+before[off+n:] if accepted else before)
    if not accepted:assert word(c,0x3c5e0)==0 and read_mem(c,0x3c606,1)==b'\0'
    rows.append({'site':hex(site),'offset':off,'length':n,'accepted':accepted})
  for site,cap in [(0x305d49c,67),(0x3063692,19),(0x306371e,19)]:
   for n in (0,cap,cap+1,0xffffffff):
    put(c,dst,b'Z'*100);invoke(site,[dst,src,n],site+4);copied=n if n<=cap else 0;assert read_mem(c,dst,100)==b'A'*copied+b'\0'+b'Z'*(99-copied);rows.append({'site':hex(site),'length':n,'copied':copied})
  for n in [70,71,120,65535]:
   invoke(0x3062ca4,[src,n],0x3062cac if n<=70 else done)
   if n<=70:assert word(c,sp-136+8)==src
   rows.append({'site':'APRS store entry','length':n,'accepted':n<=70})
  # The measured compact APRS exploit through the actual .049 decoder and
  # popup prologue: the saved-register frame must survive the latitude copy.
  content=(ROOT/'payloads/aprs-led/aprs-content.bin').read_bytes()
  put(c,0x3fac8,content[5:]+bytes(128));put(c,0x3e920,bytes(128))
  invoke(0x305d458,[1234510,0x3fac8,min(len(content)-5,67),0x3e920])
  record_length=read_all_regs(c)['r0']
  invoke(0x3063658,[],0x3063692)
  regs=read_all_regs(c);frame=regs['r14'];saved=read_mem(c,frame+100,36);field=regs['r0'];field_length=regs['r2'];until(c,0x3063696)
  assert read_mem(c,frame+100,36)==saved and read_mem(c,field,1)==b'\0' and field_length>19
  rows.append({'site':'real APRS decoder and popup','record_length':record_length,'field_length':field_length,'saved_registers_unchanged':True})

  raw=(ROOT/'payloads/led-049/dmr-records.bin').read_bytes();frames=[raw[i:i+12]for i in range(0,len(raw),12)];plan=json.loads((ROOT/'payloads/led-049/plan.json').read_text());put(c,0x33cd0,struct.pack('<I',plan['dst']));put(c,0x3c5fe,read_mem(c,0x33cb1,1));put(c,0x426c4,bytes(4));trace=[]
  for i,f in enumerate(frames):
   put(c,0x160004b0,f);invoke(0x3024e28 if i==64 else 0x302542c,[6 if i==64 else 7]);trace.append(word(c,0x3c5e0))
  assert word(c,0x426c4)==0 and max(trace)<=800 and trace[-1]==0
 with machine(a.build/'QEMU_ONLY_DO_NOT_FLASH.bin',a.out/'aprs-natural.log',{'DM32_SPINOR':a.spinor.resolve()})as(c,_):
  pause_after(c,3);saved=c.command('g');done=0x4f000;put(c,done,bytes.fromhex('3c78'));reg(c,89,0x80000000);reg(c,90,0x10000);oldid=word(c,0x33cd0);put(c,0x33cd0,struct.pack('<I',123));put(c,0x3c5fe,read_mem(c,0x33cb1,1))
  raw=(a.aprs_packet/'dmr-records.bin').read_bytes();frames=[raw[i:i+12]for i in range(0,len(raw),12)]
  for i,f in enumerate(frames):
   put(c,0x160004b0,f)
   for n,v in [(14,0x4e000),(15,done),(0,6 if i==64 else 7),(72,0x3024e28 if i==64 else 0x302542c)]:reg(c,n,v)
   until(c,done)
  put(c,0x33cd0,struct.pack('<I',oldid));ok(c,'G'+saved);until(c,0x3063658);ret=read_all_regs(c)['r15'];until(c,ret);samples=[]
  for _ in range(4):pause_after(c,.4);samples.append({'tick':word(c,0x426d0),'idle_hook':word(c,0x426c4)})
  assert samples[-1]['tick']>samples[0]['tick'] and all(x['idle_hook']==0 for x in samples)
  natural={'boundary':'genuine decoded-DMR handlers, native scheduler, complete APRS popup and return','popup_return':hex(ret),'samples':samples,'passed':True}
 report={'passed':True,'boundary':'QEMU executes patched stock instructions; direct ABI boundary fixtures plus genuine DMR receive handlers','application_sha256':manifest['application_sha256'],'boundary_cases':rows,'aprs_natural_scheduler':natural,'led_packet_counter_trace':trace,'idle_hook':0,'rf_hardware_test':False};(a.out/'result.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS:',len(rows),'boundary cases and full LED receive packet')
if __name__=='__main__':main()
