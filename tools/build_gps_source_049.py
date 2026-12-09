#!/usr/bin/env python3
"""Build the bench channel-7 GPS request/receive test firmware."""
import argparse,json,os,subprocess,sys
from pathlib import Path
from build_display_transmitter_049 import ROOT,R,SHA049,sha,writej,BASE,LIMIT
from build_gps_return_049 import compile_c
PATCH=Path(os.environ.get('DM32_PATCH_TOOLS',str(ROOT/'dependencies/dm32uv-re')))
sys.path.insert(0,str(PATCH/'tools/src/dm32_patch_tools'))
from build_patch import encode_branch

def main():
 global BASE
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--payload',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--dbg-base',type=Path);p.add_argument('--source-file',type=Path,default=ROOT/'source/gps_source_049.c');a=p.parse_args();a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
 update=(R/'firmware/dm32-01.01.049-update.bin').read_bytes();stock=(R/'firmware/dm32-01.01.032-stock.bin').read_bytes();assert sha(update)==SHA049;base=stock[:0xc000]+update[256:];base+=b'\xff'*(0x100000-len(base));assert base[BASE-0x3000000:LIMIT-0x3000000]==b'\xff'*(LIMIT-BASE)
 dbg_symbols={}
 if a.dbg_base:
  dbg_symbols=json.loads((a.dbg_base/'manifest.json').read_text())['symbols'];debug_app=(a.dbg_base/'dbg2-receiver-049-app.bin').read_bytes();base=base[:0xc000]+debug_app+base[0xc000+len(debug_app):];BASE=0x030e5000;assert base[BASE-0x3000000:LIMIT-0x3000000]==b'\xff'*(LIMIT-BASE)
 payload_manifest=json.loads((a.payload/'manifest.json').read_text());messages=payload_manifest['messages'];raw=b''
 for name in messages:
  part=(a.payload/name/'dmr-records.bin').read_bytes();assert len(part)==148*12;raw+=part[64*12:]
 (a.out/'gps_source_generated.h').write_text('#define QUERY_PACKETS '+str(len(messages))+'u\nstatic const unsigned char query_records[]={'+','.join(hex(x)for x in raw)+'};\n')
 blob,syms=compile_c(a.source_file,a.out,BASE+0x40,('GPS_SOURCE_DBG='+str(int(bool(a.dbg_base)))+'u',))
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')));(a.out/'entry.S').write_text('.text\n.global startup_entry,idle_entry\nstartup_entry:\n push r15\n lrw r3,'+hex(syms['source_init'])+'\n jsr r3\n lrw r3,0x2e158\n jsr r3\n pop r15\nidle_entry:\n push r15\n lrw r3,'+hex(syms['source_poll'])+'\n jsr r3\n lrw r3,0x426c4\n ld.w r3,(r3,0)\n pop r15\n')
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(a.out/'entry.S'),'-o',str(a.out/'entry.o')],check=True);subprocess.run([str(tc/'ld/ld-new'),'-Ttext='+hex(BASE),'-o',str(a.out/'entry.elf'),str(a.out/'entry.o')],check=True);subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(a.out/'entry.elf'),str(a.out/'entry.bin')],check=True)
 if dbg_symbols:
  entry_text=(a.out/'entry.S').read_text().replace('startup_entry:\n push r15\n','startup_entry:\n push r15\n lrw r3,'+hex(dbg_symbols['dbg_boot_c'])+'\n jsr r3\n');(a.out/'entry.S').write_text(entry_text)
  subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(a.out/'entry.S'),'-o',str(a.out/'entry.o')],check=True);subprocess.run([str(tc/'ld/ld-new'),'-Ttext='+hex(BASE),'-o',str(a.out/'entry.elf'),str(a.out/'entry.o')],check=True);subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(a.out/'entry.elf'),str(a.out/'entry.bin')],check=True)
 entry=(a.out/'entry.bin').read_bytes();es={x.split()[-1]:int(x.split()[0],16)for x in subprocess.check_output([str(tc/'binutils/nm-new'),'-n',str(a.out/'entry.elf')],text=True).splitlines()if len(x.split())==3};assert len(entry)<=64;allblob=entry+b'\xff'*(64-len(entry))+blob;assert BASE+len(allblob)<LIMIT;syms.update(es)
 patched=bytearray(base);changes=[]
 for off,pc,old,name in [(0xc074,0x0300c074,'81e27210','startup_entry'),(0xc026e,0x106ce,'75126093','idle_entry'),(0x28b70,0x3028b70,'ffe35ce1','source_header'),(0x28b76,0x3028b76,'ffe35be4','source_block')]:
  if not dbg_symbols:assert patched[off:off+4]==bytes.fromhex(old)
  else:old=patched[off:off+4].hex()
  new=encode_branch(pc,syms[name],'bsr');patched[off:off+4]=new;changes.append(dict(offset=hex(off),before=old,after=new.hex(),symbol=name))
 if 'source_dispatch' in syms:
  off=0x239be;pc=0x30239be;old=bytes(patched[off:off+4]);assert old==encode_branch(pc,0x30285f0,'bsr');new=encode_branch(pc,syms['source_dispatch'],'bsr');patched[off:off+4]=new;changes.append(dict(offset=hex(off),before=old.hex(),after=new.hex(),symbol='source_dispatch'))
 patched[BASE-0x3000000:BASE-0x3000000+len(allblob)]=allblob;assert patched[:0xc000]==base[:0xc000]and patched[0xe8000:]==base[0xe8000:];app=patched[0xc000:0xe8000];(a.out/'gps-source-049-app.bin').write_bytes(app);(a.out/'DM32.01.01.049-GPS-Request-Receiver.bin').write_bytes(update[:256]+app)
 qemu=bytearray(patched);assert qemu[0xc67e6:0xc67ea]==bytes.fromhex('20e90400');qemu[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');qemu[0xb10c:0xb110]=bytes.fromhex('ff18ffff');(a.out/'QEMU_ONLY_DO_NOT_FLASH.bin').write_bytes(qemu)
 writej(a.out/'manifest.json',dict(firmware='DM32.01.01.049',application_sha256=sha(app),payload_sha256=sha(raw),blob_bytes=len(allblob),symbols=syms,splices=changes,physical_channels=[7],frequency_hz=144125000,source_id=1234567,receiver_id=123,reply_destination=payload_manifest.get('reply_destination','request source ID'),receiver_display={'source_id':'latest validated GPS-status sender','fix_status':'valid, no fix, or waiting','coordinates':'last valid RMC position, decimal degrees; retained on loss of fix','packet_count':'complete CRC-validated GPS-status messages'},receiver_debug_writes=False));print('GPS sender bytes',len(allblob),'application SHA',sha(app))
if __name__=='__main__':main()
