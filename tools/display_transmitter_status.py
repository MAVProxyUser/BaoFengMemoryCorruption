#!/usr/bin/env python3
"""Build an OTA, RAM-only scheduler observer, or read its CPS report."""
import argparse,json,struct,sys,tempfile
from pathlib import Path
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA
import compile_dmr_packet as L
import build_led_cps as P
from build_bitmap_screen_049 import compile_
from build_radio_to_radio_led import save_plan
sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
FIELDS='magic phase channel_index display packet repeat record next_due started wait_until completed error setup_result records_queued last_tick channel rx_hz tx_hz destination source group cc slot screen_second channel_count beeps prng configured_source'.split()
C='''#include <stdint.h>
void poll(const unsigned char *p,uint32_t n){static const unsigned char expected[8]={6,'D','P','5','7','0','U','V'};unsigned same=n==8;for(unsigned i=0;same&&i<8;i++)if(p[i]!=expected[i])same=0;if(same){p=(const unsigned char*)0x18007400;n=60;}((void(*)(const void*,uint32_t))0x0302b72c)(p,n);}
'''
def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True);b=sub.add_parser('build');b.add_argument('--out',type=Path,required=True);b.add_argument('--iq',action='store_true');q=sub.add_parser('query');q.add_argument('--port',required=True);q.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.action=='query':
  port=Port(a.port)
  try:raw=port.exchange(b'PSEARCH',120,3);port.write(b'E')
  finally:port.close()
  if raw.startswith(b'\x06TWS049!'):raw=raw[8:]
  r={'raw_hex':raw.hex(),'valid':len(raw)>=60 and raw[:4]==b'TWS1'}
  if r['valid']:r['state']=dict(zip(FIELDS,struct.unpack('<'+'I'*min(len(FIELDS),len(raw)//4),raw[:4*min(len(FIELDS),len(raw)//4)])))
  a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));return
 with tempfile.TemporaryDirectory(prefix='dm32-status-') as tmp:body,symbols=compile_(Path(tmp),C)
 def installer(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,0x56000)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(0x18000a88,symbols['poll'])+bytes.fromhex('9014')
 first=installer(0);code=installer(STAGE+len(first))+body;assert len(code)<=742
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
 plan,content,frames=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123)
 plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,scheduler_observer={'state':0x18007400,'bytes':60,'resident':0x56000,'wrapper':symbols['poll'],'purpose':'read scheduler state; no flash write, timer change, or queued-packet injection'})
 save_plan(a.out,plan,content,frames,code,iq=a.iq)
if __name__=='__main__':main()
