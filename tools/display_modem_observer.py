#!/usr/bin/env python3
"""Install an OTA read-only MMIO sampler in the transmitter's optional idle hook."""
import argparse,json,struct,sys,tempfile
from pathlib import Path
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA
import compile_dmr_packet as L
import build_led_cps as P
from build_bitmap_screen_049 import compile_
from build_radio_to_radio_led import save_plan
sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
REGS=[0x11000100,0x11000104,0x11000108,0x11000110,0x11000114,0x11000118,0x1100011c,0x11000384,0x11000398,0x1100039c,0x11000400,0x11000404,0x11000408,0x11000418,0x1100041c,0x3c778,0x3c77c,0x3e1dc,0x3e1e0]
C=r'''#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define REPORT ((volatile u32*)0x56d00)
static const u32 regs[]={REGS};
void cps(const u8*p,u32 n){static const u8 tag[8]={6,'D','P','5','7','0','U','V'};u32 same=n==8;for(u32 i=0;same&&i<8;i++)if(p[i]!=tag[i])same=0;if(same){p=(const u8*)REPORT;n=4*(5+sizeof(regs)/4);}((void(*)(const void*,u32))0x0302b72c)(p,n);}
void poll(void){if(REPORT[0]!=0x314d5754)for(u32 i=0;i<5+sizeof(regs)/4;i++)REPORT[i]=0;u32 phase=W(0x18007404);REPORT[0]=0x314d5754;REPORT[1]=W(0x426d0);REPORT[2]=phase;if(phase==4||phase==5){REPORT[3]=REPORT[1];REPORT[4]=W(0x18007418);for(u32 i=0;i<sizeof(regs)/4;i++)REPORT[5+i]=W(regs[i]);}W(0x18000a88)=(u32)cps;}
'''
def main():
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='action',required=True);b=s.add_parser('build');b.add_argument('--out',type=Path,required=True);b.add_argument('--iq',action='store_true');q=s.add_parser('query');q.add_argument('--port',required=True);q.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.action=='query':
  port=Port(a.port)
  try:raw=port.exchange(b'PSEARCH',4*(5+len(REGS)),3);port.write(b'E')
  finally:port.close()
  r={'raw_hex':raw.hex(),'valid':len(raw)>=4*(5+len(REGS)) and raw[:4]==b'TWM1'}
  if r['valid']:
   v=struct.unpack('<'+'I'*(5+len(REGS)),raw[:4*(5+len(REGS))]);r.update(tick=v[1],phase=v[2],sample_tick=v[3],record=v[4],registers={hex(k):hex(x)for k,x in zip(REGS,v[5:])})
  a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));return
 with tempfile.TemporaryDirectory(prefix='dm32-modem-')as tmp:body,sym=compile_(Path(tmp),C.replace('REGS',','.join(hex(x)for x in REGS)))
 def install(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,0x56000)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(IDLE,sym['poll'])+bytes.fromhex('9014')
 first=install(0);code=install(STAGE+len(first))+body;assert len(code)<=742,len(code)
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER;p,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123);p.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,modem_observer={'registers':REGS,'report':0x56d00,'poll':sym['poll'],'purpose':'samples existing scheduler and modem registers; does not modify RF configuration or transmit queue'});save_plan(a.out,p,c,f,code,iq=a.iq)
if __name__=='__main__':main()
