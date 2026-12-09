#!/usr/bin/env python3
"""Plot the actual DSD-FME speech output, with its decoded-audio timeline."""
import argparse,json
from pathlib import Path
import os
_CACHE=Path(__file__).resolve().parents[1]/'runs/.cache'
os.environ.setdefault('MPLCONFIGDIR',str(_CACHE/'matplotlib'))
os.environ.setdefault('XDG_CACHE_HOME',str(_CACHE))
Path(os.environ['MPLCONFIGDIR']).mkdir(parents=True,exist_ok=True)
(Path(os.environ['XDG_CACHE_HOME'])/'fontconfig').mkdir(parents=True,exist_ok=True)
import numpy as np
from scipy.io import wavfile
from scipy import signal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('decode',type=Path);a=p.parse_args()
 fs,x=wavfile.read(a.decode/'decoded.wav');x=x.astype(float)/32768
 if x.ndim==2:x=x.mean(axis=1)
 if not len(x):raise SystemExit('No decoded audio')
 f,t,s=signal.spectrogram(x,fs,nperseg=256,noverlap=192,scaling='density')
 fig,ax=plt.subplots(2,1,figsize=(12,6),layout='constrained')
 ax[0].plot(np.arange(len(x))/fs,x,lw=.6);ax[0].set(title='DMR/AMBE voice decoded from the HackRF capture',ylabel='PCM / full scale')
 im=ax[1].pcolormesh(t,f/1000,10*np.log10(np.maximum(s,1e-16)),shading='auto',cmap='magma',rasterized=True);ax[1].set(xlabel='Decoded-audio seconds',ylabel='Audio frequency (kHz)',ylim=(0,min(4,fs/2000)));fig.colorbar(im,ax=ax[1],label='PSD (dBFS/Hz)')
 fig.savefig(a.decode/'audio.png',dpi=170);fig.savefig(a.decode/'audio.pdf');plt.close(fig)
 print(json.dumps({'seconds':len(x)/fs,'output':str(a.decode/'audio.png')}))
if __name__=='__main__':main()
