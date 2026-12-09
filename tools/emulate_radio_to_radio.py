#!/usr/bin/env python3
"""Exercise every OTA staging write and the actual stock transmitter queue."""
import argparse,json,hashlib,struct
from pathlib import Path
from qemu_runtime import machine
from qemu_runtime import ROOT,pause_after,word,read_mem,ok,until
from qemu_runtime import receiver
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--bundle',type=Path,required=True);p.add_argument('--load-bundle',type=Path,help='use another real decoded-RX staging sequence');p.add_argument('--spinor',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 layout=json.loads((a.bundle/'manifest.json').read_text());expected=(a.bundle/'recipient-dmr-records.bin').read_bytes();r={'scope':'genuine stock decoded RX handlers and TX queue; no RF emulation','layout':layout,'loads':[]}
 env={'DM32_SPINOR':a.spinor.resolve(),'DM32_MODEM_LOG':a.out.resolve()/'modem.log','DM32_FD6818_LOG':1}
 with machine(ROOT/'firmware/dm32-01.01.032-emulator.bin',a.out/'qemu.log',env) as (c,serial):
  pause_after(c,2)
  load_bundle=a.load_bundle or a.bundle;load_layout=json.loads((load_bundle/'manifest.json').read_text());r['load_bundle']=str(load_bundle)
  for folder in (*load_layout.get('loads',['load-0','load-1','load-2']),'trigger'):
   path=(a.bundle if folder=='trigger' else load_bundle)/folder;plan=json.loads((path/'plan.json').read_text());raw=(path/'dmr-records.bin').read_bytes();assert hashlib.sha256(raw).hexdigest()==plan['frame_bytes_sha256'];frames=[raw[i:i+12] for i in range(0,len(raw),12)]
   saved=c.command('g');trace=receiver(c,frames,plan.get('header_copies',1),plan.get('warmup_blocks',0));ok(c,'G'+saved)
   if folder!='trigger':
    if 'onehop_load' in plan:
     until(c,0x3c040);caller=int.from_bytes(bytes.fromhex(c.command('pf')),'little');until(c,caller)
     item=plan['onehop_load'];got=read_mem(c,item['address'],item['length']);assert hashlib.sha256(got).hexdigest()==item['sha256']
    else:got=read_mem(c,plan['target'],len(bytes.fromhex(plan['payload_hex'])));assert got==bytes.fromhex(plan['payload_hex'])
    r['loads'].append({'name':folder,'bytes':len(got),'sha256':hashlib.sha256(got).hexdigest()})
   else:
    r['trigger_trace']=trace
    until(c,0x3c040);caller=int.from_bytes(bytes.fromhex(c.command('pf')),'little');until(c,caller)
   if folder!='trigger':pause_after(c,.1)
  r['staged_matches']=read_mem(c,layout['data'],len(expected))==expected
  for _ in range(40):
   pause_after(c,.25)
   phase=word(c,layout['report']+8)
   if phase in (3,4,5,6) or (phase==2 and word(c,layout['report']+12)>=40):break
  r['report_words']=list(struct.unpack('<6I',read_mem(c,layout['report']+8,24)))
  r['vfo']=read_mem(c,0x3df50,16).hex();r['pool']=read_mem(c,0x3c56c,50*36).hex();r['queue_heads']=read_mem(c,0x3c44c+0xa4,16).hex();r['idle_hook']=word(c,0x423fc)
  r['passed']=r['staged_matches'] and r['report_words'][2]==int(layout['data_fnv'],16) and ((layout.get('probe') and r['report_words'][0]==6) or (r['report_words'][0] in (2,3) and r['report_words'][1]>=40 and r['report_words'][3:5]==[14412500,14412500]))
 (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k not in ('trigger_trace','pool')},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
