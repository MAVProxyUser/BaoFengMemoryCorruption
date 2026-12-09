#!/usr/bin/env python3
"""Build, inspect and reproduce the stock DM-32UV proofs."""
import argparse,os,shutil,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
TOOLS=ROOT/'tools';sys.path.insert(0,str(TOOLS))
import payload_catalog as C
GENERATORS={'qr-049':'build_qr_screen_049.py','led-049':'build_led_049.py','aprs-led':'build_aprs_led.py','led':'build_led_cps.py','cps':'build_led_cps.py','screen':'build_lcd_pwned.py','tx':'build_ptt.py','hotmic':'build_hotmic.py','flash':'build_flash_label.py','flash-probe':'build_flash_label.py','flash-restore':'build_flash_label.py'}
def run(script,*args):subprocess.run([sys.executable,str(TOOLS/script),*map(str,args)],check=True)
def bladerf():return os.environ.get('BLADERF_CLI') or shutil.which('bladeRF-cli') or str(ROOT/'dependencies/bladerf-host/build/output/bladeRF-cli')
def radios(p):
 p.add_argument('--device',default=os.environ.get('BLADERF_DEVICE'));p.add_argument('--bladerf-cli',default=bladerf());p.add_argument('--frequency',type=int,default=145525000);p.add_argument('--gain',type=int,default=45)
def main():
 p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='action',required=True)
 x=s.add_parser('setup');x.add_argument('component',choices=['bladerf','hackrf','dsd','qemu','binutils','gcc','rfoundry'])
 x=s.add_parser('fpga');radios(x);x.add_argument('--file',type=Path,default=ROOT/'dependencies/firmware/hostedxA9.rbf')
 for action in ['prepare','check']:
  x=s.add_parser(action);x.add_argument('payload',choices=[*C.PLANS,'all']);x.add_argument('--plan',type=Path)
 x=s.add_parser('build');x.add_argument('payload',choices=GENERATORS);x.add_argument('--dst',type=int,default=123);x.add_argument('--out',type=Path,required=True)
 x=s.add_parser('send');x.add_argument('payload',choices=C.PLANS);x.add_argument('--plan',type=Path);radios(x);x.add_argument('--out',type=Path,required=True);x.add_argument('--fire',action='store_true')
 for action in ['query','reset']:
  x=s.add_parser(action);x.add_argument('--port',required=True);x.add_argument('--log',type=Path)
  if action=='query':x.add_argument('--expect',choices=['flag','stock','any'],default='flag')
 x=s.add_parser('capture');x.add_argument('payload',choices=C.PLANS);x.add_argument('--plan',type=Path);radios(x);x.add_argument('--hackrf-serial',default=os.environ.get('HACKRF_SERIAL'));x.add_argument('--hackrf-transfer');x.add_argument('--seconds',type=float,default=60);x.add_argument('--out',type=Path,required=True)
 x=s.add_parser('decode');x.add_argument('capture',type=Path);x.add_argument('--start',type=float,required=True);x.add_argument('--end',type=float,required=True);x.add_argument('--out',type=Path,required=True)
 for action in ['plot-rf','plot-audio']:
  x=s.add_parser(action);x.add_argument('directory',type=Path)
 x=s.add_parser('qemu');x.add_argument('payload',choices=['qr-049','led-049','aprs-led','led','cps','screen','tx','hotmic','flash','flash-probe','flash-restore']);x.add_argument('--plan',type=Path);x.add_argument('--dataflash',type=Path);x.add_argument('--out',type=Path,required=True)
 x=s.add_parser('verify');x.add_argument('--with-toolchain',action='store_true');x.add_argument('--out',type=Path)
 s.add_parser('toc')
 a=p.parse_args()
 if a.action=='setup':
  component='csky_gcc' if a.component=='gcc' else a.component
  subprocess.run(['bash',str(TOOLS/f'bootstrap_{component}.sh')],check=True);return
 if a.action=='fpga':
  if not a.device:p.error('--device or BLADERF_DEVICE is required')
  if C.sha(a.file)!='3004467110e2b2790c8f6128f998c2149905a88eed91a87f11af3db524d60c65':p.error('FPGA hash mismatch')
  subprocess.run([a.bladerf_cli,'-d',a.device,'-l',str(a.file),'-e','version; info'],check=True);return
 if a.action in ('prepare','check'):
  if a.plan and a.payload=='all':p.error('--plan requires one payload')
  for n in C.PLANS if a.payload=='all' else [a.payload]:C.check(n,a.action=='prepare',a.plan)
  return
 if a.action=='build':
  flags=['--restore-cps'] if a.payload=='qr-049' else ['--dry-run'] if a.payload=='flash-probe' else ['--restore'] if a.payload=='flash-restore' else []
  run(GENERATORS[a.payload],*flags,'--dst',a.dst,'--iq','sc16q11','--out',a.out);return
 if a.action=='send':
  if not a.device:p.error('--device or BLADERF_DEVICE is required')
  plan=C.check(a.payload,plan_override=a.plan);a.out.mkdir(parents=True,exist_ok=False)
  run('transmit_iq.py',plan,'--radio','bladerf','--bladerf-cli',a.bladerf_cli,'--device',a.device,'--frequency',a.frequency,'--gain',a.gain,'--reps',1,'--log',a.out/'transmission.jsonl',*(['--fire'] if a.fire else []));return
 if a.action in ('query','reset'):
  args=[a.action,'--port',a.port]
  if a.action=='query':args+=['--expect',a.expect]
  if a.log:args+=['--log',a.log]
  run('cps_client.py',*args);return
 if a.action=='capture':
  if not a.device or not a.hackrf_serial:p.error('Select BLADERF_DEVICE and HACKRF_SERIAL')
  args=['--plan',C.check(a.payload,plan_override=a.plan),'--device',a.device,'--bladerf-cli',a.bladerf_cli,'--frequency',a.frequency,'--gain',a.gain,'--hackrf-serial',a.hackrf_serial,'--seconds',a.seconds,'--out',a.out]
  if a.hackrf_transfer:args+=['--hackrf-transfer',a.hackrf_transfer]
  run('capture_rf.py',*args);return
 if a.action=='decode':run('decode_dmr_voice.py',a.capture,'--start',a.start,'--end',a.end,'--out',a.out);return
 if a.action=='plot-rf':run('plot_hackrf_tx.py',a.directory);return
 if a.action=='plot-audio':run('plot_dmr_audio.py',a.directory);return
 if a.action=='qemu':
  if a.payload=='qr-049':
   run('emulate_display_049.py','--packet',(a.plan or C.plan_path(a.payload)).parent,'--out',a.out);return
  if a.payload=='led-049':
   run('emulate_led_049.py','--packet',(a.plan or C.plan_path(a.payload)).parent,*(['--dataflash',a.dataflash] if a.dataflash else []),'--out',a.out);return
  if a.payload=='aprs-led':
   if not a.dataflash:p.error('APRS QEMU requires --dataflash from the configured bench radio')
   run('emulate_aprs_receive.py','--packet',(a.plan or C.plan_path(a.payload)).parent,'--dataflash',a.dataflash,'--break-popup','--entry','0x3c092','--out',a.out);return
  script={'led':'emulate_led.py','cps':'emulate_cps.py','screen':'emulate_lcd.py','tx':'emulate_ptt.py','hotmic':'emulate_hotmic.py'}.get(a.payload,'emulate_flash_label.py')
  run(script,'--image',ROOT/'firmware/dm32-01.01.032-emulator.bin','--plan',a.plan or C.plan_path(a.payload),'--out',a.out);return
 if a.action=='verify':run('verify_payload_sources.py',*(['--with-toolchain'] if a.with_toolchain else []),*(['--out',a.out] if a.out else []));return
 if a.action=='toc':run('update_toc.py')
if __name__=='__main__':main()
