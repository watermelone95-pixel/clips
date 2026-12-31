import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TM=json.load(open('timing.json'));D=150.0;N=int(D*SR);r=np.random.default_rng(4)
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

EV=json.load(open('ev.json'));AR,DP=EV['AR'],EV['DP'][:6];E=EV
# ---- music: one tune, each level adds a layer. 104 bpm
B=60/104;ch=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
MEL=[[(0,76),(.75,72),(1.5,69),(2.5,72)],[(0,77),(.75,72),(1.5,69),(3,72)],[(0,79),(.75,76),(1.5,72),(2.5,76)],[(0,74),(.75,71),(1.5,67),(3,71)]]
def pad(n,d):t=T(d);return lp(sum(np.sin(2*np.pi*f(m)*t*(1+k*.003)+k)+.4*np.sin(4*np.pi*f(m)*t) for m in n for k in(-1,1)),1500)*np.minimum(1,t*2)*np.minimum(1,(d-t)*3)*.06
def bell(m,d=1.1):t=T(d);return(np.sin(2*np.pi*f(m)*t+1.6*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7))*np.exp(-t*4.2))*.4
def lvl(t):
    k=0
    for i in range(1,7):
        if t>=DP[i-1]+1.2 if i>1 else t>=9.9:k=i
    return 6 if t<8.7 else 3 if t>E['BM']+3 else k
cut=[(at('hook2',10),8.9),(at('d1',5)+.3,E['LD']+.15),(at('d1d',12),DP[1]+.1),(at('d2c',3),DP[2]+.1),(at('d3b',0)-.5,at('d3b',3)),(at('d3c',10),DP[3]+.3),(at('d4b',0)-.35,at('d4c',1)),(E['ST']-.6,at('d4e',1)),(at('d5b',8),E['LF']),(at('d6',12),at('d6b',2)),(E['PN']-.1,E['BM']+1.2),(at('e2',5)-.05,at('e2',7)),(at('e4',9),D)]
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

# ---- places
A=np.zeros((N+SR*3,2));n0=r.standard_normal((N+SR*3,2));tt=np.arange(N+SR*3)/SR
fxb=lambda f1,f2:np.stack([sosfilt(butter(2,[f1,f2],'band',fs=SR,output='sos'),n0[:,q]) for q in(0,1)],1)
gu=(.6+.4*np.sin(2*np.pi*.17*tt+1)*np.sin(2*np.pi*.071*tt))[:,None]
def bed(x,a,b,g,fi=.6):
    a=max(0,a);b=min(D,b);i,j=int(a*SR),int(b*SR);t=np.arange(j-i)/SR;e=np.clip(np.minimum(t/fi,(b-a-t)/fi),0,1);A[i:j]+=x[i:j]*e[:,None]*g
WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000);HISS=fxb(300,1100);RUMB=fxb(28,110)
bed(RAIN,AR[2]-.7,DP[2]+.9,.42);bed(HISS,AR[2]-.7,DP[2]+.9,.22)
for _ in range(190):put(A,click(),r.uniform(AR[2]-.3,DP[2]+.5),r.uniform(.05,.22),r.uniform(-.8,.8))
bed(WIND,AR[3]-.8,DP[3]+.8,1.1);bed(WIND,AR[4]-.8,E['tT']+.3,1.3);bed(WIND,E['tT'],E['ST'],3.2,.25);bed(HISS,E['tT'],E['ST'],1.0,.2);bed(WIND,at('d4e',1),DP[4]+1,2.0);bed(WIND,AR[5]-.6,DP[5]+.8,.5);bed(WIND,0,8.9,.8);bed(WIND,AR[6]-.6,E['PN'],1.0);bed(WIND,E['BM']+1,D,.45)
bed(RUMB,0,8.9,4.5,.3);bed(RUMB,AR[6]-1.5,E['IC']+1.5,3.2);bed(HISS,at('d3c',0),DP[3]+.5,.12)
for _ in range(70):put(A,click(),r.uniform(at('d3c',0),DP[3]),r.uniform(.1,.5),r.uniform(-.3,.3))
def chirp(f0,n=3):
    o=[]
    for i in range(n):t=T(.075);o+=[np.sin(2*np.pi*(f0+900*np.sin(np.pi*t/.075)+i*140)*t)*np.sin(np.pi*t/.075)**2,np.zeros(int(.045*SR))]
    return np.concatenate(o)
for _ in range(26):q=r.uniform(AR[1],DP[1]) if _%2 else r.uniform(at('e1',4),D-1);put(A,chirp(r.uniform(2300,3600),int(r.integers(2,5))),q,.16,r.uniform(-.8,.8))
for a,b in((.2,3.2),(AR[6]-.3,E['SW']+.8),(E['LZ'],at('d6c',2)+.6)):put(X,crowd(b-a),a,1.3)
# ---- flights: air rushes out, hangs, then dives in
def sweep(d,up):
    t=T(d);x=nz(d);o=np.zeros_like(x);n=12;L=len(x)//n
    for i in range(n):
        k=(i+.5)/n;k=k if up else 1-k;s=bp(x,200+900*k,1200+5200*k);w=np.clip(1-np.abs(t*n/d-(i+.5)),0,1);o+=s*w
    return o*np.sin(np.pi*t/d)**1.2
for k in range(1,6):put(X,sweep(1.7,True),DP[k]+.1,.75,-.2);put(X,sweep(1.7,False),AR[k+1]-1.75,.85,.2);put(X,thud(52),AR[k+1]+.02,.45);put(X,ding(84+2*k),DP[k]+2.5,.5);put(X,brass((45,52,57,64),.5),at('l%d'%(k+1),0),.22)
put(X,sweep(1.9,True),8.6,.9);put(X,sweep(1.7,False),AR[1]-1.75,.85);put(X,brass((45,52,57,64),.5),at('l1',0),.22)
for i in range(6):put(X,ding(76+i*2),9.8+i*.14,.32,(i-2.5)*.2)
# ---- moments
def laser(d=.5,f0=1500):t=T(d);p=2*np.pi*np.cumsum(f0*np.exp(-t*2.2)+220+60*np.sin(2*np.pi*38*t))/SR;return (np.tanh(3*np.sin(p))*.35+bp(nz(d),1500,7000)*.35+np.sin(p/4)*.5)*np.minimum(1,t*90)*np.minimum(1,(d-t)*18)
def frost(d=.7):
    t=T(d);y=bp(nz(d),2500,11000)*np.minimum(1,t*20)*np.minimum(1,(d-t)*5)*.7
    for i in range(int(d*26)):k=ding(96+int(r.integers(0,14)))[:int(.25*SR)]*.12;q=int(r.uniform(0,max(.01,d-.26))*SR);y[q:q+len(k)]+=k[:len(y)-q]
    return y
def bigboom(d=3.2,q=38):t=T(d);return np.tanh(1.8*(np.sin(2*np.pi*(q*t+9*(1-np.exp(-t*9))))*np.exp(-t*1.5)+lp(nz(d),420)*np.exp(-t*2.1)*2.2))
def hic():t=T(.13);p=2*np.pi*np.cumsum(330+900*(t/.13)**2)/SR;return (np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*t/.13)**.5*.7
def achoo():a=T(.35);x=bp(nz(.35),700,2600)*(a/.35)**2*.5;return np.concatenate([x,np.zeros(int(.05*SR)),bp(nz(.45),600,6000)*np.exp(-T(.45)*7)*1.6])
def shatter(d=1.4):
    t=T(d);y=hp(nz(d),2500)*np.exp(-t*5)*.6
    for i in range(40):k=ding(90+int(r.integers(0,20)))[:int(.3*SR)]*.22;q=int(abs(r.normal(0,.35))*SR);q=min(q,len(y)-len(k)-1);y[q:q+len(k)]+=k
    return y
L=E
put(X,bigboom(2.6,34),.0,.5);put(X,boing(120),at('hook2',12)+.12,.4);put(X,whoosh(.5,300,5000),8.5,1.0)
for i in range(6):put(X,boing(260)[:int(.12*SR)],AR[1]+.2+i*.3,.18)
put(X,boing(100),at('d1',5),.4)
t=T(1.05);put(X,np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*1.1))/SR)*.3*np.minimum(1,t*6),L['LD']-1.05,.5);put(X,bigboom(1.6,44),L['LD'],1.2);put(X,crash(),L['LD'],.6)
put(X,whoosh(.6),at('d1b',10)-.1,.9);put(X,laser(.62),at('d1b',13),.6,.2);put(X,frost(.8),at('d1b',15)+.05,.8,-.2);put(X,brass((57,61,64,69),.8),at('d1c',4),.4)
for n,o in((79,0),(76,.22),(72,.44),(76,.66),(79,.88)):put(X,bell(n+12,.7),at('d1c',8)+o,.5,.3)
put(X,engine(.9,50)*.4,at('d1d',4),.5);put(X,click(),at('d1d',7),1.2);put(X,thud(120),at('d1d',7),.6);put(X,ding(96),at('d1d',14),.6);put(X,ding(100),at('d1d',14)+.09,.6);put(X,boing(95),at('d1d',14)+.35,.4)
for q in('L1','L2'):put(X,laser(.36,1900),L[q],.8,.2);put(X,whoosh(.35),L[q]-.1,.9);put(X,shot(),L[q]+.08,.4,.5)
for i in range(5):q=L['HC']+i*.24;put(X,hic(),q-.06,.9,-.4);put(X,laser(.22,1700+i*160),q,.75,(-1)**i*.4);put(X,shot(),q+.05,.4,(-1)**i*.5)
put(X,lp(nz(.9),1800)*np.exp(-T(.9)*4),L['HC']+1.0,.6);put(X,boing(85),L['HC']+1.2,.5)
put(X,achoo(),L['SN']-.4,1.2);put(X,frost(.9),L['SN'],1.0);put(X,thud(90),L['SN']+.12,.6)
for i in range(4):put(X,click(),at('d3b',3)+i*.32,.7);put(X,ding(84+i*2),at('d3b',3)+i*.32,.35)
put(X,bigboom(2.4,30),at('d3c',11),.55);put(X,brass((45,46,52),1.6),at('d3c',11),.22)
put(X,whoosh(.7,300,5000),L['tT']-.1,1.4);t=T(1.6);put(X,np.sin(2*np.pi*np.cumsum(420+900*np.sin(np.pi*t/3.2))/SR)*.22*np.minimum(1,(1.6-t)*4),L['tT'],.5)
t=T(1.3);put(X,np.sin(2*np.pi*np.cumsum(980*np.exp(-t*.45)+30*np.sin(2*np.pi*8*t))/SR)*.3*np.minimum(1,t*8)*np.minimum(1,(1.3-t)*5),at('d4c',1)-.05,.5)
for i in range(3):put(X,bp(nz(.09),900,3500)*np.exp(-T(.09)*30),at('d4c',7)+.1+i*.16,.8)
put(X,boing(300),L['ST'],.4);put(X,ding(88),L['ST']+.6,.5);put(X,sweep(2.2,True),at('d4e',1)-.2,1.3);put(X,brass((57,61,64,69),1.4),at('d4e',5),.35);put(X,brass((62,66,69,74),1.6),at('d4e',9),.35);put(X,brass((57,64,69,73),2.0),at('d4e',14),.35)
put(X,whoosh(.25),L['HIT']-.2,1.2);put(X,bigboom(1.8,46),L['HIT'],1.3);put(X,shatter(1.0),L['HIT']+.02,.35);put(X,brass((57,61,64,69),.7),at('d5',12),.35)
for i in range(5):put(X,boing(75+i*4)[:int(.3*SR)],at('d5b',5)+i*.25,.3)
put(X,brass((57,56),.35),at('d5b',10)+.05,.2);put(X,brass((55,54),.35),at('d5b',10)+.4,.2);put(X,brass((53,52),.9),at('d5b',10)+.75,.2)
put(X,whoosh(.4),L['LF']-.4,1.1);put(X,thud(50),L['LF'],1.0);put(X,brass((57,61,64,69),1.2),L['LF']+.3,.45)
put(X,bigboom(2.6,30),at('d6',4),.7);put(X,whoosh(.7,300,5000),at('d6',7)+.2,1.2);put(X,bigboom(1.2,60),L['SW'],1.1);t=T(.62);put(X,np.sin(2*np.pi*np.cumsum(1300*np.exp(-t*2))/SR)*.3,L['SW']+.3,.5);put(X,bigboom(1.6,42),L['CR'],1.2);put(X,crash(),L['CR'],.5)
put(X,boom(),at('d6b',0)-.1,.8);put(X,bigboom(1.2,52),L['JP'],1.0);put(X,sweep(1.4,True),L['JP'],.9)
d_=at('d6c',2)+.75-L['LZ'];put(X,np.concatenate([laser(.5,1500),*[laser(.34,700)*.8]*int((d_-.5)/.34+1)])[:int(d_*SR)],L['LZ'],.5,-.2);put(X,shatter(.7),at('d6c',2),.4);put(X,thud(48),at('d6c',2),1.0)
put(X,frost(at('d6c',6)+.7-L['IC']),L['IC'],.6,-.2);put(X,ding(98),at('d6c',6),.6)
put(X,sweep(1.0,True),L['PN']-.95,1.3);put(X,bigboom(1.4,50),L['PN'],1.4);put(X,shatter(1.0),L['PN']+.02,.6)
t=T(max(.3,L['BM']-L['PN']-.1));put(X,np.sin(2*np.pi*np.cumsum(180+900*(t/t[-1])**2)/SR)*.16*(t/t[-1]),L['PN']+.1,.6)
put(X,bigboom(4.0,32),L['BM'],2.0);put(X,shatter(1.4),L['BM']+.03,1.0);put(X,hp(nz(2.5),700)*np.exp(-T(2.5)*1.6),L['BM'],.4)
for i,n in enumerate((69,73,76,81,85,88)):put(X,bell(n,1.6),L['BM']+1.4+i*.13,.35,(i-2.5)*.25)
put(X,thud(70),at('e1',7),.4)
for i in range(5):put(X,ding(100+(i*5)%7),at('e2',5)+i*.07,.35)
for n,o in((79,0),(76,.22),(72,.44),(76,.66),(79,.88)):put(X,bell(n+12,.7),at('e2',8)+o,.5,.3)
put(X,brass((57,61,64,69),1.0),L['AP'],.45);put(X,ding(91),L['AP'],.5);put(X,ding(93),at('e4',5),.4)
put(X,achoo(),L['SZ']-.4,1.3);put(X,frost(.8),L['SZ'],1.0);put(X,thud(90),L['SZ']+.12,.6);put(X,boing(110),L['SZ']+.6,.4)
put(X,brass((57,61,64,69),1.0),at('e5',1)+.05,.5);put(X,sweep(1.0,True),at('e5',1)+.1,.8)
# ---- mix
duck=np.ones(N+SR*3)
for q in TM:
    for w in q['words']:duck[int(max(0,w[1]-.08)*SR):int((w[2]+.12)*SR)]=.38
duck=lp(duck,5)
def room(x):
    o=np.zeros_like(x)
    for d,g in((.031,.30),(.047,.24),(.071,.18),(.113,.12)):i=int(d*SR);o[i:]+=x[:-i]*g
    return x+o*.5
mx=room(M)*.30*duck[:,None]+room(X)*.40*(1-.45*(1-duck))[:,None]+A*.17*(1-.3*(1-duck))[:,None]
mx=mx[:N];mx[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None];sf.write('bed.wav',mx/2,SR,subtype='PCM_24');print(np.abs(mx).max(),duck.min())
