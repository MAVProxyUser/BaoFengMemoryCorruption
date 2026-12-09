#!/usr/bin/env python3
"""Independently capture one verified bladeRF replay with the attached HackRF."""
import argparse,datetime,hashlib,json,signal,subprocess,sys,time,shutil
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--plan',type=Path,default=ROOT/'payloads/ptt-burst/plan.json');ap.add_argument('--seconds',type=float,default=20);ap.add_argument('--lna',type=int,default=0);ap.add_argument('--vga',type=int,default=16);ap.add_argument('--baseline-seconds',type=float,default=2);ap.add_argument('--sample-rate',type=int,default=8000000);ap.add_argument('--rx-center',type=int);ap.add_argument('--bandwidth',type=int,default=1750000);ap.add_argument('--tx-frequency','--frequency',dest='tx_frequency',type=int,default=145525000);ap.add_argument('--observe-frequency',type=int)
 ap.add_argument('--hackrf-transfer',default=shutil.which('hackrf_transfer') or str(ROOT/'dependencies/hackrf-host/build/hackrf-tools/src/hackrf_transfer'));ap.add_argument('--hackrf-serial',default=os.environ.get('HACKRF_SERIAL'));ap.add_argument('--bladerf-cli',default=shutil.which('bladeRF-cli') or str(ROOT/'dependencies/bladerf-host/build/output/bladeRF-cli'));ap.add_argument('--device',default=os.environ.get('BLADERF_DEVICE'));ap.add_argument('--gain',type=int,default=45);a=ap.parse_args()
 if not a.device or not a.hackrf_serial:ap.error('--device/BLADERF_DEVICE and --hackrf-serial/HACKRF_SERIAL are required')
 rate=a.sample_rate;target=a.tx_frequency;center=a.rx_center if a.rx_center is not None else target-250000;serial=a.hackrf_serial;plan=json.loads(a.plan.read_text());iq=plan['iq'];iqpath=a.plan.resolve().parent/iq['path']
 assert digest(iqpath)==iq['sha256']
 assert a.seconds>=a.baseline_seconds+iq['duration_seconds']+5
 a.out.mkdir(parents=True,exist_ok=False);raw=a.out/'rx.cs8'
 rx=[a.hackrf_transfer,'-d',serial,'-r',str(raw),'-f',str(center),'-s',str(rate),'-b',str(a.bandwidth),'-a','0','-p','0','-l',str(a.lna),'-g',str(a.vga),'-n',str(int(a.seconds*rate)),'-B']
 tx=[sys.executable,str(ROOT/'tools/transmit_iq.py'),str(a.plan),'--radio','bladerf','--bladerf-cli',a.bladerf_cli,'--device',a.device,'--frequency',str(target),'--gain',str(a.gain),'--reps','1','--log',str(a.out/'tx.jsonl'),'--fire']
 r={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'receiver_command':rx,'transmitter_command':tx,'sample_rate':rate,'center_hz':center,'target_hz':a.observe_frequency if a.observe_frequency is not None else target,'transmitter_hz':target,'format':'signed int8 interleaved I,Q','iq_sha256':iq['sha256'],'serial_commands_sent':False,'events':[],'passed':False}
 def mark(name):r['events'].append({'name':name,'monotonic_seconds':time.monotonic(),'capture_bytes':raw.stat().st_size if raw.exists() else 0})
 p=None
 try:
  with (a.out/'receiver.log').open('w') as log:
   p=subprocess.Popen(rx,stdout=log,stderr=log);mark('receiver_started');deadline=time.monotonic()+12
   while not raw.exists() or raw.stat().st_size<int(a.baseline_seconds*rate)*2:
    if p.poll() is not None:raise RuntimeError('HackRF exited before baseline completed')
    if time.monotonic()>deadline:raise RuntimeError('HackRF did not deliver baseline samples')
    time.sleep(.025)
   mark('bladeRF_command_start');subprocess.run(tx,check=True);mark('bladeRF_command_end')
   r['receiver_returncode']=p.wait(timeout=a.seconds+10);mark('receiver_end')
  r['capture_bytes']=raw.stat().st_size;r['capture_sha256']=digest(raw)
  r['passed']=r['receiver_returncode']==0 and r['capture_bytes']==int(a.seconds*rate)*2
 except Exception as e:r['error']=repr(e)
 finally:
  if p is not None and p.poll() is None:
   p.send_signal(signal.SIGINT)
   try:p.wait(timeout=5)
   except subprocess.TimeoutExpired:p.kill();p.wait()
  (a.out/'result.json').write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps({k:r.get(k) for k in ('passed','capture_bytes','capture_sha256','error')},indent=2))
 if not r['passed']:raise SystemExit(1)
if __name__=='__main__':main()
