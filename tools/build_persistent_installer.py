#!/usr/bin/env python3
"""Rebuild the exact linked persistent-installer reference from bundled source."""
import argparse,hashlib,json,os,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
EXPECTED='11b607a4377a5875891706cfc4480c51082246a81bfa1aa55ac90cab6205716a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 tc=Path(os.environ.get('CSKY_BINUTILS',str(ROOT/'dependencies/binutils-build')))
 gcc=Path(os.environ.get('CSKY_GCC',str(ROOT/'dependencies/gcc-build/gcc/xgcc')))
 objects=[]
 for src in ['persistent_installer','dmr_serializer']:
  asm=a.out/(src+'.s');obj=a.out/(src+'.o')
  subprocess.run([str(gcc),'-B',str(gcc.parent)+'/', '-mcpu=ck803s','-mlittle-endian','-mno-high-registers','-msoft-float','-Os','-ffreestanding','-fno-builtin','-fno-stack-protector','-ffunction-sections','-fdata-sections','-I',str(ROOT/'source'),'-S',str(ROOT/'source'/(src+'.c')),'-o',str(asm)],check=True)
  subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(asm),'-o',str(obj)],check=True);objects.append(obj)
 entry=a.out/'persistent_entry.o';subprocess.run([str(tc/'gas/as-new'),'-mcpu=ck803','-EL',str(ROOT/'source/persistent_entry.S'),'-o',str(entry)],check=True)
 elf=a.out/'persistent-installer.elf';subprocess.run([str(tc/'ld/ld-new'),'-T',str(ROOT/'source/persistent_installer.ld'),'--gc-sections','-Map',str(a.out/'persistent-installer.map'),'-o',str(elf),str(entry),*map(str,objects)],check=True)
 binary=a.out/'persistent-agent.bin';subprocess.run([str(tc/'binutils/objcopy'),'-O','binary','-j','.text',str(elf),str(binary)],check=True)
 if sha(binary)!=EXPECTED:raise SystemExit('Linked image differs from the reference: '+sha(binary))
 for f in ['manifest.json','sector-commit-template.bin','activation-template.bin']:shutil.copy2(ROOT/'payloads/persistent-installer'/f,a.out/f)
 print(json.dumps({'bytes':binary.stat().st_size,'sha256':sha(binary),'exact_reference':True},indent=2))
if __name__=='__main__':main()
