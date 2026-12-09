#!/usr/bin/env python3
"""Build screen packets that restore reassembly state after each OTA write."""
import argparse,json,shutil,struct,sys
from pathlib import Path
from build_led_049 import RELEASE,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA
import compile_dmr_packet as L
import build_led_cps as P
from build_radio_to_radio_led import save_plan
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);old=RELEASE/'payloads/bitmap-screen-049-status';raw=(old/'screen-grey2.bin').read_bytes();m=json.loads((old/'manifest.json').read_text());L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
cleanup=P.store_const(COUNTER,0)+P.imm(2,0x3c606)+P.imm(3,0)+bytes.fromhex('60aa')
for i,off in enumerate(range(0,len(raw),640)):
 chunk=raw[off:off+640]
 def loader(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,0x18006000+off)+P.imm(1,src)+P.imm(2,len(chunk))+P.call(0x2b338)+cleanup+bytes.fromhex('9014')
 first=loader(0);code=loader(STAGE+len(first))+chunk;assert len(code)<=742
 plan,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,seq=i);plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,screen_load={'address':0x18006000+off,'length':len(chunk),'sha256':L.sha(chunk),'installer_length':len(first),'image_offset':off,'counter_reset':COUNTER,'receive_active_flags_cleared':[0x3c604,0x3c605,0x3c606,0x3c607]});save_plan(a.out/('load-%02d'%i),plan,c,f,code,iq=False)
def extend(folder,name,key):
 oldplan=json.loads((folder/'plan.json').read_text());layout=dict(oldplan[key]);code=(folder/'rx-installer.bin').read_bytes();n=layout['installer_length'];ins=code[:n];body=code[n:];assert ins[-2:]==bytes.fromhex('9014');needle=P.imm(1,STAGE+n);assert ins.count(needle)==1
 ins=ins.replace(needle,P.imm(1,STAGE+n+len(cleanup)));code=ins[:-2]+cleanup+ins[-2:]+body;assert len(code)<=742
 layout.update(installer_length=n+len(cleanup),counter_reset=COUNTER,packet_active_flags_cleared=[0x3c606,0x3c607]);plan,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,seq=oldplan['send_seq']);plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,**{key:layout});save_plan(a.out/name,plan,c,f,code,iq=False)
extend(old/'activate','activate','bitmap_payload');extend(RELEASE/'payloads/qr-screen-049-steady','qr','qr_payload');shutil.copy2(old/'screen-grey2.bin',a.out/'screen-grey2.bin');shutil.copy2(old/'expected.png',a.out/'expected.png');m['status']='Reassembly-state cleanup for consecutive screen staging';(a.out/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
