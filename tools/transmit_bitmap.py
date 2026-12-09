#!/usr/bin/env python3
"""Verify and replay a complete bitmap bundle without opening the CPS port."""
import argparse,datetime,hashlib,json,subprocess,sys,time
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bundle',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--device',required=True)
    p.add_argument('--bladerf-cli',default='bladeRF-cli')
    p.add_argument('--frequency',type=int,required=True)
    p.add_argument('--gain',type=int,default=45)
    p.add_argument('--reps',type=int,default=1)
    p.add_argument('--fire',action='store_true')
    a=p.parse_args()
    if a.reps<1:p.error('--reps must be positive')
    bundle=a.bundle.resolve();m=json.loads((bundle/'manifest.json').read_text())
    expected=['load-%02d'%i for i in range(5)]+['activate']
    if m['messages']!=expected:raise ValueError('unexpected bitmap packet order')
    image=(bundle/'screen-grey2.bin').read_bytes()
    if len(image)!=3072 or hashlib.sha256(image).hexdigest()!=m['layout']['image_sha256']:
        raise ValueError('bitmap hash or length differs')
    plans=[]
    for name in expected:
        path=bundle/name/'plan.json';q=json.loads(path.read_text())
        if q['firmware']!=m['firmware']:raise ValueError('mixed firmware bundle')
        if hashlib.sha256((path.parent/'dmr-records.bin').read_bytes()).hexdigest()!=q['frame_bytes_sha256']:
            raise ValueError(name+' modem-record hash differs')
        iq=Path(q['iq']['path']);iq=iq if iq.is_absolute() else path.parent/iq
        with iq.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
        if actual!=q['iq']['sha256']:raise ValueError(name+' IQ hash differs')
        plans.append((name,path,q))
    if not a.fire:
        print(json.dumps({'firmware':m['firmware'],'verified_messages':expected,'reps':a.reps,'frequency_hz':a.frequency,'transmitting':False},indent=2));return
    a.out.mkdir(parents=True,exist_ok=False)
    result={'firmware':m['firmware'],'frequency_hz':a.frequency,'reps':a.reps,'transmissions':[],'operator_screen_observation':'pending'}
    for name,path,q in plans:
        print('Transmitting '+name,flush=True)
        subprocess.run([sys.executable,str(Path(__file__).with_name('transmit_iq.py')),str(path),'--radio','bladerf','--device',a.device,'--bladerf-cli',a.bladerf_cli,'--frequency',str(a.frequency),'--gain',str(a.gain),'--reps',str(a.reps),'--log',str(a.out/(name+'.jsonl')),'--fire'],check=True)
        result['transmissions'].append({'message':name,'frame_sha256':q['frame_bytes_sha256'],'log':name+'.jsonl'})
        (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
        if name!='activate':time.sleep(1)
    result['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    (a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Complete. Inspect the screen before querying CPS.',flush=True)

if __name__=='__main__':main()
