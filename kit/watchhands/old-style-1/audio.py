import os,numpy as np,scipy.io.wavfile as w,scipy.signal as S,warnings; warnings.simplefilter('ignore')
SR,x=w.read(os.environ['SONG']+'/Song.wav'); x=x/32768*1.25; P=2.7; L=int(65*SR); o=np.zeros((L,2)); R=np.random.default_rng(4)
i=int(P*SR); o[i:i+len(x)]+=x
# room tail made from the song's own last seconds, so the ending is not dead silent
n=int(6*SR); ir=R.normal(size=(n,2))*np.exp(-np.arange(n)/SR/1.6)[:,None]; ir=S.sosfilt(S.butter(2,[180,3200],'band',fs=SR,output='sos'),ir,axis=0)
seg=x[int(52*SR):int(56.3*SR)].copy(); seg*=np.linspace(0,1,len(seg))[:,None]**2; T=np.stack([S.fftconvolve(seg[:,c],ir[:,c]) for c in(0,1)],1); T*=.22/np.abs(T).max()
j=int((P+52)*SR); m=min(len(T),L-j); o[j:j+m]+=T[:m]
# chainsaw revs in the 2.7 s hook only (synthesised)
t=np.arange(int(2.95*SR))/SR; f=55+0*t
for a,b,p in((0.1,.85,150),(2.0,2.18,120),(2.8,2.98,175)): f+=(p-55)*np.clip((t-a)/.12,0,1)*np.exp(-np.maximum(t-b,0)/.28)*(t>a)
ph=np.cumsum(f)/SR; e=S.sawtooth(2*np.pi*ph)*.6+S.square(2*np.pi*ph*.5,.3)*.4+R.normal(size=len(t))*.35*(.5+.5*S.sawtooth(2*np.pi*ph))
e=S.sosfilt(S.butter(2,[90,2600],'band',fs=SR,output='sos'),np.tanh(e*1.8)); e*=np.clip(t/.08,0,1)*np.clip((2.95-t)/.3,0,1)*(f/150)**.6*.17; o[:len(e)]+=e[:,None]
for b in(2.0,2.8,3.6): k=int(b*SR); q=np.arange(int(.35*SR))/SR; h=np.sin(2*np.pi*(48*q+9*(1-np.exp(-q*30))))*np.exp(-q*11)*.3; o[k:k+len(q)]+=h[:,None]
fo=int(.9*SR); o[-fo:]*=np.linspace(1,0,fo)[:,None]
print('peak',np.abs(o).max()); w.write('mix.wav',SR,(np.clip(o,-.98,.98)*32767).astype('int16'))
