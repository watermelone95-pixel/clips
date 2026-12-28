# v3 sound kit: every sound is made here from maths (48 kHz numpy). A film's sound file does: from snd import *; put(...); finish(NAME)
import sys,os,json,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000; rng=np.random.default_rng(7); TAU=2*np.pi
def tt(d): return np.arange(round(d*SR))/SR
def noise(d): return rng.standard_normal(round(d*SR))
def lp(a,f,o=2): return sosfilt(butter(o,min(f,SR*.45),'lp',fs=SR,output='sos'),a)
def hp(a,f,o=2): return sosfilt(butter(o,f,'hp',fs=SR,output='sos'),a)
def bp(a,f,g,o=2): return sosfilt(butter(o,[f,min(g,SR*.45)],'bp',fs=SR,output='sos'),a)
def norm(a,p=1.): return a*(p/(np.abs(a).max()+1e-9))
def env(n,a,r,c=1.):  # attack and release in seconds
    e=np.ones(n); A=min(n,int(a*SR)); e[:A]*=np.linspace(0,1,A)**c; Q=min(n,int(r*SR)); e[n-Q:]*=np.linspace(1,0,Q)**c; return e
def curve(n,pts):  # [(0..1, value), ...]
    return np.interp(np.linspace(0,1,n),[p[0] for p in pts],[p[1] for p in pts])
def sweep(d,pts,q=.35):  # noise whose colour moves: pts = [(place 0..1, Hz)]
    x=noise(d+.1); n=round(d*SR); bands=np.geomspace(90,14000,16); f=curve(n,pts); out=np.zeros(n)
    for b in bands: out+=bp(x,b*.84,b*1.19,1)[:n]*np.exp(-(np.log(f/b)/q)**2/2)
    return norm(out)
def tone(f,d,h=(1,),det=0):  # f = Hz or an array of Hz
    n=len(f) if np.ndim(f) else round(d*SR); f=np.broadcast_to(f,(n,)) if np.ndim(f)==0 else f[:n]; p=np.cumsum(f)/SR*TAU
    return sum(w*np.sin(p*(k+1)*(1+det*k)+k) for k,w in enumerate(h))
def saw(f,d,det=.006,v=5,cut=2400):
    n=round(d*SR); o=np.zeros((2,n))
    for k in range(v):
        ph=(np.arange(n)*f*(1+det*(k-(v-1)/2)/v*2)/SR+rng.random())%1; s=2*ph-1; pan=k/(v-1) if v>1 else .5; o[0]+=s*np.cos(pan*np.pi/2); o[1]+=s*np.sin(pan*np.pi/2)
    return np.stack([lp(c,cut) for c in o])/v
hz=lambda m:440*2**((m-69)/12)
# ---- effects
def boom(d=2.6,f=46,crack=.6): t=tt(d); a=np.sin(TAU*(f*t+55*(1-np.exp(-t*9))/9))*np.exp(-t*1.9); c=lp(noise(d),1500)*np.exp(-t*7)*crack; r=lp(noise(d),210)*np.exp(-t*1.6)*3; return np.tanh(norm(a+c+r*.55)*2.2)*.9
def hit(f=70,d=.35,n=.4,bright=2500): t=tt(d); return norm(np.sin(TAU*(f*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*11)+lp(noise(d),bright)*np.exp(-t*38)*n)
def whoosh(d=.5,lo=300,hi=3800,peak=.55): n=round(d*SR); return sweep(d,[(0,lo),(peak,hi),(1,lo*1.3)])*curve(n,[(0,0),(peak*.8,.6),(peak,1),(1,0)])**1.6
def riser(d,lo=200,hi=7000): n=round(d*SR); return (sweep(d,[(0,lo),(1,hi)])*.7+tone(np.geomspace(110,520,n),d,(1,.5,.3))*.16)*np.linspace(0,1,n)**2.2
def glass(d=1.4,m=26):
    n=round(d*SR); o=np.zeros(n)
    for _ in range(m): a=int(rng.random()**1.7*n*.7); q=n-a; t=np.arange(q)/SR; o[a:]+=np.sin(TAU*rng.uniform(2400,9500)*t)*np.exp(-t*rng.uniform(16,60))*rng.uniform(.15,1)
    return norm(o+hp(noise(d),4500)*np.exp(-tt(d)*14)*1.2)
def crash(d=1.1): t=tt(d); m=sum(np.sin(TAU*f*t+k)*np.exp(-t*(5+k)) for k,f in enumerate([183,311,467,702,1130,1690])); return norm(m*.4+bp(noise(d),200,5200)*np.exp(-t*8)*1.2+hit(58,d,.2)*1.3)
def screech(d=1.2):
    n=round(d*SR); w=np.interp(np.arange(n),np.arange(0,n,900),rng.uniform(-1,1,len(np.arange(0,n,900)))); f=curve(n,[(0,1500),(.15,1950),(1,640)])*(1+.018*w); return norm((tone(f,d,(1,.6,.5,.35,.2),.004)+tone(f*1.49,d,(.5,.3)))*(.55+.45*np.abs(w))+bp(noise(d),900,4200)*.9)*env(n,.02,.3)
def wind(d,lo=250,hi=1400,gust=.7,rate=.9):
    n=round(d*SR); k=max(3,int(d*rate)+2); g=np.interp(np.linspace(0,k-1,n),np.arange(k),rng.uniform(1-gust,1,k)); return norm(bp(noise(d),lo,hi,1)*g+tone(420+260*g,d)*.05*g**3)
def roar(d): n=round(d*SR); w=lp(noise(d),240)*2.2+bp(noise(d),240,1200)*.8+hp(noise(d),2500)*.25; return norm(w)
def rubber(f=300,d=.16): n=round(d*SR); t=tt(d); return norm(tone(f*(1+1.5*np.exp(-t*24)),d,(1,.5,.4,.3))*np.exp(-t*20)+bp(noise(d),700,2600)*np.exp(-t*30)*.35)
def boing(d=.5,f=130): t=tt(d); return norm(tone(f*(1+.7*np.exp(-t*7))*(1+.16*np.sin(TAU*15*t)*np.exp(-t*5)),d,(1,.4,.2))*np.exp(-t*6))
def tick(f=2100): t=tt(.06); return norm(np.sin(TAU*f*t)*np.exp(-t*130)+hp(noise(.06),3000)*np.exp(-t*250))
def step(): t=tt(.13); return norm(lp(noise(.13),900)*np.exp(-t*45)+np.sin(TAU*88*t)*np.exp(-t*40))
def flap(d,r=17): n=round(d*SR); t=tt(d); return norm(bp(noise(d),350,3600)*(np.clip(np.sin(TAU*r*t+2*np.sin(t*5)),0,1)**3))
def fizz(d=1.6): t=tt(d); o=np.zeros(len(t)); idx=rng.integers(0,len(t),240); o[idx]=rng.uniform(-1,1,240); return norm(hp(fftconvolve(o,np.exp(-tt(.012)*500))[:len(t)],2500))*np.exp(-t*2)
def firework(): d=2.2; t=tt(d); return norm(hit(62,d,.8,900)+np.pad(fizz(1.95),(int(.25*SR),0))[:len(t)]*.35)
def coo(d=.5): t=tt(d); return norm(tone(430+40*np.sin(TAU*22*t)-60*t,d,(1,.25,.1))*env(len(t),.05,.15)*(.6+.4*np.sin(TAU*22*t)))
def splash(d=1.3): t=tt(d); return norm(bp(noise(d),350,6500)*np.exp(-t*3.6)+lp(noise(d),260)*np.exp(-t*5)*2)
def sip(d=.6): n=round(d*SR); return sweep(d,[(0,1700),(.5,2600),(1,3600)],.2)*(.5+.5*np.sign(np.sin(TAU*31*tt(d))))*env(n,.06,.05)
def rewind(d): n=round(d*SR); t=tt(d); return norm(tone(900+700*np.sin(TAU*7*t)+900*t,d,(1,.5,.4))*.4+bp(noise(d),900,5000)*(.5+.5*np.sin(TAU*19*t)))*env(n,.02,.05)
def bell(m,d=2.5): f=hz(m); t=tt(d); return norm(sum(w*np.sin(TAU*f*h*t)*np.exp(-t*r) for h,w,r in[(1,1,1.6),(2.76,.45,3.2),(5.4,.25,6),(2,.3,2.2)]))
def crowdcheer(d):
    n=round(d*SR); o=np.zeros(n)
    for f0 in (520,760,1080,1650,2500): k=int(d*9)+3; g=np.interp(np.linspace(0,k-1,n),np.arange(k),rng.uniform(.35,1,k)); o+=bp(noise(d),f0*.8,f0*1.25)*g*(1000/f0)**.6
    for _ in range(int(16*d)): a=int(rng.random()*n); q=int(rng.uniform(.25,.7)*SR); f=rng.uniform(330,900); t=np.arange(q)/SR; v=tone(f*(1+.25*np.sin(np.pi*t/(q/SR)))*(1+.012*np.sin(TAU*6*t)),q/SR,(1,.6,.5,.3,.2))[:q]*np.sin(np.pi*np.linspace(0,1,q)); e=min(n,a+q); o[a:e]+=v[:e-a]*.05*np.std(o)*6
    return norm(o)
# ---- the mix: put(sound, time, dB, pan -1..1, far 0..1, to='fx'|'mus'|'vox'|'amb')
B={}
def setup(D): 
    global NN; NN=int(D*SR)
    for k in('fx','mus','vox','amb','rev'): B[k]=np.zeros((2,NN+SR*4))
def put(x,t,db=0,pan=0,far=0,to='fx',send=None):
    x=np.asarray(x,float); g=10**(db/20)
    if x.ndim==1:
        if far: x=lp(x,9000*(1-far)**2+700,1)
        pn=np.broadcast_to(pan,x.shape) if np.ndim(pan)==0 else np.interp(np.linspace(0,1,len(x)),np.linspace(0,1,len(pan)),pan)
        x=np.stack([x*np.cos((pn+1)*np.pi/4),x*np.sin((pn+1)*np.pi/4)])*1.2
    a=int(round(t*SR)); 
    if a<0: x=x[:,-a:]; a=0
    e=min(B[to].shape[1],a+x.shape[1]); 
    if e<=a: return
    B[to][:,a:e]+=x[:,:e-a]*g; s=(.12+far*.6) if send is None else send
    if to!='vox': B['rev'][:,a:e]+=x[:,:e-a]*g*s
def voices(d,at,cut=None):
    L=json.load(open(d+'/lines.json'))
    for i,q in enumerate(L):
        a,r=sf.read(f'{d}/n{i}.wav'); a=resample_poly(a,SR//r,1); put(a,at[i],0,{'you':-.12,'pal':.16}.get(q[2],0),0,'vox')
        if q[2]!='narr': B['rev'][:,int(at[i]*SR):int(at[i]*SR)+len(a)]+=a*.12
def finish(name,holes=()):  # holes = [(from, to, dB)]: moments of near silence for music, effects and ambience
    n=NN; ir=np.stack([lp(noise(2.0),5200)*np.exp(-tt(2.0)*3.6) for _ in(0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); rev=np.stack([fftconvolve(hp(B['rev'][c],180),ir[c])[:n] for c in(0,1)])
    vox=B['vox'][:,:n]; v=np.abs(vox).max(0); e=lp(np.maximum(v,0),6,1); k=np.clip(e/.05,0,1); w=np.convolve(k,np.ones(int(.16*SR))/int(.16*SR),'same')
    h=np.ones(n)
    for a,b,db in holes: i,j=int(a*SR),int(b*SR); f=int(.03*SR); m=np.ones(n); m[i:j]=10**(db/20); m=np.convolve(m,np.ones(f)/f,'same'); h=np.minimum(h,m)
    B['mus']*=1.4; B['fx']*=1.75; B['amb']*=1.6; rev*=1.5; bed=B['mus'][:,:n]*(1-.62*w)+(B['fx'][:,:n]+rev*.5)*(1-.45*w)+B['amb'][:,:n]*(1-.4*w); x=bed*h+vox*1.0
    x=np.stack([hp(c,28) for c in x]); x=np.tanh(x*.95)/np.tanh(1.4)*.9; os.makedirs(f'f_{name}/out',exist_ok=True); sf.write(f'f_{name}/out/raw.wav',x.T.astype(np.float32),SR)
    p=subprocess.run(['ffmpeg','-hide_banner','-i',f'f_{name}/out/raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(p[p.rindex('{'):p.rindex('}')+1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'f_{name}/out/raw.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',f'f_{name}/out/mix.wav'],check=True)
    db=lambda s:20*np.log10(np.sqrt((s**2).mean())+1e-9); print('sec  voice  music  fx+amb')
    for s in range(0,n//SR,2): q=slice(s*SR,(s+2)*SR); print(f"{s:3d} {db(vox[:,q]):6.1f} {db((B['mus'][:,:n]*(1-.62*w)*h)[:,q]):6.1f} {db(((B['fx'][:,:n]+B['amb'][:,:n]+rev*.5)*(1-.45*w)*h)[:,q]):6.1f}")
