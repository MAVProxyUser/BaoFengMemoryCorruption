#!/usr/bin/env python3
"""Build a finite channel-7 OTA recovery packet for the bench requester."""
import argparse,json,os,struct
from pathlib import Path
from build_gps_return_049 import ROOT,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA,L,P
from build_radio_to_radio_led import save_plan
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dbg-build',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
 transition=(a.dbg_build/'loader-transition.bin').read_bytes();assert len(transition)<640
 def wrapper(src):return P.store_const(IDLE,0)+P.store_const(COUNTER,0)+P.imm(0,0x54000)+P.imm(1,src)+P.imm(2,len(transition))+P.call(0x2b338)+P.imm(3,0x54000)+bytes.fromhex('0d78')
 # jmp r3 is encoded by the assembler below, avoiding an assumed opcode.
 import subprocess
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));(a.out/'jump.S').write_text('.text\njmp r3\n');subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(a.out/'jump.S'),'-o',str(a.out/'jump.o')],check=True);subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(a.out/'jump.o'),str(a.out/'jump.bin')],check=True);jump=(a.out/'jump.bin').read_bytes()
 def stage(src):return wrapper(src)[:-2]+jump
 code=stage(STAGE+len(stage(0)))+transition;assert len(code)<=742
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
 plan,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=1234567,src=123,seq=0)
 task=(a.dbg_build/'loader-task.bin').read_bytes();task_offset=transition.index(task)
 plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,purpose='enter identified vendor bootloader on bench requester',destination_id=1234567,bootloader_recovery={'installer_length':len(code)-len(transition),'resident':0x54000,'task_offset':task_offset,'task_length':len(task),'task_address':0x17100})
 save_plan(a.out/'enter-loader',plan,c,f,code,iq=False);(a.out/'manifest.json').write_text(json.dumps({'messages':['enter-loader'],'reply_destination':1234567},indent=2)+'\n')
 src=(ROOT/'source/gps_source_049.c').read_text().replace('W(0x33cd0)=1234567','W(0x33cd0)=123').replace('S->next=1000;','S->next=10000;').replace('S->repeat/2*84+index','index').replace('++S->repeat<2*QUERY_PACKETS','++S->repeat<8').replace('S->phase==LISTEN&&!S->last_tick','0&&S->phase==LISTEN&&!S->last_tick')
 # The temporary rescue transmitter must not accept another GPS installer
 # while its finite outbound queue is active. The receiver remains unchanged.
 src=src.replace('return ((handler)0x03024e28)(a,b,c,d);','return 0;').replace('return ((handler)0x0302542c)(a,b,c,d);','return 0;')
 (a.out/'rescue_transmitter.c').write_text(src)
 print('loader transition bytes',len(transition),'stage bytes',len(code))
if __name__=='__main__':main()
