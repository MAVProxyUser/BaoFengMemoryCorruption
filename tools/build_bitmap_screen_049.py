#!/usr/bin/env python3
"""Stage a four-grey full-panel bitmap and returning .049 UI renderer over DMR."""
import argparse,json,os,struct,subprocess
from pathlib import Path
from PIL import Image,ImageOps
import compile_dmr_packet as L
import build_led_cps as P
from build_led_049 import ROOT,BASE,BUFFER,COUNTER,IDLE,TICK,STAGE,IMAGE_SHA
from build_radio_to_radio_led import save_plan
from build_flash_label import fnv
FIRMWARE='DM32.01.01.049'
DATA=0x18006000;RESIDENT=0x56000;STATE=0x56f00;DEFCB=0x3e3f8;RECT=0x3017b68;POST=0x30555a0;CPS_SLOT=0x18000a88;CPS_TRANSMIT=0x0302b72c
C='''#include <stdint.h>
typedef uint32_t u32;typedef uint8_t u8;
#define W(a) (*(volatile u32 *)(a))
#define RECT ((void(*)(u32,u32,u32,u32,u32))0x03017b68)
#define POST ((void(*)(u32))0x030555a0)
static const u8 *const pixels=(const u8 *)0x18006000;
static unsigned grey(unsigned i){return (pixels[i>>2]>>((i&3)*2))&3;}
static void draw(void){
 u32 h=0x811c9dc5;for(unsigned i=0;i<3072;i++)h=(h^pixels[i])*0x01000193;
 W(0x56f08)=h;if(h!=IMAGE_HASH)return;
 for(unsigned y=0;y<128;y++)for(unsigned x=0;x<96;){
  unsigned start=x,g=grey(y*96+x);do{x++;}while(x<96&&grey(y*96+x)==g);
  unsigned v=g*85,c=((v>>3)<<11)|((v>>2)<<5)|(v>>3);
  RECT(start*5/2,y*5/2,x*5/2,(y+1)*5/2,c);
 }W(0x56f04)++;
}
void poll(void){u32 phase=W(0x426d0)>>7;if(phase==W(0x56f00)||W(0x3e3f8))return;W(0x56f00)=phase;W(0x3e3f8)=(u32)draw;POST(4);}
'''
def compile_(out,src,base=None):
 if base is None:base=RESIDENT
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 (out/'bitmap-screen.c').write_text(src);(out/'bitmap-screen.ld').write_text('ENTRY(poll)\nSECTIONS { . = '+hex(base)+'; .text : { *(.text*) __code_end = .; *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }\n')
 subprocess.run([str(gcc),'-B',str(gcc.parent)+'/','-mcpu=ck803s','-mlittle-endian','-mno-high-registers','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-stack-protector','-S',str(out/'bitmap-screen.c'),'-o',str(out/'bitmap-screen.s')],check=True)
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(out/'bitmap-screen.s'),'-o',str(out/'bitmap-screen.o')],check=True)
 subprocess.run([str(tc/'ld/ld-new'),'-T',str(out/'bitmap-screen.ld'),'-o',str(out/'bitmap-screen.elf'),str(out/'bitmap-screen.o')],check=True)
 subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(out/'bitmap-screen.elf'),str(out/'resident-code.bin')],check=True)
 symbols={x.split()[-1]:int(x.split()[0],16) for x in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(out/'bitmap-screen.elf')],text=True).splitlines() if len(x.split())==3}
 return (out/'resident-code.bin').read_bytes(),symbols

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'tactical-wisdumb.jpg');p.add_argument('--out',type=Path,required=True);p.add_argument('--iq',action='store_true');p.add_argument('--cps-report',action='store_true',help='install a read-only bitmap status response to PSEARCH');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 im=ImageOps.contain(Image.open(a.image).convert('L'),(96,128),Image.Resampling.LANCZOS);canvas=Image.new('L',(96,128),255);canvas.paste(im,((96-im.width)//2,(128-im.height)//2));levels=[min(3,(v+42)//85) for v in canvas.tobytes()];raw=bytes(sum(levels[i+j]<<(j*2) for j in range(4)) for i in range(0,len(levels),4));(a.out/'screen-grey2.bin').write_bytes(raw);preview=Image.new('L',(96,128));preview.putdata([v*85 for v in levels]);preview.resize((240,320),Image.Resampling.NEAREST).save(a.out/'expected.png')
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER;messages=[]
 def save(name,code,extra,seq):
  p,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,seq=seq%8);p.update(firmware=FIRMWARE,firmware_sha256=IMAGE_SHA,**extra);save_plan(a.out/name,p,c,f,code,iq=a.iq);messages.append(name)
 for index,off in enumerate(range(0,len(raw),640)):
  chunk=raw[off:off+640]
  def loader(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,DATA+off)+P.imm(1,src)+P.imm(2,len(chunk))+P.call(0x2b338)+bytes.fromhex('9014')
  first=loader(0);code=loader(STAGE+len(first))+chunk
  save('load-%02d'%index,code,{'screen_load':{'address':DATA+off,'length':len(chunk),'sha256':L.sha(chunk),'installer_length':len(first),'image_offset':off}},index)
 source=C.replace('IMAGE_HASH',hex(fnv(raw))+'u')
 if a.cps_report:
  extra='''
void cps_reply(const void *data,u32 length){
 static const u8 identity[8]={6,'D','P','5','7','0','U','V'};const u8 *s=data;unsigned i=0;
 if(length==8){for(;i<8&&s[i]==identity[i];i++);}
 if(i==8){volatile u32 *r=(volatile u32 *)REPORT_ADDR;u32 h=0x811c9dc5,ch=h,left=640,index=8;for(i=0;i<3072;i++){h=(h^pixels[i])*0x01000193;ch=(ch^pixels[i])*0x01000193;if(--left==0||i==3071){r[index++]=ch;ch=0x811c9dc5;left=640;}}r[0]=0x504d4206;r[1]=VERSION_WORD;r[2]=h;r[3]=EXPECTED_HASH;r[4]=W(DRAW_COUNT);r[5]=W(IDLE_ADDR);r[6]=W(DEFCB_ADDR);r[7]=W(TICK_ADDR);data=(const void *)r;length=52;}
 ((void(*)(const void*,u32))TRANSMIT_ADDR)(data,length);
}
'''
  for key,value in {'REPORT_ADDR':STATE+32,'VERSION_WORD':int.from_bytes(FIRMWARE[-3:].encode()+b'!','little'),'EXPECTED_HASH':fnv(raw),'DRAW_COUNT':STATE+4,'IDLE_ADDR':IDLE,'DEFCB_ADDR':DEFCB,'TICK_ADDR':TICK,'TRANSMIT_ADDR':CPS_TRANSMIT}.items():extra=extra.replace(key,hex(value)+'u')
  source+=extra
 body,symbols=compile_(a.out,source);assert RESIDENT+len(body)<STATE
 def installer(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,RESIDENT)+P.imm(1,src)+P.imm(2,len(body))+P.call(0x2b338)+P.store_const(STATE,0xffffffff)+P.store_const(STATE+4,0)+P.store_const(STATE+8,0)+(P.store_const(CPS_SLOT,symbols['cps_reply']) if a.cps_report else b'')+P.store_const(IDLE,symbols['poll'])+bytes.fromhex('9014')
 first=installer(0);code=installer(STAGE+len(first))+body;assert len(code)<=742
 layout={'stage':STAGE,'installer_length':len(first),'resident':RESIDENT,'resident_length':len(body),'code_length':symbols['__code_end']-RESIDENT,'poll':symbols['poll'],'draw':symbols['draw'],'state':STATE,'draw_count':STATE+4,'observed_hash':STATE+8,'idle_hook':IDLE,'deferred_callback':DEFCB,'fill_rect':RECT,'post_ui':POST,'image_address':DATA,'image_bytes':len(raw),'image_sha256':L.sha(raw),'image_fnv':fnv(raw),'width':96,'height':128,'scale_numerator':5,'scale_denominator':2,'format':'grey2, least-significant pair first'}
 if a.cps_report:layout.update(cps_wrapper=symbols['cps_reply'],cps_tx_slot=CPS_SLOT,cps_transmit=CPS_TRANSMIT,cps_report=STATE+32)
 save('activate',code,{'bitmap_payload':layout},len(messages));(a.out/'manifest.json').write_text(json.dumps({'firmware':FIRMWARE,'status':'QEMU prototype; physical RF untested','messages':messages,'layout':layout},indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
