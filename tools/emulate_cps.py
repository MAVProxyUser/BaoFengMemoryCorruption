#!/usr/bin/env python3
"""Deliver the LED/CPS packet through stock RX and query the real serial reply."""
import argparse,hashlib,json
from pathlib import Path
from qemu_runtime import ROOT,machine,receiver,cps_query,pause_after,word,read_mem,ok
from build_led_cps import build,RESIDENT,CPS_TX,CPS_WRAPPER,REPLIES
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--image',type=Path,required=True);p.add_argument('--plan',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 meta=json.loads(a.plan.read_text());raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==meta['frame_bytes_sha256'];code,body,layout=build();assert code==(a.plan.parent/'rx-installer.bin').read_bytes()
 r={'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'frame_sha256':meta['frame_bytes_sha256']}
 with machine(a.image,a.out/'qemu.log',{'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin'}) as (c,serial):
  pause_after(c,4);saved=c.command('g');r['trace']=receiver(c,[raw[i:i+12] for i in range(0,len(raw),12)],meta.get('header_copies',1),meta.get('warmup_blocks',0));ok(c,'G'+saved);pause_after(c,1)
  r['resident_matches']=read_mem(c,RESIDENT,len(body))==body;r['cps_tx']=word(c,CPS_TX);r['reply_hex']=cps_query(c,serial).hex();r['reply_count']=word(c,REPLIES)
 r['passed']=r['resident_matches'] and r['cps_tx']==CPS_WRAPPER and r['reply_hex']=='06524345464c4147' and r['reply_count']>0
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='trace'},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
