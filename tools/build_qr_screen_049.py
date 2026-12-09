#!/usr/bin/env python3
"""Build the .049 deferred-UI full-screen QR payload."""
import argparse,json,os,struct,subprocess,sys
from pathlib import Path
import qrcode
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,TICK,STAGE,IMAGE_SHA
sys.path.insert(0,str(RELEASE/'tools'))
import compile_dmr_packet as L
import build_led_cps as P
URL='https://github.com/MAVProxyUser/BaoFengMemoryCorruption'
RESIDENT=0x56000;STATE=0x56f00;DEFCB=0x3e3f8;RECT=0x3017b68;TEXT=0x30188b0;POST=0x30555a0
C=r'''#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define RECT ((void(*)(u32,u32,u32,u32,u32))RECT_ADDR)
#define TEXT ((void(*)(u32,u32,const char*,u32,u32))TEXT_ADDR)
#define POST ((void(*)(u32))POST_ADDR)
static const u8 bits[]={QR_BITS};
static unsigned black(unsigned x,unsigned y){unsigned i=y*QR_SIZE+x;return (bits[i>>3]>>(i&7))&1;}
static void draw(void){
 RECT(0,0,240,320,0xffff);
 TEXT(8,24,"TACTICAL WISDUMB",0,0xffff);TEXT(290,18,"SCAN FOR RESEARCH",0,0xffff);
 for(unsigned y=0;y<QR_SIZE;y++)for(unsigned x=0;x<QR_SIZE;){
  if(!black(x,y)){x++;continue;}unsigned start=x;do{x++;}while(x<QR_SIZE&&black(x,y));
  RECT(QR_LEFT+start*QR_SCALE,QR_TOP+y*QR_SCALE,QR_LEFT+x*QR_SCALE,QR_TOP+(y+1)*QR_SCALE,0);
 }
 W(STATE_ADDR+4)++;
}
void poll(void){u32 phase=W(TICK_ADDR)>>7;if(phase==W(STATE_ADDR)||W(DEFCB_ADDR))return;W(STATE_ADDR)=phase;W(DEFCB_ADDR)=(u32)draw;POST(4);}
'''
STEADY_DRAW=r'''static void draw(void){
 if(!W(STATE_ADDR+4))RECT(0,0,240,320,0xffff);
 RECT(QR_LEFT-4*QR_SCALE,QR_TOP-4*QR_SCALE,QR_LEFT+(QR_SIZE+4)*QR_SCALE,QR_TOP,0xffff);
 RECT(QR_LEFT-4*QR_SCALE,QR_TOP+QR_SIZE*QR_SCALE,QR_LEFT+(QR_SIZE+4)*QR_SCALE,QR_TOP+(QR_SIZE+4)*QR_SCALE,0xffff);
 RECT(QR_LEFT-4*QR_SCALE,QR_TOP,QR_LEFT,QR_TOP+QR_SIZE*QR_SCALE,0xffff);
 RECT(QR_LEFT+QR_SIZE*QR_SCALE,QR_TOP,QR_LEFT+(QR_SIZE+4)*QR_SCALE,QR_TOP+QR_SIZE*QR_SCALE,0xffff);
 for(unsigned y=0;y<QR_SIZE;y++)for(unsigned x=0;x<QR_SIZE;){
  unsigned start=x,g=black(x,y);do{x++;}while(x<QR_SIZE&&black(x,y)==g);
  RECT(QR_LEFT+start*QR_SCALE,QR_TOP+y*QR_SCALE,QR_LEFT+x*QR_SCALE,QR_TOP+(y+1)*QR_SCALE,g?0:0xffff);
 }
 TEXT(8,24,"TACTICAL WISDUMB",0,0xffff);TEXT(290,18,"SCAN FOR RESEARCH",0,0xffff);
 W(STATE_ADDR+4)++;
}
'''
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--no-iq',action='store_true');ap.add_argument('--steady',action='store_true',help='paint both module colours without clearing the screen on every refresh');ap.add_argument('--restore-cps',action='store_true',help='restore the stock CPS callback before replacing a diagnostic bitmap resident');ap.add_argument('--url',default=URL);ap.add_argument('--dst',type=int,default=123);ap.add_argument('--iq',choices=['sc16q11'],default='sc16q11');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 qr=qrcode.QRCode(version=None,error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=1,border=0);qr.add_data(a.url);qr.make(fit=True);matrix=qr.get_matrix();size=len(matrix);scale=240//(size+8);left=(240-(size+8)*scale)//2+4*scale;top=(320-size*scale)//2;assert top+(size+4)*scale<=320
 packed=bytearray((size*size+7)//8)
 for y,row in enumerate(matrix):
  for x,v in enumerate(row):
   if v:packed[(y*size+x)//8]|=1<<((y*size+x)%8)
 defs={'RECT_ADDR':hex(RECT),'TEXT_ADDR':hex(TEXT),'POST_ADDR':hex(POST),'STATE_ADDR':hex(STATE),'TICK_ADDR':hex(TICK),'DEFCB_ADDR':hex(DEFCB),'QR_BITS':','.join(str(x) for x in packed),'QR_SIZE':str(size),'QR_SCALE':str(scale),'QR_LEFT':str(left),'QR_TOP':str(top)}
 source=C
 if a.steady:source=source[:source.index('static void draw(void)')]+STEADY_DRAW+source[source.index('void poll(void)'):]
 for k,v in defs.items():source=source.replace(k,v)
 (a.out/'qr-screen.c').write_text(source);(a.out/'qr-screen.ld').write_text('ENTRY(poll)\nSECTIONS { . = 0x56000; .text : { *(.text*) __code_end = .; *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }\n')
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 subprocess.run([str(gcc),'-B',str(gcc.parent)+'/', '-mcpu=ck803s','-mlittle-endian','-mno-high-registers','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-stack-protector','-S',str(a.out/'qr-screen.c'),'-o',str(a.out/'qr-screen.s')],check=True)
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(a.out/'qr-screen.s'),'-o',str(a.out/'qr-screen.o')],check=True)
 subprocess.run([str(tc/'ld/ld-new'),'-T',str(a.out/'qr-screen.ld'),'-o',str(a.out/'qr-screen.elf'),str(a.out/'qr-screen.o')],check=True)
 subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(a.out/'qr-screen.elf'),str(a.out/'resident-code.bin')],check=True)
 symbols={line.split()[-1]:int(line.split()[0],16) for line in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(a.out/'qr-screen.elf')],text=True).splitlines() if len(line.split())==3};body=(a.out/'resident-code.bin').read_bytes();assert RESIDENT+len(body)<STATE
 def ins(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+(P.store_const(0x18000a88,0x0302b72c) if a.restore_cps else b'')+P.imm(0,RESIDENT)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(STATE,0xffffffff)+P.store_const(STATE+4,0)+P.store_const(IDLE,symbols['poll'])+bytes.fromhex('9014')
 first=ins(0);code=ins(STAGE+len(first))+body;assert len(code)<=742,('stage too large',len(code))
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER;plan,content,frames=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=a.dst);frames=[frames[1]]*64+frames;plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,warmup_blocks=64,frame_kinds=['1/2_DATA']*64+['DATA_HEAD']+['1/2_DATA']*83,frame_bytes_sha256=L.sha(b''.join(frames)),qr_payload={'url':a.url,'stage':STAGE,'resident':RESIDENT,'resident_length':len(body),'code_length':symbols['__code_end']-RESIDENT,'installer_length':len(first),'poll':symbols['poll'],'draw':symbols['draw'],'state':STATE,'draw_count':STATE+4,'idle_hook':IDLE,'deferred_callback':DEFCB,'fill_rect':RECT,'draw_string':TEXT,'post_ui':POST,'qr_size':size,'scale':scale,'left':left,'top':top,'packed_hex':packed.hex()})
 if a.restore_cps:plan['qr_payload']['restore_cps_tx']=0x0302b72c
 if a.steady:plan['qr_payload']['refresh']='full background once; black and white QR runs thereafter'
 for n,b in [('rx-installer.bin',code),('dmr-message.bin',content),('dmr-records.bin',b''.join(frames))]:(a.out/n).write_bytes(b)
 if not a.no_iq:plan['iq']=L.encode_iq(plan,frames,a.out/'transmit.sc16q11','sc16q11',.9);plan['iq']['path']='transmit.sc16q11'
 (a.out/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(plan['qr_payload'],indent=2))
if __name__=='__main__':main()
