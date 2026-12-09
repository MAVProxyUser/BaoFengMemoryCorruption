#!/usr/bin/env python3
"""Build an RX-installed stock .049 GPS return resident and decoded DMR packets."""
import argparse,json,os,struct,subprocess,sys
from pathlib import Path
from build_led_049 import ROOT,RELEASE,BASE,BUFFER,COUNTER,IDLE,STAGE,IMAGE_SHA
import compile_dmr_packet as L
import build_led_cps as P
from build_radio_to_radio_led import save_plan
RESIDENT=0x56000

def compile_c(src,out,base,defines=()):
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 subprocess.run([str(gcc),'-B',str(gcc.parent)+'/', '-mcpu=ck803s','-mlittle-endian','-mno-high-registers','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-stack-protector',*('-D'+x for x in defines),'-I',str(out),'-S',str(src),'-o',str(out/'code.s')],check=True)
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(out/'code.s'),'-o',str(out/'code.o')],check=True)
 (out/'code.ld').write_text('SECTIONS { . = '+hex(base)+'; .text : { *(.text*) *(.rodata*) } __image_end = .; /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }\n')
 subprocess.run([str(tc/'ld/ld-new'),'-T',str(out/'code.ld'),'-o',str(out/'code.elf'),str(out/'code.o')],check=True)
 subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(out/'code.elf'),str(out/'resident-code.bin')],check=True)
 symbols={x.split()[-1]:int(x.split()[0],16)for x in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(out/'code.elf')],text=True).splitlines()if len(x.split())==3}
 return (out/'resident-code.bin').read_bytes(),symbols

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--reply-destination',type=int,default=0,help='0 replies to the request source ID; otherwise use this bench receiver ID');a=p.parse_args();assert 0<=a.reply_destination<0xfffff0;a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
 body,syms=compile_c(ROOT/'source/gps_return_049.c',a.out,RESIDENT,('GPS_REPLY_DESTINATION='+str(a.reply_destination)+'u',));assert len(body)<0x1f00
 L.BASE=BASE;L.BUFFER=BUFFER;L.COUNTER=COUNTER
 clean=P.store_const(COUNTER,0)+P.imm(2,0x3c606)+P.imm(3,0)+bytes.fromhex('60aa')
 messages=[]
 for i,off in enumerate(range(0,len(body),640)):
  chunk=body[off:off+640]
  def load(src):return bytes.fromhex('d014')+P.store_const(IDLE,0)+P.imm(0,0x18006000+off)+P.imm(1,src)+P.imm(2,len(chunk))+P.call(0x2b338)+clean+bytes.fromhex('9014')
  first=load(0);code=load(STAGE+len(first))+chunk;assert len(code)<=742
  plan,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,src=1234567,seq=i)
  plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,gps_load={'address':0x18006000+off,'length':len(chunk),'sha256':L.sha(chunk)})
  name='load-%02d'%i;save_plan(a.out/name,plan,c,f,code,iq=False);messages.append(name)
 from build_flash_label import fnv
 activation=a.out/'activation-build';activation.mkdir();(activation/'gps_activate_generated.h').write_text('#define RESIDENT_BYTES '+str(len(body))+'u\n#define RESIDENT_FNV '+hex(fnv(body))+'u\n#define GPS_INIT '+hex(syms['gps_init'])+'u\n#define GPS_POLL '+hex(syms['gps_poll'])+'u\n')
 code,activation_symbols=compile_c(ROOT/'source/gps_activate_049.c',activation,STAGE)
 assert len(body)<=4096 and len(code)<=742 and activation_symbols['activate']==STAGE
 plan,c,f=L.make_plan(IDLE,struct.pack('<I',STAGE),mode='complete_exact',tail=bytes(6),stage=code,dst=123,src=1234567,seq=len(messages))
 layout={'resident':RESIDENT,'resident_bytes':len(body),'resident_fnv':fnv(body),'resident_sha256':L.sha(body),'state':0x18007000,'staging':0x18006000,'period_ticks':1500,'period_seconds':15,'gps_state':0x38c6c,'validated_rmc':0x38c79,'source_id_location':0x3c28c,'reply_destination':a.reply_destination or 'request source ID','channel':7,'frequency_hz':144125000,'symbols':syms,'messages':messages+['activate']}
 plan.update(firmware='DM32.01.01.049',firmware_sha256=IMAGE_SHA,gps_return_payload=layout)
 save_plan(a.out/'activate',plan,c,f,code,iq=False);(a.out/'manifest.json').write_text(json.dumps(layout,indent=2)+'\n');print(json.dumps(layout,indent=2))
if __name__=='__main__':main()
