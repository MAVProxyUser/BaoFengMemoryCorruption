#!/usr/bin/env python3
"""Verify, regenerate, or send the stock-radio RF waveforms."""
import argparse,hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PLANS={'qr-049':'qr-screen-049-replace-bitmap','led-049':'led-049','aprs-led': 'aprs-led', 'led': 'led-cps', 'cps': 'led-cps', 'screen': 'lcd-pwned', 'tx': 'ptt-burst', 'hotmic': 'hotmic', 'flash': 'flash-pwnt/apply', 'flash-probe': 'flash-pwnt/probe', 'flash-restore': 'flash-pwnt/restore'}

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def plan_path(name):return ROOT/'payloads'/PLANS[name]/'plan.json'
def check(name,build=False,plan_override=None):
 p=Path(plan_override).resolve() if plan_override else plan_path(name);meta=json.loads(p.read_text());folder=p.parent
 if meta.get('schema')=='dm32-aprs-experiment/1':
  from inspect_aprs_packet import inspect
  assert inspect(folder)['passed'],'APRS packet validation failed'
  layout=json.loads((folder/'layout.json').read_text())
  assert sha(folder/'rx-installer.bin')==layout['stage_sha256'],'APRS stage differs'
  assert (folder/'aprs-content.bin').read_bytes()[100:]==(folder/'rx-installer.bin').read_bytes()
 else:
  for file,key in [('dmr-records.bin','frame_bytes_sha256'),('dmr-message.bin','content_sha256')]:
   assert sha(folder/file)==meta[key],file+' hash mismatch'
  assert (folder/'rx-installer.bin').read_bytes()==bytes.fromhex(meta['staged_hex'])
 iq=meta['iq'];target=folder/iq['path'];assert target.parent.resolve()==folder.resolve()
 lfs_pointer=target.is_file() and target.stat().st_size<1024 and target.read_bytes().startswith(b'version https://git-lfs.github.com/spec/v1\n')
 if build and (not target.exists() or lfs_pointer):
  from compile_dmr_packet import encode_iq
  raw=(folder/'dmr-records.bin').read_bytes();frames=[raw[i:i+12] for i in range(0,len(raw),12)]
  fd,tmp=tempfile.mkstemp(prefix='tx.',suffix='.tmp',dir=folder);os.close(fd);tmp=Path(tmp)
  try:
   generated=encode_iq(meta,frames,tmp,iq['format'],iq['amplitude'])
   assert generated['sha256']==iq['sha256'],'regenerated waveform differs'
   os.replace(tmp,target)
  finally:tmp.unlink(missing_ok=True)
 if not target.exists():raise SystemExit(f'{target} is absent; run payload_catalog.py build {name}')
 assert sha(target)==iq['sha256'],'IQ hash mismatch'
 print(f'{name}: verified {iq["sha256"]}',flush=True);return p
def main():
 ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='action',required=True)
 for action in ('verify','build'):
  s=sub.add_parser(action);s.add_argument('payload',choices=[*PLANS,'all'])
 s=sub.add_parser('send');s.add_argument('payload',choices=PLANS);s.add_argument('--device',required=True,help='explicit bladeRF device specification');s.add_argument('--bladerf-cli',default=shutil.which('bladeRF-cli') or str(ROOT/'dependencies/bladerf-host/build/output/bladeRF-cli'));s.add_argument('--frequency',type=int,default=145525000);s.add_argument('--gain',type=int,default=45);s.add_argument('--out',type=Path,required=True);s.add_argument('--fire',action='store_true')
 a=ap.parse_args()
 if a.action in ('verify','build'):
  for name in PLANS if a.payload=='all' else [a.payload]:check(name,a.action=='build')
  return
 plan=check(a.payload);a.out.mkdir(parents=True,exist_ok=False)
 cmd=[sys.executable,str(ROOT/'tools/transmit_iq.py'),str(plan),'--radio','bladerf','--bladerf-cli',a.bladerf_cli,'--device',a.device,'--frequency',str(a.frequency),'--gain',str(a.gain),'--reps','1','--log',str(a.out/'tx.jsonl')]
 if a.fire:cmd.append('--fire')
 subprocess.run(cmd,check=True)
if __name__=='__main__':main()
