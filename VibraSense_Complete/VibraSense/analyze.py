from pathlib import Path
import numpy as np
import pandas as pd
from scipy.signal import welch
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
(P/'results').mkdir(exist_ok=True); (P/'figures').mkdir(exist_ok=True)
m=pd.read_csv(P/'data/manifest.csv'); rows=[]; spectra=[]; combined=[]
for r in m.itertuples():
 d=pd.read_csv(P/'data/raw'/f'{r.trial}.csv'); a=d.iloc[:,1:4].to_numpy(); t=d.iloc[:,0].to_numpy(); dt=np.diff(t)
 assert np.isfinite(d.to_numpy()).all() and (dt>0).all()
 fs=1/np.median(dt); u=np.arange(t[0],t[-1],1/fs); x=np.column_stack([np.interp(u,t,v) for v in a.T]); x-=x.mean(axis=0)
 rms=np.sqrt(np.mean(x*x,axis=0)); f,s=welch(x,fs=fs,nperseg=1024,axis=0); s=s.sum(axis=1); mask=(f>=1)&(f<=40); peak=f[mask][np.argmax(s[mask])]
 rows.append(dict(trial=r.trial,pads=r.pads,fan=r.fan,samples=len(t),duration_s=t[-1]-t[0],sampling_hz=fs,max_gap_s=dt.max(),rms_x=rms[0],rms_y=rms[1],rms_z=rms[2],vector_rms=np.linalg.norm(rms),dominant_hz=peak))
 spectra.append((r,f,s)); combined.append(d.assign(trial=r.trial,pads=r.pads,fan=r.fan))
q=pd.DataFrame(rows); q.to_csv(P/'results/trial_metrics.csv',index=False); pd.concat(combined).to_csv(P/'data/combined.csv',index=False)
g=q.groupby(['fan','pads']).vector_rms.agg(['mean','std','count']); g.to_csv(P/'results/group_summary.csv'); print(q.to_string(index=False)); print(g)
for fan in ['OFF','ON']:
 a=g.loc[(fan,'absent'),'mean']; b=g.loc[(fan,'present'),'mean']; print(fan, 'relative reduction %',100*(1-b/a),'response ratio dB',20*np.log10(b/a))
fig,ax=plt.subplots(figsize=(8,5)); labels=[]
for i,((fan,pads),v) in enumerate(g.iterrows()):
 ax.bar(i,v['mean'],yerr=v['std'],capsize=5,alpha=.65); z=q[(q.fan==fan)&(q.pads==pads)].vector_rms; ax.scatter(np.full(len(z),i),z,color='black',s=18); labels.append(f'{fan}\n{pads}')
ax.set_xticks(range(len(labels)),labels); ax.set_ylabel('Vector RMS acceleration (m/s²)'); ax.set_xlabel('Fan / rubber pads'); ax.set_title('Vibration response (mean ± sample SD, n=3)'); fig.tight_layout(); fig.savefig(P/'figures/rms.png',dpi=200); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5)); out=[]
for fan in ['OFF','ON']:
 for pads in ['absent','present']:
  grid=np.arange(1,40,.1); vals=[np.interp(grid,f,s) for r,f,s in spectra if r.fan==fan and r.pads==pads]; avg=np.mean(vals,axis=0); ax.semilogy(grid,avg,label=f'{fan}, {pads}'); out.append(pd.DataFrame({'frequency_hz':grid,'psd':avg,'fan':fan,'pads':pads}))
ax.set(xlabel='Frequency (Hz)',ylabel='Summed PSD ((m/s²)²/Hz)',title='Mean Welch power spectral density'); ax.legend(); fig.tight_layout(); fig.savefig(P/'figures/psd.png',dpi=200); pd.concat(out).to_csv(P/'results/mean_psd.csv',index=False); plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5)); fftrows=[]
for trial in ['E007','E008']:
 d=pd.read_csv(P/'data/raw'/f'{trial}.csv'); t=d.iloc[:,0].to_numpy(); a=d.iloc[:,1:4].to_numpy(); fs=1/np.median(np.diff(t)); u=np.arange(t[0],t[-1],1/fs); x=np.column_stack([np.interp(u,t,v) for v in a.T]); x-=x.mean(axis=0); w=np.hanning(len(x)); f=np.fft.rfftfreq(len(x),1/fs); amp=np.linalg.norm(2*np.abs(np.fft.rfft(x*w[:,None],axis=0))/w.sum(),axis=1); ax.plot(f,amp,label=trial); fftrows.append(pd.DataFrame({'trial':trial,'frequency_hz':f,'vector_amplitude':amp}));
ax.set(xlim=(1,40),xlabel='Frequency (Hz)',ylabel='Vector spectral amplitude (m/s²)',title='FFT comparison: E007 absent vs E008 present'); ax.legend(); fig.tight_layout(); fig.savefig(P/'figures/fft.png',dpi=200); plt.close(fig); pd.concat(fftrows).to_csv(P/'results/example_fft.csv',index=False)
fig,ax=plt.subplots(figsize=(9,4));
for trial in ['E007','E008']:
 d=pd.read_csv(P/'data/raw'/f'{trial}.csv'); t=d.iloc[:,0].to_numpy(); x=d.iloc[:,1].to_numpy(); ax.plot(t-t[0],x-x.mean(),label=trial,alpha=.75)
ax.set(xlim=(0,5),xlabel='Elapsed time (s)',ylabel='Mean-removed x acceleration (m/s²)',title='Example time-domain response'); ax.legend(); fig.tight_layout(); fig.savefig(P/'figures/time_series.png',dpi=200); plt.close(fig)
