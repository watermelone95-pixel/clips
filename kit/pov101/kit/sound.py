import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TM=json.load(open('timing.json'));D=90.0;N=int(D*SR);r=np.random.default_rng(4)
S={s['id']:s for s in TM};at=lambda i,w=None:S[i]['t0'] if w is None else S[i]['words'][w][1]
M=np.zeros((N+SR*3,2));X=np.zeros((N+SR*3,2))
def put(B,x,t,g=1,p=0):
    i=int(t*SR);
    if i<0 or i>=N:return
    x=x[:len(B)-i];B[i:i+len(x),0]+=x*g*(1-max(0,p));B[i:i+len(x),1]+=x*g*(1+min(0,p))
T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,fs=SR,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
nz=lambda d:r.standard_normal(int(d*SR));f=lambda m:440*2**((m-69)/12)
# instruments
def pizz(m,d=.45):t=T(d);return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(9+k*5))/k for k in(1,2,3,4))*np.minimum(1,t*600)*.5
def tuba(m,d=.3):t=T(d);e=np.minimum(1,t*60)*np.minimum(1,(d-t)*30);return lp(np.tanh(2.2*np.sin(2*np.pi*f(m)*t)+.5*np.sin(4*np.pi*f(m)*t)),900)*e*.5
def clar(m,d=.25):t=T(d);v=1+.004*np.sin(2*np.pi*5.5*t);p=2*np.pi*np.cumsum(f(m)*v)/SR;e=np.minimum(1,t*50)*np.minimum(1,(d-t)*25);return sum(np.sin(p*k)/k**1.3 for k in(1,3,5,7))*e*.33
def snare(g=1):t=T(.16);return(hp(nz(.16),1500)*np.exp(-t*34)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*40)*.5)*g
def kick():t=T(.25);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*13)
hat=lambda:hp(nz(.05),7000)*np.exp(-T(.05)*80)*.3
def shaker():t=T(.09);return bp(nz(.09),4000,9000)*np.sin(np.pi*t/.09)*.3
# sound effects
def whoosh(d=.3,a=500,b=4000):t=T(d);x=nz(d);y=np.zeros_like(x);z=0;fc=a+(b-a)*np.sin(np.pi*t/d);k=1-np.exp(-2*np.pi*fc/SR)
def whoosh(d=.3,a=400,b=3500):
    t=T(d);n=6;L=len(t)//n;x=nz(d);return bp(x,a,b)*np.sin(np.pi*t/d)**2*.5
def shot():t=T(.13);return np.tanh(3*(lp(nz(.13),3200)*np.exp(-t*45)+np.sin(2*np.pi*(90*t+4*(1-np.exp(-t*50))))*np.exp(-t*26)))*.6
def thud(q=60):t=T(.4);return np.sin(2*np.pi*(q*t+6*(1-np.exp(-t*22))))*np.exp(-t*11)+lp(nz(.4),700)*np.exp(-t*24)*.8
def click():t=T(.05);return(bp(nz(.05),1800,6000)*np.exp(-t*130)+np.sin(2*np.pi*2300*t)*np.exp(-t*160)*.6)
def boing(b=170):t=T(.5);p=2*np.pi*np.cumsum(b*(1+.9*t/.5)+50*np.sin(2*np.pi*17*t)*np.exp(-t*5))/SR;return(np.sin(p)+.35*np.sin(2*p))*np.exp(-t*7)*.6
def boom():t=T(.34);return np.sin(2*np.pi*(78*t+1.4*np.sin(2*np.pi*3*t)))*np.sin(np.pi*t/.34)**.6*.9+np.sin(2*np.pi*156*t)*np.sin(np.pi*t/.34)*.3
def run(d,rate=24):
    y=np.zeros(int(d*SR)+SR)
    for i in range(int(d*rate)):
        t=T(.12);h=(np.sin(2*np.pi*(r.uniform(60,95))*t)*np.exp(-t*38)+lp(nz(.12),500)*np.exp(-t*50)*.7)*r.uniform(.3,1);j=int(r.uniform(0,d)*SR);y[j:j+len(h)]+=h
    y=y[:int(d*SR)];t=T(d)[:len(y)];return y*np.minimum(1,t*4)*np.minimum(1,(d-t)*6)*.55
def engine(d,b=42):t=T(d);p=2*np.pi*np.cumsum(b*(1+.12*np.sin(2*np.pi*.7*t)))/SR;y=np.tanh(2*(np.sin(p)+.6*np.sin(p*2.01)+.5*np.sin(p*3.5)))+lp(nz(d),500)*.8;return lp(y,700)*(1+.4*np.sin(p/2))*np.minimum(1,t*5)*np.minimum(1,(d-t)*6)*.35
def ding(m=88):t=T(.9);return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(4+k))*a for k,a in((1,1),(2.76,.5),(5.4,.2)))*.35
def brass(n,d=.5):t=T(d);return lp(sum(np.sign(np.sin(2*np.pi*f(m)*t))*.18+np.sin(2*np.pi*f(m)*t)*.25 for m in n),2400)*np.minimum(1,t*50)*np.minimum(1,(d-t)*10)
def crash():t=T(.7);return hp(nz(.7),900)*np.exp(-t*8)*.45+thud(80)[0] *0
def crowd(d):
    y=np.zeros(int(d*SR))
    for i in range(16):
        b0=r.uniform(130,260);t=T(d);p=2*np.pi*np.cumsum(b0*(1+.12*np.sin(2*np.pi*5*t+r.uniform(0,6))))/SR;g=np.maximum(0,np.sin(2*np.pi*r.uniform(4.4,5.6)*t+r.uniform(0,6)));y+=bp(np.sign(np.sin(p)),500,1700)*g
    return y*np.minimum(1,T(d)*6)*np.minimum(1,(d-T(d))*4)*.09

EV=json.load(open('ev.json'));AR,DP=EV['AR'],EV['DP'][:6];sp,cs,tF,tL,HD=[EV[k] for k in('sp','cs','tF','tL','HD')]
# ---- music: one tune, each level adds a layer. 104 bpm
B=60/104;ch=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
MEL=[[(0,76),(.75,72),(1.5,69),(2.5,72)],[(0,77),(.75,72),(1.5,69),(3,72)],[(0,79),(.75,76),(1.5,72),(2.5,76)],[(0,74),(.75,71),(1.5,67),(3,71)]]
def pad(n,d):t=T(d);return lp(sum(np.sin(2*np.pi*f(m)*t*(1+k*.003)+k)+.4*np.sin(4*np.pi*f(m)*t) for m in n for k in(-1,1)),1500)*np.minimum(1,t*2)*np.minimum(1,(d-t)*3)*.06
def bell(m,d=1.1):t=T(d);return(np.sin(2*np.pi*f(m)*t+1.6*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7))*np.exp(-t*4.2))*.4
def lvl(t):
    k=0
    for i in range(1,7):
        if t>=DP[i-1]+1.2 if i>1 else t>=7.5:k=i
    return 6 if t<3.3 else k
cut=[(at('bed2',4)+.45,DP[1]+.1),(at('street2',6)+.3,at('street2',7)+1.0),(at('viral2',3)-.05,DP[3]+.1),(at('snow2',3)+.3,DP[4]+.1),(at('car2',7)+.25,at('car2',8)+.95),(at('top2',8)-.05,at('fall',4)+.2),(tL,at('end',2)+.1)]
isin=lambda t,L:any(p<=t<q for p,q in L)
for b in range(int(D/(4*B))+1):
    root,c=ch[b%4];t0=b*4*B;L=lvl(t0+.01)
    if not isin(t0,cut) and t0<D-2:put(M,pad([n for n in c],4*B+.2),t0,.55 if L in(0,6,3) else .38)
    for q in range(16):
        t=t0+q*B/4
        if t>D-1.6 or isin(t,cut):continue
        L=lvl(t)
        if q%4==0 and L!=1:put(M,kick(),t,.34 if L in(3,5,6) else .22)
        if q%8==4 and L>=2:put(M,snare(),t,.22)
        if q%2==0 and L>=2:put(M,hat(),t,.22,.3)
        if L==4 and q%2:put(M,click(),t,.10,-.4)
        if L==4 and q%4==2:put(M,pizz(c[q%3]+24,.2),t,.12,.5)
        if q in(0,3,6,10):put(M,(tuba if L in(3,5) else pizz)(root-(0 if L==1 else 12)+(12 if q==6 and L==5 else 0),.32),t,.5)
        if q%4==2 and L!=1:
            for k,n in enumerate(c):put(M,pizz(n,.3),t,.17,(k-1)*.4)
    for o,n in MEL[b%4]:
        t=t0+o*B
        if t>D-1.8 or isin(t,cut):continue
        L=lvl(t)
        if L in(1,2,4):put(M,bell(n),t,.24,-.2)
        elif L in(3,6,0):put(M,brass((n-12,n),.34),t,.16,-.15);put(M,bell(n+12),t,.16,.3)
        else:put(M,clar(n-12,.24),t,.24,.15);put(M,bell(n),t,.12,-.3)
for k,n in enumerate((45,57,60,64,69,76)):put(M,pizz(n,1.6),D-1.35,.42,(k-2.5)*.15)
# ---- places
A=np.zeros((N+SR*3,2));n0=r.standard_normal((N+SR*3,2));tt=np.arange(N+SR*3)/SR
fxb=lambda f1,f2:np.stack([sosfilt(butter(2,[f1,f2],'band',fs=SR,output='sos'),n0[:,q]) for q in(0,1)],1)
gu=(.6+.4*np.sin(2*np.pi*.17*tt+1)*np.sin(2*np.pi*.071*tt))[:,None]
def bed(x,a,b,g,fi=.6):
    a=max(0,a);b=min(D,b);i,j=int(a*SR),int(b*SR);t=np.arange(j-i)/SR;e=np.clip(np.minimum(t/fi,(b-a-t)/fi),0,1);A[i:j]+=x[i:j]*e[:,None]*g
WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000);HISS=fxb(300,1100)
bed(RAIN,AR[2]-.7,DP[2]+.9,.42);bed(HISS,AR[2]-.7,DP[2]+.9,.22)
for _ in range(150):put(A,click(),r.uniform(AR[2]-.3,DP[2]+.5),r.uniform(.05,.22),r.uniform(-.8,.8))
bed(HISS,AR[1]-.4,DP[1]+.6,.06);bed(WIND,AR[4]-.8,DP[4]+.8,1.5);bed(WIND,AR[5]-.6,DP[5]+.8,.4);bed(WIND,AR[6]-.6,tF+1,.55);bed(WIND,0,8,.5)
t=T(DP[1]-AR[1]+.8);put(A,(np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t))*.05*np.minimum(1,t*2),AR[1]-.2,.5)
def chirp(f0,n=3):
    o=[]
    for i in range(n):t=T(.075);o+=[np.sin(2*np.pi*(f0+900*np.sin(np.pi*t/.075)+i*140)*t)*np.sin(np.pi*t/.075)**2,np.zeros(int(.045*SR))]
    return np.concatenate(o)
for _ in range(16):put(A,chirp(r.uniform(2300,3600),int(r.integers(2,5))),r.uniform(AR[5],DP[5]),.16,r.uniform(-.8,.8))
for a,b in((AR[3]-.4,at('viral2',0)),(AR[6]-.3,at('top2',8)),(0,2.6)):put(X,crowd(b-a),a,1.5)
def keys(a,b,rate,g):
    t=a
    while t<b:put(X,click(),t,g*r.uniform(.5,1),r.uniform(-.2,.2));t+=r.uniform(.6,1.4)/rate
keys(AR[1]+.2,at('bed',7),7,.3);keys(AR[4],at('snow2',2),13,.34);keys(tL+.7,at('end',2),6,.25)
# ---- flights: air rushes out, hangs, then dives in
def sweep(d,up):
    t=T(d);x=nz(d);o=np.zeros_like(x);n=12;L=len(x)//n
    for i in range(n):
        k=(i+.5)/n;k=k if up else 1-k;s=bp(x,200+900*k,1200+5200*k);w=np.clip(1-np.abs(t*n/d-(i+.5)),0,1);o+=s*w
    return o*np.sin(np.pi*t/d)**1.2
for k in range(1,6):put(X,sweep(1.7,True),DP[k]+.1,.75,-.2);put(X,sweep(1.7,False),AR[k+1]-1.75,.85,.2);put(X,thud(52),AR[k+1]+.02,.45);put(X,ding(84+2*k),DP[k]+2.5,.5);put(X,brass((45,52,57,64),.5),at('l%d'%(k+1),0),.22)
put(X,sweep(1.9,True),2.6,.8);put(X,sweep(1.7,False),AR[1]-1.75,.85);put(X,brass((45,52,57,64),.5),at('l1',0),.22)
for i in range(6):put(X,ding(76+i*2),3.6+i*.16,.32,(i-2.5)*.2)
# ---- moments
put(X,click(),at('bed',7),1.0);put(X,ding(91),at('bed',11)-.05,.5);put(X,ding(91),at('bed',12),.5);put(X,boing(150),at('bed2',4)+.5,.5)
put(X,engine(2.6,46),sp-2.4,.8,.5);put(X,sweep(.8,False),sp-.55,.9,.3);put(X,hp(nz(.9),700)*np.exp(-T(.9)*5),sp,.75);put(X,thud(60),sp,.7);put(X,ding(93),at('street2',4)-.1,.7);put(X,ding(93),at('street2',4)+.06,.5);put(X,boing(110),at('street2',7)+.55,.5)
for i in range(22):put(X,ding(70+i),at('viral',2)+i*.1,.13,(-1)**i*.4)
put(X,crash(),at('viral',10)-.02,.8);put(X,brass((57,61,64,69),.9),at('viral',9),.4);put(X,ding(96),at('viral2',4)-.05,.6);put(X,boing(95),at('viral2',5)+.35,.6)
for i,n in enumerate((62,61,60,59)):put(X,brass((n,n-12),.34 if i<3 else .8),at('viral2',5)+.42+i*.0+i*.18,.0)
put(X,whoosh(.5),at('snow',7),.8);put(X,thud(75),at('snow2',3)+.1,.5);put(X,boing(140),at('snow2',5)+.05,.45)
put(X,engine(2.5,58),cs-2.4,1.0,-.4)
t=T(.85);put(X,(np.sin(2*np.pi*np.cumsum(1500-420*t+60*np.sin(2*np.pi*31*t))/SR)*.35+bp(nz(.85),900,3200)*.6)*np.sin(np.pi*t/.85)**.6,cs-.72,.42,-.1);put(X,lp(nz(1.8),1200)*np.exp(-T(1.8)*2.6),cs-.2,.6);put(X,boing(210),cs+.5,.5);put(X,ding(90),cs+1.0,.6)
put(X,thud(80),at('car2',2),.3)
for i in range(16):put(X,click(),r.uniform(AR[6],at('top2',8)),.8,r.uniform(-.7,.7))
put(X,brass((57,64,69,73),1.2),at('top',0)-.1,.5);put(X,hp(nz(.25),2200)*np.sin(2*np.pi*14*T(.25))*np.exp(-T(.25)*9),at('top2',8)-.05,.7);put(X,thud(58),at('top2',12)-.02,.5)
# ---- the fall
put(X,boom(),at('fall',1),1.0);put(X,boom(),at('fall',4),1.2);put(X,crash(),tF,.7);t=T(HD*5+.3);put(X,np.sin(2*np.pi*np.cumsum(1250*np.exp(-t*.62)+18*np.sin(2*np.pi*7*t))/SR)*.3*np.minimum(1,t*8),tF+.1,.45)
for i in range(1,6):q=tF+.35+HD*i;put(X,thud(95-i*7),q,1.0,(-1)**i*.3);put(X,boing(230-i*24),q+.02,.55,(-1)**i*.3)
put(X,crash(),tL,.9);put(X,thud(44),tL,1.2);put(X,ding(91),at('end',2),.5);put(X,ding(91),at('end',3),.5);put(X,brass((57,61,64,69),.5),at('end',3)+.8,.3)
# ---- mix
v,vs=sf.read('voice.wav');v=resample_poly(v,SR//gcd,vs//gcd) if False else resample_poly(v,2,1);v=v[:N];V=np.zeros(N+SR*3);V[:len(v)]=v
V=hp(V,75);env=np.abs(V);env=lp(env,6);duck=1-.62*np.clip(env/.06,0,1)
def room(x):
    o=np.zeros_like(x)
    for d,g in((.031,.30),(.047,.24),(.071,.18),(.113,.12)):i=int(d*SR);o[i:]+=x[:-i]*g
    return x+o*.5
mx=V[:,None]*1.0+room(M)*.30*duck[:,None]+room(X)*.40*(1-.45*(1-duck))[:,None]+A*.17*(1-.3*(1-duck))[:,None]
mx=mx[:N];mx[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None];mx=np.tanh(mx*1.15/np.abs(mx).max()*1.25)/1.25;sf.write('mix.wav',mx/np.abs(mx).max()*.92,SR)
