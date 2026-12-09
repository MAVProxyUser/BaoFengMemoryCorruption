#!/usr/bin/env python3
"""Build the stock DM32.01.01.049 reassembly-to-LED proof."""
import argparse,hashlib,json,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RELEASE=ROOT
sys.path.insert(0,str(RELEASE/'tools'))
import compile_dmr_packet as L
import build_led_cps as P
IMAGE_SHA='03107b6f600e7fa95105af8324cff349c0f17fe30db249c14d11e79baa8da97a'
BASE=0x3c25c;BUFFER=BASE+0x5a;COUNTER=BASE+0x384;IDLE=0x426c4;TICK=0x426d0;STAGE=BUFFER+18;RESIDENT=0x56000;COUNT=0x56100

def build(image):
 raw=image.read_bytes();assert L.sha(raw)==IMAGE_SHA and raw[:9]==b'BFUV32-V2'
 def at(va,n):return raw[va-0x300c000+256:va-0x300c000+256+n]
 assert at(0x30254dc,4)==struct.pack('<I',BASE)
 assert at(0x30254b8,32)==bytes.fromhex('65d8e12005e459000c582ee4210080e2392f45d83b0065d8e1206c5a65dce120')
 assert at(0x30c03c0,4)==struct.pack('<I',IDLE)
 assert at(0x30c356c,4)==struct.pack('<I',TICK)
 led=(RELEASE/'source/led-gpio-routine.bin').read_bytes();assert led[:8]==P.imm(2,0x43200) and led[14:16]==bytes.fromhex('274b')
 body=P.imm(2,COUNT)+led[8:14]+P.imm(2,TICK)+P.ld(3,2)+led[14:]
 def installer(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,RESIDENT)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(COUNT,0)+P.store_const(IDLE,RESIDENT)+bytes.fromhex('9014')
 code=installer(0);code=installer(STAGE+len(code))+body
 return code,body

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.049-update.bin');p.add_argument('--out',type=Path,required=True);p.add_argument('--dst',type=int,default=123);p.add_argument('--iq',choices=['sc16q11'],default='sc16q11');p.add_argument('--no-iq',action='store_true');a=p.parse_args();code,body=build(a.image)
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
 plan,content,frames=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=a.dst)
 frames=[frames[1]]*64+frames;plan.update(frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*83,warmup_blocks=64,frame_bytes_sha256=L.sha(b''.join(frames)),firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,led_payload={'stage':STAGE,'resident':RESIDENT,'counter':COUNT,'tick':TICK,'idle_hook':IDLE,'stage_length':len(code),'resident_length':len(body)})
 a.out.mkdir(parents=True,exist_ok=False)
 for n,b in [('rx-installer.bin',code),('resident-code.bin',body),('dmr-message.bin',content),('dmr-records.bin',b''.join(frames))]:(a.out/n).write_bytes(b)
 if not a.no_iq:plan['iq']=L.encode_iq(plan,frames,a.out/'transmit.sc16q11','sc16q11',.9);plan['iq']['path']='transmit.sc16q11'
 (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(plan['led_payload'],indent=2))
if __name__=='__main__':main()
