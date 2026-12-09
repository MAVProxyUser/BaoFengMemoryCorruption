#!/usr/bin/env python3
"""Overlay a guarded receive-bounds build onto the hash-pinned .049 DBG2 receiver."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bounds',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();m=json.loads((a.bounds/'manifest.json').read_text());base=ROOT/'firmware/debug-receiver-049';dm=json.loads((base/'manifest.json').read_text());app=bytearray((base/'dm32-01.01.049-debug-receiver-app.bin').read_bytes());assert sha(app)==dm['application_sha256'];blob=(a.bounds/'receive-bounds.bin').read_bytes();off=int(m['code_address'],16)-0x300c000;assert app[off:off+len(blob)]==b'\xff'*len(blob),'helper overlaps debug firmware'
for x in m['patches']:
 i=int(x['application_offset'],16);assert app[i:i+4].hex()==x['before'],x;app[i:i+4]=bytes.fromhex(x['after'])
app[off:off+len(blob)]=blob;a.out.mkdir(parents=True,exist_ok=False);(a.out/'dm32-01.01.049-receive-bounds-debug-app.bin').write_bytes(app);stock=(ROOT/'firmware/dm32-01.01.049-update.bin').read_bytes();(a.out/'dm32-01.01.049-receive-bounds-debug-update.bin').write_bytes(stock[:256]+app);q=bytearray((ROOT/'firmware/dm32-01.01.049-emulator.bin').read_bytes());q[0xc000:0xc000+len(app)]=app;q[0xc67e6:0xc67ea]=bytes.fromhex('036c036c');q[0xb10c:0xb110]=bytes.fromhex('ff18ffff');(a.out/'QEMU_ONLY_DO_NOT_FLASH.bin').write_bytes(q);m.update(application_sha256=sha(app),debug_base_sha256=dm['application_sha256'],debug_build_id=dm['build_id'],diagnostic_only=True);(a.out/'manifest.json').write_text(json.dumps(m,indent=2)+'\n');print('application SHA256',sha(app))
