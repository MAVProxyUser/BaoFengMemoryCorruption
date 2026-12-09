#!/usr/bin/env python3
"""Build or query a one-use .049 CPS observer delivered by native DMR RX."""
import argparse,json,struct,sys,tempfile
from pathlib import Path
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA
import compile_dmr_packet as L
from build_bitmap_screen_049 import compile_
from build_radio_to_radio_led import save_plan
sys.path.insert(0,str(ROOT/'tools'))
from cps_client import Port
C=r'''#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
static u32 hash(u32 a,u32 n){const u8*p=(const u8*)a;u32 h=0x811c9dc5;while(n--)h=(h^*p++)*0x01000193;return h;}
void poll(const void*data,u32 n){u32 r[18];const u8*p=data;static const u8 stock[]={6,'D','P','5','7','0','U','V'};u32 same=n==8;for(u32 i=0;same&&i<8;i++)if(p[i]!=stock[i])same=0;
 if(same){r[0]=0x4f585206;r[1]=0x21393430;r[2]=hash(0x18006000,3072);r[3]=0x64056c60;r[4]=W(0x56f04);r[5]=W(0x426c4);r[6]=W(0x3e3f8);r[7]=W(0x426d0);r[8]=hash(0x56000,552);r[9]=W(0x3c5e0);r[10]=W(0x3c604);r[11]=W(0x33cac);for(u32 i=0;i<5;i++)r[12+i]=hash(0x18006000+i*640,i==4?512:640);r[17]=W(0x56000);data=r;n=sizeof(r);W(0x18000a88)=0x0302b72c;}
 ((void(*)(const void*,u32))0x0302b72c)(data,n);
}
'''
def decode(raw):
 r={'valid':len(raw)==72 and raw[:8]==b'\x06RXO049!','raw_hex':raw.hex()}
 if r['valid']:
  v=struct.unpack('<18I',raw);r.update(bitmap_fnv=f'{v[2]:08x}',expected_fnv=f'{v[3]:08x}',bitmap_matches=v[2]==v[3],draws=v[4],idle=hex(v[5]),deferred=hex(v[6]),tick=v[7],resident_fnv=f'{v[8]:08x}',observer_rx_counter=hex(v[9]),observer_rx_flags=hex(v[10]),channel_mode=hex(v[11]),chunk_fnv=[f'{x:08x}'for x in v[12:17]],resident_first_word=hex(v[17]))
 return r
def main():
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='action',required=True);b=s.add_parser('build');b.add_argument('--table',type=Path,required=True);b.add_argument('--out',type=Path,required=True);b.add_argument('--iq',action='store_true');q=s.add_parser('query');q.add_argument('--port',required=True);q.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.action=='query':
  port=Port(a.port)
  try:raw=port.exchange(b'PSEARCH',72,3);port.write(b'E')
  finally:port.close()
  r=decode(raw);a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));return
 table=bytes.fromhex(json.loads(a.table.read_text())['bytes']);assert table[:4]==struct.pack('<I',0x302b72c)
 with tempfile.TemporaryDirectory(prefix='dm32-rx-observer-')as tmp:body,sym=compile_(Path(tmp),C,STAGE)
 assert len(body)<=742 and STAGE<=sym['poll']<STAGE+len(body)
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
 plan,c,f=L.make_plan(0x18000a88,struct.pack('<I',sym['poll']),mode='complete_exact',tail=table[4:10],stage=body,dst=123,src=1234567,seq=7)
 plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,receiver_observer={'entry':sym['poll'],'length':len(body),'code_length':sym['__code_end']-STAGE,'preserved_tail':table[4:10].hex(),'writes':['CPS transmit callback; restored to stock after one report'],'observes':['bitmap','resident code','idle hook','draw count'],'note':'The observer itself uses reassembly; reported RX counter/flags describe its packet, not the preceding image transfer.'})
 save_plan(a.out,plan,c,f,body,iq=a.iq);print(json.dumps(plan['receiver_observer'],indent=2))
if __name__=='__main__':main()
