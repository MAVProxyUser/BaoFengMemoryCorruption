#!/usr/bin/env python3
"""Assemble and verify the GPIO LED routine used by the returning resident."""
import argparse,hashlib,os,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')))
 obj=a.out/'led-gpio.o';elf=a.out/'led-gpio.elf';binary=a.out/'led-gpio-routine.bin'
 subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL','-o',str(obj),str(ROOT/'source/led-gpio-routine.S')],check=True)
 subprocess.run([str(tc/'ld/ld-new'),'-Ttext=0x43000','-e','_start','-o',str(elf),str(obj)],check=True)
 subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(elf),str(binary)],check=True)
 if binary.read_bytes()!=(ROOT/'source/led-gpio-routine.bin').read_bytes():raise SystemExit('LED routine differs')
 print(hashlib.sha256(binary.read_bytes()).hexdigest())
if __name__=='__main__':main()
