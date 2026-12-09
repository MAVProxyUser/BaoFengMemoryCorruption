#!/usr/bin/env python3
"""Deliver a TX candidate through stock decoded RX and observe real PTT consumers."""
import argparse,hashlib,json
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,pause_after,word,read_mem,ok,until
from qemu_runtime import receiver,cps_query
from qemu_runtime import values
from build_ptt import build,STATE,COMPLETE
PRESS=0x0305b54c
RELEASE=0x03012d6a
def sample(c):
 r=values(c);r['payload_state']=word(c,STATE);r['complete']=word(c,COMPLETE)
 tcb=r['current_tcb'];name=word(c,tcb+0x20);r['task_name']=read_mem(c,name,32).split(b'\0')[0].decode('ascii','replace')
 return r
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--image',type=Path,required=True);ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 plan=json.loads(a.plan.read_text());raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)]
 code,body,layout=build();assert (a.plan.parent/'rx-installer.bin').read_bytes()==code
 r={'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'layout':layout,'frame_sha256':plan['frame_bytes_sha256']}
 env={'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin','DM32_MODEM_LOG':a.out.resolve()/'modem.log','DM32_FD6818_LOG':1}
 with machine(a.image,a.out/'qemu.log',env) as (c,serial):
  pause_after(c,4);r['before']=sample(c);saved=c.command('g');r['trace']=receiver(c,frames,plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved)
  until(c,PRESS);r['press']=sample(c)
  pause_after(c,.7);r['held']=sample(c)
  until(c,RELEASE);r['release']=sample(c)
  pause_after(c,1);r['after']=sample(c);r['resident_matches']=read_mem(c,layout['resident'],len(body))==body
  r['cps_reply_hex']=cps_query(c,serial).hex()
  r['passed']=r['resident_matches'] and r['press']['task_name']=='keys' and r['release']['task_name']=='keys' and r['after']['complete']==1 and r['cps_reply_hex']=='06524345464c4147'
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r[k] for k in ('passed','press','held','release','after','cps_reply_hex')},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
