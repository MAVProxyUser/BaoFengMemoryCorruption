#!/usr/bin/env python3
"""Plot relative channel power and a narrowband HackRF spectrogram."""
import argparse,csv,json
from pathlib import Path
import os
_CACHE=Path(__file__).resolve().parents[1]/'runs/.cache'
os.environ.setdefault('MPLCONFIGDIR',str(_CACHE/'matplotlib'))
os.environ.setdefault('XDG_CACHE_HOME',str(_CACHE))
Path(os.environ['MPLCONFIGDIR']).mkdir(parents=True,exist_ok=True)
(Path(os.environ['XDG_CACHE_HOME'])/'fontconfig').mkdir(parents=True,exist_ok=True)
import numpy as np
from scipy import fft
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def runs(mask,t,join=.080):
 ix=np.flatnonzero(mask)
 if not len(ix):return []
 cuts=np.flatnonzero(np.diff(t[ix])>join)+1
 return [(float(t[g[0]]),float(t[g[-1]])) for g in np.split(ix,cuts) if len(g)]

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('capture',type=Path);a=ap.parse_args();d=a.capture
 meta=json.loads((d/'result.json').read_text());fs=meta['sample_rate'];target=meta['target_hz']-meta['center_hz'];n=32768
 raw=np.memmap(d/'rx.cs8',dtype=np.int8,mode='r');frames=len(raw)//(2*n);w=np.hanning(n).astype(np.float32);norm=n*float(np.sum(w*w));freq=fft.fftfreq(n,1/fs);band=abs(freq-target)<=7500;water=abs(freq-target)<=35000;f=(freq[water]-target)/1000
 power=[];spect=[];clipped=0
 for start in range(0,frames,32):
  count=min(32,frames-start);v=np.asarray(raw[start*2*n:(start+count)*2*n],dtype=np.float32).reshape(count,n,2)
  clipped+=int(np.count_nonzero(abs(v)>=127));x=(v[:,:,0]+1j*v[:,:,1])/128
  z=fft.fft(x*w,axis=1,workers=2);p=(z.real*z.real+z.imag*z.imag)/norm
  power.extend(np.sum(p[:,band],axis=1).tolist());spect.append(10*np.log10(np.maximum(p[:,water],1e-18)))
 t=(np.arange(frames)+.5)*n/fs;db=10*np.log10(np.maximum(power,1e-18));spec=np.concatenate(spect)
 ev={x['name']:x['capture_bytes']/(2*fs) for x in meta['events']};kind='bladeRF_command' if 'bladeRF_command_start' in ev else ('cps_reset' if 'cps_reset_start' in ev else 'observation');tx0=ev[kind+'_start'];tx1=ev[kind+'_end'];label={'bladeRF_command':'bladeRF replay command','cps_reset':'normal CPS reset','observation':'passive observation begins'}[kind];mhz=f"{meta['target_hz']/1e6:.3f} MHz"
 baseline=db[t<max(.5,tx0-.2)];floor=float(np.median(baseline));threshold=max(floor+12,float(np.percentile(baseline,99))+6)
 post=(t>tx1+.10)&(db>threshold);segments=[(x,y) for x,y in runs(post,t) if y-x>=.04]
 report={'sample_rate':fs,'center_hz':meta['center_hz'],'target_hz':meta['target_hz'],'fft_length':n,'time_resolution_seconds':n/fs,'channel_bandwidth_hz':15000,'noise_floor_dbfs':floor,'detection_threshold_dbfs':threshold,'bladeRF_command_start_sample_seconds':tx0,'bladeRF_command_end_sample_seconds':tx1,'clipped_fraction':clipped/(frames*n*2),'post_replay_segments_seconds':segments,'post_replay_peak_dbfs':float(np.max(db[t>tx1+.10])),'capture_sha256':meta['capture_sha256'],'note':'RF levels are relative dBFS, not calibrated dBm. Command markers use contemporaneous capture-file byte counts; USB/file buffering limits timing precision.'}
 (d/'analysis.json').write_text(json.dumps(report,indent=2)+'\n')
 with (d/'channel-power.csv').open('w',newline='') as out:
  c=csv.writer(out);c.writerow(['capture_seconds','channel_power_dbfs']);c.writerows(zip(t,db))
 fig,ax=plt.subplots(3,1,figsize=(12,9),gridspec_kw={'height_ratios':[1,1.25,1]},layout='constrained')
 ax[0].plot(t,db,lw=.7,color='#176b9b');ax[0].axhline(floor,color='gray',ls=':',lw=.8,label='Quiet median');ax[0].axvspan(tx0,tx1,color='#5599cc',alpha=.15,label=label);ax[0].set(ylabel='15 kHz power (dBFS)',title='Independent HackRF capture — '+mhz);ax[0].legend(loc='lower left',fontsize=8)
 im=ax[1].pcolormesh(t,f,spec.T,shading='auto',cmap='magma',rasterized=True,vmin=float(np.percentile(spec,10)),vmax=float(np.percentile(spec,99.8)));ax[1].set(ylabel='Offset from '+mhz+' (kHz)');fig.colorbar(im,ax=ax[1],label='Bin power (dBFS)')
 post_end=max(tx1+5,max((y+.5 for x,y in segments),default=tx1+5))
 ax[2].plot(t,db,lw=.75,color='#176b9b');ax[2].axhline(threshold,color='gray',ls='--',lw=.8,label='Detection threshold');ax[2].set(xlim=(max(0,tx1-.5),min(t[-1],post_end)),xlabel='Seconds from first captured sample',ylabel='15 kHz power (dBFS)',title='After the '+('bladeRF replay finished' if kind=='bladeRF_command' else 'normal CPS reset'));ax[2].legend(loc='lower left',fontsize=8)
 for x,y in segments:
  for z in (ax[0],ax[2]):z.axvspan(x,y,color='#e6a23c',alpha=.18)
 for z in (ax[0],ax[1]):z.set_xlim(0,t[-1]);z.axvline(tx1,color='#334455',ls='--',lw=.8)
 for z in (ax[0],ax[2]):z.grid(alpha=.18)
 fig.savefig(d/'capture.png',dpi=170);fig.savefig(d/'capture.pdf');plt.close(fig)
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
