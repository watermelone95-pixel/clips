import numpy as np,scipy.io.wavfile as w,scipy.signal as S
SR,x=w.read('song.wav'); x=x/32768; P=1.0; L=90*SR; o=np.zeros((L,2)); R=np.random.default_rng(7); i=int(P*SR); o[i:i+len(x)]+=x*1.0
# room tail from the song's own last chord, plus soft rain and a little vinyl crackle under the hook and the ending
n=6*SR; ir=S.sosfilt(S.butter(2,[160,3000],'band',fs=SR,output='sos'),R.normal(size=(n,2))*np.exp(-np.arange(n)/SR/1.7)[:,None],axis=0)
seg=x[int(78*SR):].copy(); seg*=np.linspace(0,1,len(seg))[:,None]**2; T=np.stack([S.fftconvolve(seg[:,c],ir[:,c]) for c in(0,1)],1); T*=.2/np.abs(T).max(); j=i+int(78*SR); m=min(len(T),L-j); o[j:j+m]+=T[:m]
t=np.arange(L)/SR; rain=S.sosfilt(S.butter(2,[700,6500],'band',fs=SR,output='sos'),R.normal(size=(L,2)),axis=0)*.012; c=(R.random((L,1))<14/SR)*R.normal(size=(L,1))*.35; cr=S.lfilter([1],[1,-.75],c,axis=0)
g=np.interp(t,[0,.4,8.4,10,82,85,88.9,90],[0,1,1,.0,.0,1.3,1.3,0])[:,None]; o+=(rain+cr*.35)*g; f=int(1.1*SR); o[-f:]*=np.linspace(1,0,f)[:,None]
print('peak',np.abs(o).max()); w.write('mix.wav',SR,(np.clip(o,-.98,.98)*32767).astype('int16'))
