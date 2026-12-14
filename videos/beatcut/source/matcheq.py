import numpy as np,soundfile as sf,librosa,sys
from scipy.signal import welch,firwin2,fftconvolve
SR=48000
r,_=librosa.load(sys.argv[1],sr=SR,mono=True); g,_=sf.read(sys.argv[2]); gm=g.mean(1)
f,Pr=welch(r,SR,nperseg=8192); _,Pg=welch(gm[int(5*SR):],SR,nperseg=8192)
cents=1000*2**(np.arange(-17,14)/3)
def band(P): return np.array([P[(f>=c/2**(1/6))&(f<c*2**(1/6))].mean() for c in cents])
dr=10*np.log10(band(Pr)); dg=10*np.log10(band(Pg)); diff=(dr-dr.mean())-(dg-dg.mean())
corr=np.clip(diff,-6,6); corr[cents<30]=np.minimum(corr[cents<30],0); corr[cents>17000]=np.minimum(corr[cents>17000],0)
freqs=np.concatenate([[0],cents,[SR/2]]); gains=10**(np.concatenate([[corr[0]],corr,[corr[-1]]])/20)
fir=firwin2(8191,freqs/(SR/2),gains)
y=np.stack([fftconvolve(g[:,c],fir,'same') for c in range(2)],1); y=y/np.abs(y).max()*0.89
sf.write(sys.argv[3],y.astype(np.float32),SR,subtype='PCM_24')
