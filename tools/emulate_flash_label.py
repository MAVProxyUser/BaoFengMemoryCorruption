#!/usr/bin/env python3
"""Exercise the real decoded RX-to-program-flash driver path in QEMU.

Program flash in this QEMU is ROM. A fresh-sector run must reach the genuine
erase/program routines with correct arguments, then fail its full readback.
It must never be reported as a successful emulated flash write.
"""
import argparse,hashlib,json
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,read_mem,word,pause_after,until,ok
from qemu_runtime import receiver
from build_flash_label import SECTOR,BUFFER
from read_flash_report import query,decode
def sha(b):return hashlib.sha256(b).hexdigest()
def reg(c,n):return int.from_bytes(bytes.fromhex(c.command(f'p{n:x}')),'little')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,required=True);p.add_argument('--plan',type=Path,required=True);p.add_argument('--already-patched',action='store_true');p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    plan=json.loads(a.plan.read_text());layout=plan['flash_payload'];raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert sha(raw)==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)];body=(a.plan.parent/'resident-code.bin').read_bytes();assert sha(body)==layout['resident_sha256']
    stock=(ROOT/'firmware/dm32-01.01.032-stock.bin').read_bytes();expected=bytearray(stock[0xbc000:0xbd000]);expected[0xd70:0xd74]=b'Menu' if layout['restore'] else b'PWNT'
    r={'scope':'decoded RX and real stock flash-driver calls; QEMU program flash remains ROM','image_sha256':sha(a.image.read_bytes()),'frame_sha256':sha(raw),'layout':layout}
    with machine(a.image,a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin','DM32_GRAMDUMP':a.out.resolve()/'gram.raw','DM32_GRAMQUIET':50}) as (c,serial_port):
        pause_after(c,3);r['before_sha256']=sha(read_mem(c,SECTOR,4096));saved=c.command('g')
        r['rx_trace']=receiver(c,frames,plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved)
        dry=layout.get('dry_run',False)
        if not a.already_patched and not dry:
            until(c,layout['erase'])
            r['erase_entry']={'pc':reg(c,72),'address':reg(c,0),'length':reg(c,1),'psr':reg(c,89),'buffer_sha256':sha(read_mem(c,BUFFER,4096))}
            r['resident_matches']=read_mem(c,layout['resident'],len(body))==body
            until(c,layout['program'])
            r['program_entry']={'pc':reg(c,72),'address':reg(c,0),'length':reg(c,1),'source':reg(c,2),'buffer_sha256':sha(read_mem(c,BUFFER,4096))}
        for _ in range(12):
            pause_after(c,.5)
            if word(c,layout['status']) in (2,3,4,5):break
        r['status']=word(c,layout['status']);r['after_sha256']=sha(read_mem(c,SECTOR,4096));r['idle_hook']=word(c,0x423fc)
        if layout.get('draw_text'):r['draw_text']=read_mem(c,layout['draw_text'],12).split(b'\0')[0].decode('ascii','replace')
        if layout.get('report'):
            c.send_packet('c')
            try:r['cps_report']=decode(query(f'socket://127.0.0.1:{serial_port}'))
            finally:c.sock.sendall(b'\x03');c.read_packet()
        if a.already_patched:r['passed']=r['status']==2 and r['before_sha256']==r['after_sha256']==sha(expected)
        elif dry:r['passed']=r['status']==5 and r['after_sha256']==r['before_sha256'] and r['cps_report']['status']==5
        else:
            e,w=r['erase_entry'],r['program_entry']
            r['passed']=(r['resident_matches'] and e['address']==w['address']==SECTOR and e['length']==w['length']==4096 and w['source']==BUFFER and e['buffer_sha256']==w['buffer_sha256']==sha(expected) and r['status']==4 and r['after_sha256']==r['before_sha256'] and r['idle_hook']==0)
    (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='rx_trace'},indent=2))
    if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
