#!/usr/bin/env python3
"""Verify that the stock receiver installs hotmic and naturally requests PTT."""
import argparse,hashlib,json,socket
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,pause_after,word,read_mem,read_pc,ok,until
from qemu_runtime import receiver
from emulate_ptt import sample,PRESS,RELEASE
from build_ptt import build,COMPLETE,TOT_COUNTER

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--image',type=Path,required=True);ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--seconds',type=float,default=12);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 plan=json.loads(a.plan.read_text());raw=(a.plan.parent/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)];code,body,layout=build(True);assert (a.plan.parent/'rx-installer.bin').read_bytes()==code
 r={'image_sha256':hashlib.sha256(a.image.read_bytes()).hexdigest(),'layout':layout,'frame_sha256':plan['frame_bytes_sha256'],'observation_seconds':a.seconds}
 env={'DM32_SPINOR':ROOT/'firmware/emulator-dataflash.bin','DM32_MODEM_LOG':a.out.resolve()/'modem.log'}
 with machine(a.image,a.out/'qemu.log',env) as (c,serial):
  pause_after(c,4);saved=c.command('g');r['trace']=receiver(c,frames,plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved);until(c,PRESS);r['press']=sample(c)
  ok(c,f'Z0,{RELEASE:x},2');old_timeout=c.sock.gettimeout();c.sock.settimeout(a.seconds);c.send_packet('c')
  try:r['stop']=c.read_packet();r['release_consumer_reached']=read_pc(c)[0]==RELEASE
  except (TimeoutError,socket.timeout):
   c.sock.settimeout(old_timeout);c.sock.sendall(b'\x03');c.read_packet();r['release_consumer_reached']=False
  finally:c.sock.settimeout(old_timeout);ok(c,f'z0,{RELEASE:x},2')
  r['after']=sample(c);r['tot_state_hex']=read_mem(c,TOT_COUNTER,8).hex();r['resident_matches']=read_mem(c,layout['resident'],len(body))==body
  r['passed']=r['resident_matches'] and r['press']['task_name']=='keys' and not r['release_consumer_reached'] and word(c,COMPLETE)==1 and r['after']['tick']-r['press']['tick']>=int(a.seconds*90)
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r[k] for k in ('passed','release_consumer_reached','press','after')},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
