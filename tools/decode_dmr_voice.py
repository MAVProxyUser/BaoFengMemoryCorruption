#!/usr/bin/env python3
"""Decode a captured DMR return channel through the pinned DSD-FME container."""
import argparse,hashlib,json,subprocess,sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
ROOT=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('capture',type=Path)
 p.add_argument('--start',type=float,required=True);p.add_argument('--end',type=float,required=True)
 p.add_argument('--out',type=Path,required=True);p.add_argument('--image',default='baofeng-dsd-fme:cb579258');a=p.parse_args()
 subprocess.run([sys.executable,str(ROOT/'tools/iq_to_discriminator.py'),str(a.capture),'--start',str(a.start),'--end',str(a.end),'--out',str(a.out)],check=True)
 out=a.out.resolve();(out/'mbe').mkdir()
 cmd=['docker','run','--rm','-v',str(out)+':/work','-w','/work',a.image,'-fs','-i','discriminator.wav','-o','null','-w','decoded.wav','-d','mbe']
 with (out/'dsd.log').open('w') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 fs,x=wavfile.read(out/'decoded.wav');v=x.astype(float);peak=float(np.max(abs(v))) if v.size else 0
 if v.size:
  mono=v.mean(axis=1) if v.ndim==2 else v
  gain=min(64,24000/max(float(np.percentile(abs(mono),99.7)),1))
  wavfile.write(out/'decoded-listen.wav',fs,np.clip(np.rint(mono*gain),-32768,32767).astype('<i2'))
 else:gain=1
 report={'decoder_command':cmd,'sample_rate':fs,'decoded_seconds':len(x)/fs,'rms_pcm':float(np.sqrt(np.mean(v*v))) if v.size else 0,'peak_pcm':peak,'listening_gain':gain,'voice_frames_present':bool(v.size),'files':{str(f.relative_to(out)):digest(f) for f in sorted(out.rglob('*')) if f.is_file()}}
 (out/'decode-result.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='files'},indent=2))
 if not v.size:raise SystemExit('No decoded voice frames; inspect dsd.log and RF evidence.')
if __name__=='__main__':main()
