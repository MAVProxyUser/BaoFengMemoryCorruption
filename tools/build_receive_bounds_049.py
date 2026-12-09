#!/usr/bin/env python3
"""Build a hash-guarded bounds repair for original-hardware DM32 stock .049."""
import argparse,hashlib,json,os,struct,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SHA='03107b6f600e7fa95105af8324cff349c0f17fe30db249c14d11e79baa8da97a'
BASE=0x030e4000
def sha(x):return hashlib.sha256(x).hexdigest()
def branch(src,dst):
 delta=(dst-src)//2
 assert (dst-src)%2==0 and -(1<<25)<=delta<(1<<25)
 v=0xe0000000|(delta&0x3ffffff)
 return struct.pack('<HH',v>>16,v&65535)
def main():
 global BASE
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--stock',type=Path,default=ROOT/'firmware/dm32-01.01.049-update.bin');p.add_argument('--out',type=Path,required=True);p.add_argument('--code-address',type=lambda x:int(x,0),default=BASE);a=p.parse_args();BASE=a.code_address;assert 0x030e4000<=BASE<=0x030e7f00 and BASE%4==0;raw=a.stock.read_bytes();assert sha(raw)==SHA,'Unsupported firmware hash';a.out.mkdir(parents=True,exist_ok=False)
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')))
 def run(*args):return subprocess.check_output([str(x)for x in args],text=True)
 run(tc/'gas/as-new','-mcpu=ck803','-EL',ROOT/'source/receive_bounds_049.S','-o',a.out/'bounds.o');run(tc/'ld/ld-new','-Ttext='+hex(BASE),'-o',a.out/'bounds.elf',a.out/'bounds.o');run(tc/'binutils/objcopy','-O','binary','-j','.text',a.out/'bounds.elf',a.out/'receive-bounds.bin')
 syms={q[2]:int(q[0],16)for line in run(tc/'binutils/nm-new','-n',a.out/'bounds.elf').splitlines()if len(q:=line.split())==3}
 body=bytearray(raw[256:]);body.extend(b'\xff'*(0xe8000-0xc000-len(body)));blob=(a.out/'receive-bounds.bin').read_bytes();off=BASE-0x300c000;assert body[off:off+len(blob)]==b'\xff'*len(blob);changes=[]
 for pc,old,name in [(0x30254c6,'80e2392f','reassembly_copy'),(0x3025510,'80e2142f','reassembly_copy'),(0x30258f4,'80e2222d','reassembly_copy'),(0x305d49c,'7ee24e6f','aprs_decode_copy'),(0x3062ca8,'02b84574','aprs_record_entry'),(0x3063692,'7ee2533e','aprs_field_copy'),(0x306371e,'7ee20d3e','aprs_field_copy')]:
  i=pc-0x300c000;assert body[i:i+4].hex()==old;new=branch(pc,syms[name]);body[i:i+4]=new;changes.append({'flash_address':hex(pc),'application_offset':hex(i),'vendor_file_offset':hex(i+256),'before':old,'after':new.hex(),'target':name,'target_address':hex(syms[name])})
 body[off:off+len(blob)]=blob
 (a.out/'dm32-01.01.049-receive-bounds-app.bin').write_bytes(body);(a.out/'dm32-01.01.049-receive-bounds-update.bin').write_bytes(raw[:256]+body)
 q=bytearray((ROOT/'firmware/dm32-01.01.049-emulator.bin').read_bytes());q[0xc000:0xc000+len(body)]=body;assert q[0xc67e6:0xc67ea]==bytes.fromhex('20e90400');q[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');q[0xb10c:0xb110]=bytes.fromhex('ff18ffff');(a.out/'QEMU_ONLY_DO_NOT_FLASH.bin').write_bytes(q)
 report={'firmware':'DM32.01.01.049','stock_update_sha256':SHA,'application_sha256':sha(body),'update_sha256':sha(raw[:256]+body),'code_address':hex(BASE),'code_bytes':len(blob),'code_hex':blob.hex(),'code_sha256':sha(blob),'reassembly_capacity':800,'aprs_record_max':70,'aprs_field_max':19,'symbols':syms,'patches':changes}
 (a.out/'manifest.json').write_text(json.dumps(report,indent=2)+'\n');(a.out/'disassembly.txt').write_text(run(tc/'binutils/objdump','-d',a.out/'bounds.elf').replace(str(a.out/'bounds.elf'),'bounds.elf'));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
