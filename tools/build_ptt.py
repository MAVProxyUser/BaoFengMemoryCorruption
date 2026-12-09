#!/usr/bin/env python3
""".032 one-packet PTT-event experiment with a returning bounded release."""
import argparse,json,struct
from pathlib import Path
import build_led_cps as P
from compile_dmr_packet import make_plan,encode_iq,sha
MAIN=0x43110;PHASE=0x4320c;STATE=0x43210;COMPLETE=0x43218
FLAG_GROUP=0x3a270;FLAG_POST=0x0300c494
TOT_COUNTER=0x3ea34

def build(hotmic=False,keep_tot_alive=True,hold_ticks=256):
 if hold_ticks%128 or not 128<=hold_ticks<=3840:raise ValueError("hold-ticks must be a multiple of 128 from 128 through 3840")
 body,_,_=P.resident(required_counter=COMPLETE);body=bytearray(body)+bytearray(512-len(body))
 body[:10]=P.imm(3,MAIN)+P.h(0x780c)
 q=bytearray(bytes.fromhex('d014'));labels={};branches=[]
 def mark(s):labels[s]=len(q)
 def branch(op,s):branches.append((len(q),op,s));q.extend(b'\0\0')
 def post(bits):return P.imm(0,FLAG_GROUP)+P.imm(1,bits)+P.call(FLAG_POST)
 q+=P.imm(2,P.COUNT)+P.ld(3,2)+P.h(0x2300)+P.st(3,2)
 if hotmic and keep_tot_alive:
  # .032 countdown @03054cd4: byte +0 counts 100-Hz ticks;
  # halfword +2 counts seconds. Preserve limit +4 and flags +6/+7.
  q+=P.imm(3,TOT_COUNTER)+P.h(0x3200)+P.h(0xa340)+P.h(0xab41)
 q+=P.imm(2,0x42408)+P.ld(3,2)+P.h(0x4b67)
 q+=P.imm(2,PHASE)+P.ld(0,2)+P.h(0x64c2);branch(0x0c00,'end')
 q+=P.st(3,2)+P.imm(2,STATE)+P.ld(3,2)+P.h(0x2300)+P.st(3,2)
 q+=P.h(0x3b41);branch(0x0800,'end' if hotmic else 'release')
 q+=post(8)
 if hotmic:q+=P.store_const(COMPLETE,1)
 else:
  branch(0x0400,'end')
  mark('release');q+=P.h(0x3b40|(1+hold_ticks//128));branch(0x0800,'end')
  q+=post(16)+P.store_const(COMPLETE,1)
 mark('end');q+=bytes.fromhex('9014')
 for at,op,label in branches:q[at:at+2]=P.h(op|(((labels[label]-at)//2)&0x3ff))
 assert len(q)<=0xf0
 body[MAIN-P.RESIDENT:MAIN-P.RESIDENT+len(q)]=q
 def installer(source):
  return(bytes.fromhex('d014')+P.store_const(P.IDLE,0)+P.imm(0,P.RESIDENT)+P.imm(1,source)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(P.ORIGINAL_TX,0x0302b2e8)+b''.join(P.store_const(a,0) for a in (P.COUNT,P.REPLIES,STATE,COMPLETE))+P.imm(2,0x42408)+P.ld(3,2)+P.h(0x4b67)+P.imm(2,PHASE)+P.st(3,2)+P.store_const(P.CPS_TX,P.CPS_WRAPPER)+P.store_const(P.IDLE,P.RESIDENT)+bytes.fromhex('9014'))
 ins=installer(0);ins=installer(P.STAGE+len(ins));code=ins+body
 assert len(code)<=742
 return bytes(code),bytes(body),dict(variant='hotmic' if hotmic else 'bounded',stage=P.STAGE,installer_length=len(ins),resident=P.RESIDENT,resident_length=len(body),main=MAIN,main_length=len(q),phase=PHASE,state=STATE,complete=COMPLETE,flag_group=FLAG_GROUP,flag_post=FLAG_POST,press_bits=8,release_bits=None if hotmic else 16,nominal_hold_ticks=None if hotmic else hold_ticks,tot_counter=TOT_COUNTER if hotmic and keep_tot_alive else None,stage_sha256=sha(code),resident_sha256=sha(body))

def main(default_variant='bounded'):
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--variant',choices=['bounded','hotmic'],default=default_variant);ap.add_argument('--dst',type=int,default=123);ap.add_argument('--iq',choices=['cs8','sc16q11']);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--hold-ticks',type=int,default=256);ap.add_argument('--no-tot-refresh',action='store_true');ap.add_argument('--src',type=int,default=1234567);ap.add_argument('--seq',type=int,default=0);ap.add_argument('--amp',type=float,default=.9);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 code,body,layout=build(a.variant=='hotmic',not a.no_tot_refresh,a.hold_ticks);plan,content,frames=make_plan(P.IDLE,struct.pack('<I',P.STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=a.dst,src=a.src,cc=1,seq=a.seq)
 frames=[frames[1]]*64+frames;plan['warmup_blocks']=64;plan['frame_kinds']=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*83;plan['frame_bytes_sha256']=sha(b''.join(frames));plan['tx_payload']=layout
 for n,b in [('rx-installer.bin',code),('resident-code.bin',body),('dmr-message.bin',content),('dmr-records.bin',b''.join(frames))]:(a.out/n).write_bytes(b)
 if a.iq:plan['iq']=encode_iq(plan,frames,a.out/('transmit.'+a.iq),a.iq,a.amp);plan['iq']['path']='transmit.'+a.iq
 (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
