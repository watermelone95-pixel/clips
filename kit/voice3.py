# v3 voices: python3 voice3.py NAME. parts/NAME.lines.json = [{"cap": text on screen, "say": spoken text or null, "v": voice, "sp": speed, "gain": dB, "crowd": n}]
# voices: narr (narrator), you (the hero), pal (the friend), crowd (many people). Kokoro v1.0, Apache 2.0
import sys,os,json,re,shutil,numpy as np,onnxruntime as ort,soundfile as sf
from piper.phonemize_espeak import EspeakPhonemizer
from scipy.signal import butter,sosfilt,resample_poly
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=sys.argv[1]; d=f'f_{n}'
os.makedirs(d+'/out',exist_ok=True); shutil.copytree('engine',d+'/engine',dirs_exist_ok=True)
for f in ('index.html','package.json'): shutil.copy('base/'+f,d)
tok={}
for l in open('voice/kokoro-en-v0_19/tokens.txt',encoding='utf-8'): c,i=l.rstrip('\n').rsplit(' ',1); tok[c or ' ']=int(i)
Z=np.load('voice/k1/voices-v1.0.bin'); S=ort.InferenceSession('voice/k1/kokoro-v1.0.onnx'); ph=EspeakPhonemizer()
mix=lambda **k:sum(Z[a]*w for a,w in k.items())
V={'narr':mix(am_fenrir=.55,am_michael=.45),'you':mix(am_puck=.8,am_liam=.2),'pal':mix(af_heart=.7,af_bella=.3),'man':mix(am_onyx=1.),'gran':mix(bf_emma=1.)}
def say(text,v,sp):
    lang='en-us'; ids=[tok[c] for p in ph.phonemize(lang,text) for c in p+[' '] if c in tok]
    a=S.run(None,{'tokens':np.array([[0,*ids,0]],np.int64),'style':V[v][min(len(ids),509)].astype(np.float32),'speed':np.array([sp],np.float32)})[0].squeeze()
    k=np.flatnonzero(np.abs(a)>.01); return a[max(0,k[0]-700):k[-1]+1700]
def polish(a,voice):
    hp=butter(2,85,'hp',fs=24000,output='sos'); a=sosfilt(hp,a); low=sosfilt(butter(1,180,'lp',fs=24000,output='sos'),a); air=sosfilt(butter(1,5200,'hp',fs=24000,output='sos'),a); a=a+low*(.25 if voice=='narr' else 0)+air*.35
    e=np.sqrt(np.convolve(a*a,np.ones(480)/480,'same'))+1e-4; g=np.minimum(1.9,(0.11/e)**.38); g=np.convolve(g,np.ones(360)/360,'same'); a=a*g; a=np.tanh(a/np.abs(a).max()*1.5)/np.tanh(1.5); return a*.86
L=json.load(open(f'parts/{n}.lines.json')); out=[]
for i,x in enumerate(L):
    t=x.get('say') or x['cap']; v=x.get('v','narr'); sp=x.get('sp',1.05)
    if v=='crowd':
        rng=np.random.default_rng(i); parts=[]
        for j,(vv) in enumerate(['you','pal','man','gran','narr','pal','you','man','gran','pal']): b=polish(say(t,vv,sp*(.94+.012*j)),vv); r=1+rng.uniform(-.09,.09); q=np.interp(np.arange(0,len(b),r),np.arange(len(b)),b); parts.append((int(rng.uniform(0,1500)),q*rng.uniform(.5,1)))
        a=np.zeros(max(o+len(q) for o,q in parts)); 
        for o,q in parts: a[o:o+len(q)]+=q
        a=np.tanh(a/np.abs(a).max()*1.3)*.8
    else: a=polish(say(t,v,sp),v)
    a=a*10**(x.get('gain',0)/20); sf.write(f'{d}/n{i}.wav',a.astype(np.float32),24000,subtype='PCM_16'); out.append([x['cap'],round(len(a)/24000,2),v])
json.dump(out,open(d+'/lines.json','w')); print(n,'speech',round(sum(q[1] for q in out),1),[q[1] for q in out],'words',sum(len((x.get('say') or x['cap']).split()) for x in L))
