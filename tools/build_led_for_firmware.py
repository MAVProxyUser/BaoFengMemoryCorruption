#!/usr/bin/env python3
"""Build a reassembly LED candidate from a hash-bound stock firmware profile."""
import argparse,json,struct
from pathlib import Path
import compile_dmr_packet as L
import build_led_cps as P
from firmware_scan_core import sha
from scan_stock_firmware import scan
ROOT=Path(__file__).resolve().parents[1]
def build(image,profile,resident):
 if sha(image.read_bytes())!=profile['sha256']:raise ValueError('profile/image hash mismatch')
 if not all(profile['payload_dependencies'][k]['resolved'] for k in ('reassembly','led')):raise ValueError('reassembly/LED dependencies unresolved')
 if resident%4 or not profile['placement']['bss_end']<=resident or resident+0x104>profile['placement']['iram_limit']:raise ValueError('resident must be aligned and outside static image/BSS')
 def addr(k):return profile['symbols'][k]['address']
 idle=addr('os.idle_hook');tick=addr('os.tick');stage=addr('dmr.stage');count=resident+0x100
 led=(ROOT/'source/led-gpio-routine.bin').read_bytes();assert led[:8]==P.imm(2,0x43200) and led[14:16]==bytes.fromhex('274b')
 body=P.imm(2,count)+led[8:14]+P.imm(2,tick)+P.ld(3,2)+led[14:]
 def installer(src):return bytes.fromhex('d014')+P.store_const(idle,0)+P.imm(0,resident)+P.imm(1,src)+P.imm(2,len(body))+P.call(addr('os.memcpy'))+P.store_const(count,0)+P.store_const(idle,resident)+bytes.fromhex('9014')
 first=installer(0);code=installer(stage+len(first))+body
 L.BASE=addr('dmr.base');L.BUFFER=addr('dmr.buffer');L.COUNTER=addr('dmr.counter')
 return code,body,{'stage':stage,'installer_length':len(first),'resident':resident,'counter':count,'tick':tick,'idle_hook':idle,'stage_length':len(code),'resident_length':len(body)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,required=True);p.add_argument('--profile',type=Path);p.add_argument('--resident',type=lambda s:int(s,0),required=True,help='RAM placement verified for the target runtime');p.add_argument('--out',type=Path,required=True);p.add_argument('--dst',type=int,default=123);p.add_argument('--src',type=int,default=1234567);p.add_argument('--seq',type=int,default=0);p.add_argument('--cc',type=int,default=1);p.add_argument('--iq',choices=['sc16q11','cs8']);a=p.parse_args()
 profile=json.loads(a.profile.read_text()) if a.profile else scan(a.image,json.loads((ROOT/'firmware/signatures.json').read_text()))
 code,body,layout=build(a.image,profile,a.resident);plan,content,frames=L.make_plan(layout['idle_hook'],struct.pack('<I',layout['stage']),mode='complete_exact',tail=bytes(6),stage=code,dst=a.dst,src=a.src,seq=a.seq,cc=a.cc)
 frames=[frames[1]]*64+frames;plan.update(frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*83,warmup_blocks=64,frame_bytes_sha256=L.sha(b''.join(frames)),firmware=profile['version'],firmware_sha256=profile['sha256'],led_payload=layout,validation='address-derived candidate; runtime placement and RF execution require target validation')
 a.out.mkdir(parents=True,exist_ok=False)
 for n,b in [('rx-installer.bin',code),('resident-code.bin',body),('dmr-message.bin',content),('dmr-records.bin',b''.join(frames))]:(a.out/n).write_bytes(b)
 if a.iq:plan['iq']=L.encode_iq(plan,frames,a.out/('transmit.'+a.iq),a.iq,.9);plan['iq']['path']='transmit.'+a.iq
 (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
