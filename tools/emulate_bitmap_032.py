#!/usr/bin/env python3
"""Exercise the .032 bitmap through genuine decoded-RX handlers and natural UI."""
import hashlib,json,sys
from pathlib import Path
import emulate_bitmap_049 as B
from qemu_runtime import receiver,ok,word,read_mem,until
B.IDLE=0x423fc;B.TICK=0x42408;B.STAGE=0x3c040

def receive(c,folder):
 until(c,0x106cc)
 p=json.loads((folder/'plan.json').read_text());raw=(folder/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==p['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)];saved=c.command('g');r=receiver(c,frames,p.get('header_copies',1),p.get('warmup_blocks',0));assert word(c,B.IDLE)==B.STAGE;assert read_mem(c,B.STAGE,len(bytes.fromhex(p['staged_hex'])))==bytes.fromhex(p['staged_hex']);ok(c,'G'+saved);return {'frame_bytes_sha256':p['frame_bytes_sha256'],'trace':r}
B.receive=receive
if __name__=='__main__':
 if '--image' not in sys.argv:sys.argv+=['--image',str(B.ROOT/'firmware/dm32-01.01.032-emulator.bin')]
 B.main()
