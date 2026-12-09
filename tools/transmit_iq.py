#!/usr/bin/env python3
"""Replay one packet_lab IQ artifact on an explicitly selected SDR; log failures."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import time

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('plan',type=Path)
    ap.add_argument('--radio',choices=['hackrf','bladerf'],required=True)
    ap.add_argument('--device',required=True,help='HackRF serial or bladeRF device spec')
    ap.add_argument('--bladerf-cli',default='bladeRF-cli',help='path to the bladeRF CLI')
    ap.add_argument('--frequency',type=int,required=True)
    ap.add_argument('--gain',type=int,required=True)
    ap.add_argument('--amp-enable',choices=['0','1'],default='0')
    ap.add_argument('--reps',type=int,default=1)
    ap.add_argument('--fire',action='store_true')
    ap.add_argument('--log',type=Path,required=True)
    a=ap.parse_args();plan=json.loads(a.plan.read_text());iq=plan['iq'];path=Path(iq['path'])
    if not path.is_absolute():path=(a.plan.resolve().parent/path).resolve()
    if hashlib.sha256(path.read_bytes()).hexdigest()!=iq['sha256']:raise ValueError('IQ hash mismatch')
    if a.reps<1:raise ValueError('reps must be positive')
    fs=str(iq['sample_rate'])
    if a.radio=='hackrf':
        if iq['format']!='cs8':raise ValueError('hackrf_transfer needs signed cs8, not offset-binary cu8')
        cmd=['hackrf_transfer','-d',a.device,'-t',str(path),'-f',str(a.frequency),'-s',fs,'-a',a.amp_enable,'-x',str(a.gain)]
    else:
        if iq['format']!='sc16q11':raise ValueError('bladeRF requires sc16q11')
        if any(x in str(path) for x in '\n\r;"'):raise ValueError('path cannot be represented in bladeRF command language')
        settings=f'set frequency tx1 {a.frequency}; set samplerate tx1 {fs}; set bandwidth tx1 1500000; set gain tx1 {a.gain}; tx config file="{path}" format=bin repeat=1 channel=1; tx start; tx wait; tx'
        cmd=[a.bladerf_cli,'-d',a.device,'-e',settings]
    print(json.dumps({'command':cmd,'reps':a.reps,'transmitting':a.fire},indent=2))
    if not a.fire:return
    with a.log.open('x') as log:
        for attempt in range(a.reps):
            start=time.monotonic()
            entry={'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'attempt':attempt+1,
                   'plan':str(a.plan.resolve()),'iq_sha256':iq['sha256'],'command':cmd}
            try:
                r=subprocess.run(cmd,capture_output=True,text=True,timeout=max(30,iq['duration_seconds']+20))
                entry.update(returncode=r.returncode,stdout=r.stdout,stderr=r.stderr)
                if a.radio=='bladerf' and ('[ERROR' in r.stderr or 'Error:' in r.stderr or 'Error:' in r.stdout):
                    entry['cli_error']=True
            except (OSError,subprocess.TimeoutExpired) as e:
                entry.update(returncode=None,error=str(e))
            entry['seconds']=time.monotonic()-start
            log.write(json.dumps(entry)+'\n');log.flush()
            if entry['returncode']!=0 or entry.get('cli_error'):raise SystemExit(f'SDR command failed ({entry["returncode"]}); see {a.log}')

if __name__=='__main__':main()
