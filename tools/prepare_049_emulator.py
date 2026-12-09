#!/usr/bin/env python3
"""Compose the .049 QEMU-only image from hash-identified stock inputs."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args();stock=(ROOT/'firmware/dm32-01.01.032-stock.bin').read_bytes();update=(ROOT/'firmware/dm32-01.01.049-update.bin').read_bytes()
 assert sha(stock)=='df224c5ec2e3fb7be294b98a1e06e71b82974bd07be3c9388f307c219c74e868';assert sha(update)=='03107b6f600e7fa95105af8324cff349c0f17fe30db249c14d11e79baa8da97a' and update[:9]==b'BFUV32-V2'
 body=update[256:];b=bytearray(stock[:0xc000]+body+bytes([255])*(0x100000-0xc000-len(body)));assert b[0xc67e6:0xc67ea]==bytes.fromhex('20e90400');b[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');b[0xb10c:0xb110]=bytes.fromhex('ff18ffff');a.out.parent.mkdir(parents=True,exist_ok=True)
 with a.out.open('xb') as f:f.write(b)
 print(json.dumps({'use':'QEMU only; never flash','sha256':sha(b),'bytes':len(b)},indent=2))
if __name__=='__main__':main()
