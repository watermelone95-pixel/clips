"""Song notes -> fingering, hand paths, camera. Everything in seconds of the final video; x in white-key units."""
import os,itertools,math,numpy as np,mido
SONG=os.environ['SONG']   # folder with Song.wav, Beats.txt, MIDI/Song.mid
P=2.7; DUR=65.0; SR=240
def midi():
    t=0;out=[];on={}
    for m in mido.MidiFile(SONG+'/MIDI/Song.mid'):
        t+=m.time
        if m.type=='note_on' and m.velocity: on[m.note,m.channel]=(t,m.velocity)
        elif m.type in('note_off','note_on') and (m.note,m.channel) in on: a,v=on.pop((m.note,m.channel)); out.append((round(a,3),round(t-a,3),m.note,v,m.channel))
    return sorted(out)
raw=midi()
N=[dict(t=a+P,d=max(d,.06),p=p,h=c) for a,d,p,v,c in raw]      # h 0=right 1=left
BEATS=[float(l.split()[1])+P for l in open(SONG+'/Beats.txt') if l.split() and l.split()[0].isdigit() and len(l.split())>1 and l.split()[1].replace('.','').isdigit()]
BARS=[float(l.split()[1])+P for l in open(SONG+'/Beats.txt') if '● bar' in l]
WI=[0,0,1,1,2,3,3,4,4,5,5,6]; BLK={1,3,6,8,10}
def kx(p):                       # centre of key, white-key units, A0(21)=0.5
    o=(p//12)*7+WI[p%12]-12; return o+.5+(.5 if p%12 in BLK else 0)
black=lambda p:p%12 in BLK
OFF=np.array([-3.5,-1.75,-.05,1.55,3.2])   # right hand, thumb..pinky
def finger(h):
    off=OFF if h==0 else -OFF
    ns=sorted((n for n in N if n['h']==h),key=lambda n:(n['t'],n['p'])); G=[]
    for n in ns:
        if G and n['t']-G[-1][0]['t']<.013: G[-1].append(n)
        else: G.append([n])
    back=[];prev=None
    for g in G:
        g.sort(key=lambda n:n['p'] if h==0 else -n['p']); k=min(len(g),5); X=[kx(n['p']) for n in g[:k]]; cur=[]
        for f in itertools.combinations(range(5),k):
            c=np.mean([x-off[i] for x,i in zip(X,f)]); st=sum(abs(x-off[i]-c)**1.5 for x,i in zip(X,f))*.9
            st+=sum(1.3 for n,i in zip(g,f) if i==0 and black(n['p']))+(.4 if 4 in f and k==1 else 0)
            best=(st,None)
            if prev:
                dt=max(.03,g[0]['t']-pt); best=min(((pc+st+abs(c-pcen)*(.35+.09/dt)+sum(3*min(1,.2/dt) for x,i in zip(X,f) for y,j in zip(pX,pf) if i==j and abs(x-y)>.3),q) for q,(pc,pcen,pf) in enumerate(prev)),key=lambda a:a[0])
            cur.append((best[0],c,f,best[1]))
        back.append(cur); prev=[(a,b,f) for a,b,f,_ in cur]; pt=g[0]['t']; pX=X
    i=min(range(len(back[-1])),key=lambda i:back[-1][i][0]); ev=[]
    for g,cur in zip(G[::-1],back[::-1]):
        _,c,f,q=cur[i]
        for n,k in zip(g,f): n['f']=k
        ev.append((g[0]['t'],c)); i=q
    return ev[::-1]
T=np.arange(int(DUR*SR)+2)/SR
def gs(a,s):
    r=int(s*SR*3); k=np.exp(-.5*(np.arange(-r,r+1)/(s*SR))**2); return np.convolve(np.pad(a,r,'edge'),k/k.sum(),'valid')
mj=lambda u:u*u*u*(10-15*u+6*u*u)
def path(keys,mt=.16):            # hold, then min-jerk to arrive on time
    y=np.zeros(len(T)); y[:]=keys[0][1]
    for (a,va),(b,vb) in zip(keys,keys[1:]):
        s=max(a,b-max(mt,min(.5,abs(vb-va)*.045))); i,j=int(s*SR),int(b*SR)
        if j>i: y[i:j]=va+(vb-va)*mj(np.arange(j-i)/(j-i))
        y[j:]=vb
    return y
H=[]
for h in(0,1):
    ev=finger(h); off=OFF if h==0 else -OFF; c0=ev[0][1]
    rest=(34 if h==0 else 18)
    keys=[(0,rest if h==0 else 27),(P-.1,c0 if h==0 else 27)]+ev+[(ev[-1][0]+.9,ev[-1][1]),(ev[-1][0]+2.0,42.5 if h==0 else 29.5)]
    c=gs(path(keys),.045); F=[]
    for f in range(5):
        ns=sorted((n for n in N if n['h']==h and n.get('f')==f),key=lambda n:n['t'])
        x=c+off[f]; press=np.zeros(len(T)); bl=np.zeros(len(T)); w=np.zeros(len(T)); tx=x.copy(); lift=np.zeros(len(T))
        for q,n in enumerate(ns):
            a=n['t']; b=a+max(.07,n['d']*.9)
            if q+1<len(ns): b=min(b,ns[q+1]['t']-.03)
            pa=ns[q-1]['t']+.05 if q else 0
            s=max(pa,a-.11); u=np.clip((T-s)/max(.02,a-s),0,1); v=np.clip(1-(T-b)/.12,0,1); e=mj(u)*mj(v)
            m=e>w; i0=(T>=s)&(T<b+.12)&m
            tx[i0]=kx(n['p']); bl[i0]=black(n['p']); w=np.maximum(w,e)
            press=np.maximum(press,np.clip((T-a+.03)/.03,0,1)*np.clip(1-(T-b)/.07,0,1)); lift=np.maximum(lift,np.exp(-((T-a+.085)/.035)**2))
        F.append(dict(x=gs(x+(tx-x)*w,.012),press=gs(press,.006),black=gs(bl*w,.02),lift=gs(np.clip(lift-press,0,1),.012)))
    H.append(dict(c=c,F=F,act=gs(np.max([f['press'] for f in F],0),.05)))
# camera: smooth window that holds the notes on screen
lo=np.full(len(T),20.);hi=np.full(len(T),40.)
xs=np.array([(n['t'],kx(n['p'])) for n in N])
for i in range(0,len(T),24):
    m=(xs[:,0]>T[i]-.35)&(xs[:,0]<T[i]+1.5)
    if m.any(): lo[i:i+24]=xs[m,1].min();hi[i:i+24]=xs[m,1].max()
    elif i: lo[i:i+24]=lo[i-1];hi[i:i+24]=hi[i-1]
r=int(.8*SR)
from scipy.ndimage import minimum_filter1d as mn,maximum_filter1d as mx
lo=gs(mn(lo,2*r),.55);hi=gs(mx(hi,2*r),.55)
SPAN=np.clip(hi-lo+3.2,33,46);MID=np.clip((lo+hi)/2,SPAN/2,52-SPAN/2)
if __name__=='__main__':
    print(len(N),BARS[:3],len(BARS),BEATS[-1],'span',SPAN.min().round(1),SPAN.max().round(1))
    from collections import Counter; print(Counter((n['h'],n.get('f')) for n in N))
    e=[]                                                   # fingertip must be on its key when the note sounds
    for n in N:
        if 'f' in n: e.append(abs(H[n['h']]['F'][n['f']]['x'][int(round((n['t']+.01)*SR))]-kx(n['p'])))
    e=np.array(e);print('tip error in keys p50/p95/max',np.percentile(e,[50,95,100]).round(2),'missed',(e>.5).sum())
    off=[abs((kx(n['p'])-MID[int(n['t']*SR)])/SPAN[int(n['t']*SR)]) for n in N];print('off screen',sum(o>.5 for o in off))
    st=[abs(H[h]['F'][0]['x']-H[h]['F'][4]['x']).max() for h in(0,1)];print('max stretch',st)
