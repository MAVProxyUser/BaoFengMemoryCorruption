#!/usr/bin/env python3
"""Validate an RF-installed .049 CPS bitmap observer before any image is staged."""
import argparse,json,hashlib
from pathlib import Path
from build_led_049 import ROOT,IDLE
from qemu_runtime import machine,pause_after,until,word,read_mem
from emulate_display_049 import receive
from query_bitmap_status import query_socket
from build_flash_label import fnv

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);m=json.loads((a.bundle/'manifest.json').read_text());v=m['layout'];body=(a.bundle/'resident-code.bin').read_bytes();r={'firmware':m['firmware'],'boundary':'one real decoded-RX activation; native CPS PSEARCH'}
 with machine(ROOT/'firmware/dm32-01.01.049-emulator.bin',a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin'}) as(c,port):
  r['receive']=receive(c,a.bundle/'activate');until(c,v['poll']);pause_after(c,.3);r['resident_matches']=read_mem(c,v['resident'],len(body))==body;r['cps_slot']=word(c,v['cps_tx_slot']);r['status']=query_socket(c,port);data=read_mem(c,v['image_address'],v['image_bytes']);expected=[f'{fnv(data[o:o+640]):08x}' for o in range(0,len(data),640)];r['expected_chunk_fnv']=expected;r['passed']=r['resident_matches'] and r['cps_slot']==v['cps_wrapper'] and r['status'].get('chunk_fnv')==expected and r['status'].get('actual_fnv')==f'{fnv(data):08x}'
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='receive'},indent=2));assert r['passed']
if __name__=='__main__':main()
