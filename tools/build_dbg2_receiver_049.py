#!/usr/bin/env python3
"""Port the existing DBG2 monitor and native RF observation hooks to stock .049."""
import argparse,hashlib,json,os,re,struct,subprocess,sys,zlib
from pathlib import Path
from build_display_transmitter_049 import ROOT,R,SHA049,BASE,LIMIT,sha,writej
PATCH=Path(os.environ.get('DM32_PATCH_TOOLS',str(ROOT/'dependencies/dm32uv-re')))
sys.path.insert(0,str(PATCH/'tools/src/dm32_patch_tools'))
from build_patch import encode_branch

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args();out=a.out.resolve();out.mkdir(parents=True,exist_ok=False)
 old=ROOT/'source/dbg2';tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 run=lambda args,**kw:subprocess.run(list(map(str,args)),check=True,**kw)
 stock=(R/'firmware/dm32-01.01.032-stock.bin').read_bytes();update=(R/'firmware/dm32-01.01.049-update.bin').read_bytes();assert sha(update)==SHA049
 base=stock[:0xc000]+update[256:];base+=b'\xff'*(0x100000-len(base));assert base[BASE-0x3000000:LIMIT-0x3000000]==b'\xff'*(LIMIT-BASE)
 loader=base[0x1000:0x49a8];assert base[0x10c4:0x10e4]==struct.pack('<8I',0x18000800,0x18000844,0x3001d00,0x10000,0x12a60,0x3001f48,0x12a60,0x17090)
 def asm_binary(src,name,addr):
  run([tc/'gas/as-new','-mcpu=ck803','-EL',src,'-o',out/(name+'.o')],cwd=out);run([tc/'ld/ld-new','-Ttext='+hex(addr),'-e',hex(addr),'-o',out/(name+'.elf'),out/(name+'.o')]);run([tc/'binutils/objcopy','-O','binary','-j','.text',out/(name+'.elf'),out/(name+'.bin')]);return (out/(name+'.bin')).read_bytes()
 task=asm_binary(ROOT/'source/vendor_loader_task_049.S','loader-task',0x17100);assert len(task)%4==0 and len(task)<256
 transition=asm_binary(ROOT/'source/vendor_loader_entry_049.S','loader-transition',0x54000);assert len(transition)<0x1000 and len(transition)%4==0
 (out/'loader_generated.h').write_text('#define LOADER_CRC '+hex(zlib.crc32(loader))+'u\nstatic const unsigned char loader_transition[]={'+','.join(hex(x)for x in transition)+'};\n')
 layout=(old/'dbg2_layout.h').read_text();values={'DBG_RAM_END':0x54000,'DBG_EVENTS_N':16,'DBG_STATE_ADDR':0x51000,'DBG_SHADOW_ADDR':0x51800,'DBG_SHADOW_SIZE':0x1000,'DBG_TXBUF_ADDR':0x52800,'DBG_RXBUF_ADDR':0x52a20,'DBG_RESETCODE_ADDR':0x52c40,'DBG_CANARY_ADDR':0x52e00,'DBG_CANARY_END':0x53000,'DBG_SVCSTK_BASE':0x53000,'DBG_SVCSTK_TOP':0x53800,'DBG_FLTSTK_BASE':0x53800,'DBG_FLTSTK_TOP':0x54000,'T_OSTIMEGET':0x306ce4c,'T_MAIN':0x2e158,'T_OSTCBCURPTR':0x42500,'T_OSTICKCTR':0x426d0,'T_OSINTNESTING':0x426d8,'T_OSIDLECTR':0x42514,'T_TICKHOOK_PTR':0x426b4,'T_IRAM_TEXT_END':0x2f098}
 for key,val in values.items():layout,n=re.subn(r'(#define\s+'+key+r'\s+)\S+',lambda m:m[1]+hex(val),layout,count=1);assert n==1,key
 (out/'dbg2_layout.h').write_text(layout)
 c=(old/'dbg2.c').read_text().replace('#include "dbg2_layout.h"','#include "dbg2_layout.h"\n#include "loader_generated.h"\nextern void trace_init(void),rf_trace_init(void);')
 c=c.replace('S->magic = STATE_MAGIC;             /* last:', 'trace_init(); rf_trace_init();\n    S->magic = STATE_MAGIC;             /* last:')
 extra='''static void cmd_vendor_loader(const u8*p,u32 len){u32 c=0xffffffffu;if(len!=4||rd32(p)!=0x544f4f42u){reply(0x5f,ST_BAD_ARGS,0,0);return;}for(u32 i=0;i<0x39a8;i++)c=crc_byte(c,*(const volatile u8*)(0x03001000u+i));if(~c!=LOADER_CRC){reply(0x5f,ST_BAD_STATE,0,0);return;}reply(0x5f,ST_OK,0,0);tx_drain();set_psr(get_psr()&~0x40u);memcpy((void*)0x54000,loader_transition,sizeof(loader_transition));((void(*)(void))0x54000)();for(;;){}}\n'''
 c=c.replace('static void dispatch(u32 cmd,',extra+'static void dispatch(u32 cmd,').replace('case CMD_PING:         cmd_ping(); break;','case CMD_PING:         cmd_ping(); break;\n    case 0x5f:             cmd_vendor_loader(p,len); break;')
 (out/'dbg2.c').write_text(c);(out/'dbg2_entry.S').write_text((old/'dbg2_entry.S').read_text());(out/'link.ld').write_text((old/'link.ld').read_text().replace('0x030e1080',hex(BASE)))
 (out/'rf_original.S').write_text('.text\n.global rf_enable_original,rf_disable_original,rf_write_original\nrf_enable_original:\n push r15\n movi r0,0\n lrw r13,0x2b444\n jmp r13\nrf_disable_original:\n push r15\n lrw r3,0x3e1c0\n lrw r13,0x2b4a4\n jmp r13\nrf_write_original:\n push r4-r6,r15\n zextb r5,r0\n lrw r13,0x2c2f8\n jmp r13\n')
 flags=['-B',str(gcc.parent)+'/', '-mcpu=ck803s','-mlittle-endian','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-fno-stack-protector','-fno-common','-fno-pic','-ffunction-sections','-fno-asynchronous-unwind-tables','-I',str(out)]
 objects=[]
 for name,src in [('dbg2',out/'dbg2.c'),('receive_trace',ROOT/'source/receiver_trace_049.c'),('rf_trace',ROOT/'source/receiver_rf_trace_049.c')]:
  run([gcc,*flags,'-S',src,'-o',out/(name+'.s')]);run([tc/'gas/as-new','-mcpu=ck803','-EL',out/(name+'.s'),'-o',out/(name+'.o')]);objects.append(out/(name+'.o'))
 run([gcc,*flags,'-E','-P',out/'dbg2_entry.S','-o',out/'entry_preprocessed.s'])
 for name in ('dbg2_entry',):
  src=out/'entry_preprocessed.s'if name=='dbg2_entry'else out/(name+'.S');run([tc/'gas/as-new','-mcpu=ck803','-EL',src,'-o',out/(name+'.o')]);objects.append(out/(name+'.o'))
 elf=out/'dbg2.elf';run([tc/'ld/ld-new','--gc-sections','-T',out/'link.ld','-Map',out/'dbg2.map','-u','trace_header','-u','trace_block','-u','trace_rf_enable','-u','trace_rf_disable','-u','trace_rf_write','-u','trace_rf_read','-o',elf,*objects]);run([tc/'binutils/objcopy','-O','binary','-j','.blob',elf,out/'dbg2-blob.bin'])
 syms={x.split()[-1]:int(x.split()[0],16)for x in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(elf)],text=True).splitlines()if len(x.split())==3};blob=bytearray((out/'dbg2-blob.bin').read_bytes());assert BASE+len(blob)<=LIMIT
 off=syms['dbg_build_id']-BASE;blob[off:off+4]=bytes(4);bid=zlib.crc32(blob);struct.pack_into('<I',blob,off,bid);(out/'dbg2-blob.bin').write_bytes(blob)
 patched=bytearray(base);iram_flash=0xbfba0;sites=[(0xc074,0x300c074,'81e27210','_dbg_boot','bsr'),(iram_flash+0x24e,0x1024e,'82e1ffe5','_dbg_tramp','bsr'),(0x28b70,0x3028b70,'ffe35ce1','trace_header','bsr'),(0x28b76,0x3028b76,'ffe35be4','trace_block','bsr')]
 from firmware_scan_core import image,disassemble,at
 os.environ.setdefault('CSKY_BINUTILS',str(tc))
 im=image(R/'firmware/dm32-01.01.049-update.bin');ins=disassemble(im,R,ROOT/'runs/firmware-scan-cache');targets={0x2b440:'trace_rf_enable',0x2b4a0:'trace_rf_disable',0x2c2f4:'trace_rf_write',0x2c33c:'trace_rf_read'}
 for x in ins:
  if x['m']=='bsr' and x['o'].startswith('0x') and int(x['o'],16) in targets:
   pc=x['a'];off=iram_flash+pc-0x10000 if 0x10000<=pc<0x2f098 else pc-0x3000000;sites.append((off,pc,at(im,pc,4).hex(),targets[int(x['o'],16)],'bsr'))
 changes=[]
 for off,pc,expected,name,kind in sites:
  oldbytes=bytes(patched[off:off+4]);assert expected is None or oldbytes.hex()==expected,(name,oldbytes.hex());new=encode_branch(pc,syms[name],kind);patched[off:off+4]=new;changes.append(dict(offset=hex(off),pc=hex(pc),before=oldbytes.hex(),after=new.hex(),symbol=name))
 patched[BASE-0x3000000:BASE-0x3000000+len(blob)]=blob;assert patched[:0xc000]==base[:0xc000]and patched[0xe8000:]==base[0xe8000:]
 app=patched[0xc000:0xe8000];(out/'dbg2-receiver-049-app.bin').write_bytes(app);(out/'DM32.01.01.049-DBG2-Receiver.bin').write_bytes(update[:256]+app)
 qemu=bytearray(patched);assert qemu[0xc67e6:0xc67ea]==bytes.fromhex('20e90400');qemu[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');qemu[0xb10c:0xb110]=bytes.fromhex('ff18ffff');(out/'QEMU_ONLY_DO_NOT_FLASH.bin').write_bytes(qemu)
 writej(out/'manifest.json',dict(firmware='DM32.01.01.049',application_sha256=sha(app),blob_bytes=len(blob),build_id=f'{bid:08x}',private_iram=['0x50000','0x54000'],receive_trace='0x18007400',rf_trace='0x18007c00',vendor_loader_command='0x5f + BOOT',vendor_loader_crc32=f'{zlib.crc32(loader):08x}',symbols=syms,splices=changes));print('DBG2 bytes',len(blob),'application',sha(app),'build',f'{bid:08x}')
if __name__=='__main__':main()
