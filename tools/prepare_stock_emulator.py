#!/usr/bin/env python3
"""Verify the stock .032 dump and create its emulator-only compatibility image."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FULL_SHA='df224c5ec2e3fb7be294b98a1e06e71b82974bd07be3c9388f307c219c74e868'
APP_SHA='1f862f423196295dad0bf441e5625af40209528a5f2b8a96daab7b998794c1dc'
def sha(b): return hashlib.sha256(b).hexdigest()

def emulation(raw):
    b=bytearray(raw)
    if b[0xc741e:0xc7422]!=bytes.fromhex('20e90400'):
        raise ValueError('unexpected emulator authentication patch site')
    b[0xc741e:0xc7422]=bytes.fromhex('036c036c')
    b[0xb10c:0xb110]=bytes.fromhex('ff18ffff')
    return bytes(b)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,default=ROOT/'firmware/dm32-01.01.032-stock.bin');p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 raw=a.image.read_bytes()
 if sha(raw)!=FULL_SHA or sha(raw[0xc000:0xe8000])!=APP_SHA:raise SystemExit('Stock .032 hash mismatch')
 a.out.mkdir(parents=True,exist_ok=False);result=emulation(raw);(a.out/'dm32-01.01.032-emulator.bin').write_bytes(result)
 print(json.dumps({'stock_sha256':sha(raw),'emulator_sha256':sha(result),'image':'dm32-01.01.032-emulator.bin'},indent=2))
if __name__=='__main__':main()
