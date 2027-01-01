import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TM=json.load(open('timing.json'));D=93.167;N=int(D*SR);r=np.random.default_rng(4)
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
# ---- music: a sneaky, bouncy tune; each level adds a layer. 112 bpm
B=60/112;ch=[(50,[62,65,69]),(46,[62,65,70]),(43,[62,67,70]),(45,[61,64,69])]
MEL=[[(0,74),(.5,77),(1,81),(1.75,80),(2.5,81)],[(0,82),(.75,81),(1.5,77),(2.5,74)],[(0,79),(.5,82),(1,86),(2,82),(3,79)],[(0,76),(.75,73),(1.5,76),(2.5,81),(3.25,79)]]
MAJ=[(50,[62,66,69]),(55,[62,67,71]),(57,[61,64,69]),(50,[62,66,69])]
def pad(n,d):t=T(d);return lp(sum(np.sin(2*np.pi*f(m)*t*(1+k*.003)+k)+.4*np.sin(4*np.pi*f(m)*t) for m in n for k in(-1,1)),1500)*np.minimum(1,t*2)*np.minimum(1,(d-t)*3)*.06
def bell(m,d=1.1):t=T(d);return(np.sin(2*np.pi*f(m)*t+1.6*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7))*np.exp(-t*4.2))*.4
def lvl(t):
    if t<at('h1',4):return 1
    if t<E['DP'][0]:return 3
    if t>E['tCEIL']:return 5
    if t>E['tWAVE']:return 6
    k=0
    for i in range(1,7):
        if t>=(DP[i-1]+1.2 if i>1 else AR[1]-.3):k=i
    return 3 if k==0 else k
cut=[(at('h1',3)+.1,at('h1',6)),(at('1b',4)-.05,at('1b',6)),(at('3b',9),at('3b',10)+.55),(at('3c',6),DP[3]+.1),(at('4b',8)-.1,at('4b',9)+.35),(at('4c',0)-.3,at('4c',3)+.7),(at('5a',6)-.05,at('5b',1)),(at('5c',8)+.1,at('5d',3)),(at('6b',7),E['tWAVE']+.05),(at('6g',3),at('6g',4)),(at('6g',8)+.3,D)]
isin=lambda t,L:any(p<=t<q for p,q in L)
for b in range(int(D/(4*B))+1):
    t0=b*4*B;root,c=(MAJ if t0>E['tWAVE']-1 and t0<E['tCEIL']-1 else ch)[b%4];L=lvl(t0+.01)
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
        if E['tWAVE']-1<t0<E['tCEIL']-1:n=c[int(o*2)%3]+12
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
WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000);HISS=fxb(300,1100);RUMB=fxb(28,110);SIZ=fxb(2500,7000)
W_=E['tWAVE']
bed(RUMB,0,W_,2.6,.2);bed(HISS,0,DP[3]+.6,.28,.2);bed(SIZ,0,DP[3]+.6,.10,.2);bed(RUMB,at('4c',4),AR[5],2.8,.9);bed(RUMB,E['tCEIL'],D,5.0,.3);bed(HISS,E['tCEIL'],D,.5,.3)
bed(RAIN,AR[5]-.7,DP[5]+.9,.34);bed(WIND,AR[5]-.8,DP[5]+.8,1.2);bed(WIND,at('5c',7),at('5d',2),2.2,.3);bed(WIND,AR[4]-.6,DP[4]+.6,.5);bed(WIND,AR[6]-.6,W_,.9);bed(WIND,at('h2',0),at('h2',2),1.2,.2)
def blub():d=r.uniform(.09,.2);t=T(d);a=r.uniform(90,190);return np.sin(2*np.pi*np.cumsum(a+a*1.6*(t/d)**2)/SR)*np.sin(np.pi*t/d)**.7*.8
for a,b,n in((0,at('h4'),34),(AR[1]-.4,DP[1]+.4,40),(AR[2]-.4,DP[2]+.3,34),(AR[3]-.4,DP[3]+.4,46),(AR[5],DP[5],26)):
    for _ in range(n):put(A,blub(),r.uniform(a,b),r.uniform(.5,1.6),r.uniform(-.8,.8))
for _ in range(190):put(A,click(),r.uniform(AR[5]-.3,DP[5]+.5),r.uniform(.05,.2),r.uniform(-.8,.8))
def chirp(f0,n=3):
    o=[]
    for i in range(n):t=T(.075);o+=[np.sin(2*np.pi*(f0+900*np.sin(np.pi*t/.075)+i*140)*t)*np.sin(np.pi*t/.075)**2,np.zeros(int(.045*SR))]
    return np.concatenate(o)
for _ in range(14):put(A,chirp(r.uniform(2300,3600),int(r.integers(2,5))),r.uniform(W_+.8,E['tCEIL']-.3),.2,r.uniform(-.8,.8))
for a,b,g in((AR[4]-.4,at('4c',2),1.0),(at('5d',0)-.2,DP[5]+.4,1.5),(W_+.9,at('6g',2),1.5)):put(X,crowd(b-a),a,g)
# ---- flights: air rushes out, hangs, then dives in
def sweep(d,up):
    t=T(d);x=nz(d);o=np.zeros_like(x);n=12;L=len(x)//n
    for i in range(n):
        k=(i+.5)/n;k=k if up else 1-k;s=bp(x,200+900*k,1200+5200*k);w=np.clip(1-np.abs(t*n/d-(i+.5)),0,1);o+=s*w
    return o*np.sin(np.pi*t/d)**1.2
for k in range(1,6):put(X,sweep(1.7,True),DP[k]+.1,.75,-.2);put(X,sweep(1.7,False),AR[k+1]-1.75,.85,.2);put(X,thud(52),AR[k+1]+.02,.45);put(X,ding(84+2*k),DP[k]+1.35,.5);put(X,brass((45,52,57,64),.5),at('L%d'%(k+1),0),.22)
put(X,sweep(1.5,True),DP[0]-.1,.9);put(X,sweep(1.7,False),AR[1]-1.75,.85);put(X,brass((45,52,57,64),.5),at('L1',0),.22)
for i in range(6):put(X,ding(76+i*2),at('h4',4)+i*.13,.32,(i-2.5)*.2)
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
def yell(d=.8,a=420):t=T(d);p=2*np.pi*np.cumsum(a*(1+.55*np.sin(np.pi*t/d))+22*np.sin(2*np.pi*9*t))/SR;return bp(np.sign(np.sin(p))*.5+np.sin(p),500,2600)*np.minimum(1,t*25)*np.minimum(1,(d-t)*8)*.55
def toot(d=.9,a=233):t=T(d);p=2*np.pi*np.cumsum(a*(1+.012*np.sin(2*np.pi*6*t))*(1-.25*np.exp(-t*30)))/SR;return lp(sum(np.sin(p*k)/k for k in range(1,9)),3400)*np.minimum(1,t*30)*np.minimum(1,(d-t)*9)*.5
def hiss(d=.9):t=T(d);return bp(nz(d),2500,9000)*np.minimum(1,t*20)*np.exp(-t*3)*.8
def fwump():t=T(.55);return np.sin(2*np.pi*(58*t+4*(1-np.exp(-t*18))))*np.exp(-t*7)+lp(nz(.55),900)*np.exp(-t*12)*.9
def puf():t=T(.22);return lp(nz(.22),1300)*np.exp(-t*20)+np.sin(2*np.pi*105*t)*np.exp(-t*22)*.6
def snore(d=.8):t=T(d);p=2*np.pi*np.cumsum(70+18*np.sin(2*np.pi*.6*t))/SR;return lp(np.sign(np.sin(p))*(.6+.4*np.sin(2*np.pi*27*t)),700)*np.sin(np.pi*t/d)*.35
def smack():t=T(.1);return bp(nz(.1),900,4000)*np.exp(-t*50)+np.sin(2*np.pi*np.cumsum(500+2600*(t/.1))/SR)*np.exp(-t*30)*.6
hop=lambda t,g=.35,b=170:(put(X,boing(b),t,g),put(X,whoosh(.3),t,.35))
# hook
put(X,snore(.75),.05,.8);put(X,boing(120),at('h1',4)+.2,.5);put(X,bigboom(2.8,34),at('h1',6)-.02,1.3);put(X,brass((38,45,50,53),1.1),at('h1',6),.4)
put(X,hiss(1.2),at('h2',2),.9);put(X,ding(74),at('h2',3),.3)
for i,(n,o) in enumerate(((0,.1),(1,0),(3,0),(4,0),(5,.15))):hop(at('h3',n,)+o,.28,200+i*25);put(X,puf(),at('h3',n)+o+.42,.5)
put(X,boing(90),at('h3',6),.3)
put(X,brass((50,57,62,66),.5),at('h4',0),.3);put(X,brass((50,57,62,66),.5),at('h4',4),.35);put(X,bigboom(1.8,42),at('h4',7),.8);put(X,brass((46,53,58,62,65),1.2),at('h4',7),.5)
# the couch
put(X,ding(86),at('1a',3),.35);put(X,hiss(2.0),at('1b',2),.7);put(X,bell(62,2.2),at('1b',4),.5);put(X,bell(58,2.0),at('1b',4)+.3,.4)
for i in range(4):put(X,brass((57-i,),.22),at('1b',6)+i*.2,.16)
t=T(1.2);put(X,lp(np.sign(np.sin(2*np.pi*np.cumsum(70+30*np.sin(2*np.pi*3*t))/SR)),500)*np.sin(np.pi*t/1.2)*.4,at('1c',3),.6)
hop(at('1c',5)+.1,.6,150);put(X,thud(80),at('1c',5)+.72,.9);put(X,click(),at('1c',5)+.74,.8);put(X,ding(93),at('1c',5)+.95,.35)
# the kitchen
put(X,boing(260)[:int(.2*SR)],at('2a',8),.3);put(X,ding(91),at('2a',8),.45);put(X,ding(95),at('2a',8)+.1,.45)
for i in range(7):put(X,blub(),at('2a',8)+i*.13,.9,.3)
t=T(.16)
for o in(0,.18):put(X,np.sin(2*np.pi*np.cumsum(900-2200*t)/SR)*np.sin(np.pi*t/.16)*.5,at('2b',0)+o,.5,.4)
put(X,brass((38,45,50,53),1.3),at('2b',5)+.05,.45);put(X,bigboom(2.0,36),at('2b',5),.6);put(X,brass((41,48,53,56),1.4),at('2b',8),.32);put(X,thud(70),at('2b',14),.5)
# jump school
t=T(.34);wh=np.sin(2*np.pi*np.cumsum(2500+160*np.sign(np.sin(2*np.pi*34*t)))/SR)*np.minimum(1,t*60)*np.minimum(1,(.34-t)*30)*.4
put(X,wh,at('3a',4)-.12,.5);put(X,wh,at('3b',0)-.08,.45);put(X,ding(81),at('3a',6),.5)
hop(at('3b',2)+.15,.35);put(X,puf(),at('3b',2)+.65,.8);put(X,ding(93),at('3b',4),.45);put(X,ding(97),at('3b',4)+.1,.45)
hop(at('3b',7)+.1,.3,110);put(X,puf(),at('3b',7)+.6,.6);put(X,brass((45,46),.35),at('3b',9),.2);put(X,hiss(1.0),at('3b',10),1.2);put(X,bigboom(1.0,60),at('3b',10),.7);put(X,yell(.85,430),at('3b',10)+.1,.8);put(X,sweep(.7,True),at('3b',10)+.1,.7)
for i,(n,o) in enumerate(((0,0),(2,0),(3,0))):hop(at('3c',n)+o,.3,180+i*30);put(X,hiss(.3),at('3c',n)+.28,.8);put(X,yell(.18,500+i*60),at('3c',n)+.1,.35)
hop(at('3c',4)-.05,.5,240);put(X,puf(),at('3c',4)+.29,1.0);put(X,brass((57,62,66,69),.55),at('3c',4)+.3,.4);put(X,brass((54,),.25),at('3c',7)+.25,.25);put(X,brass((50,),.45),at('3c',7)+.5,.25)
# the market
for i in range(5):put(X,ding(96+(i*5)%7),at('4a',2)+i*.07,.35)
put(X,ding(88),at('4a',5),.5);put(X,brass((62,66,69),.5),at('4a',8),.25)
put(X,engine(.7,55)*.5,at('4b',1)-.1,.5);put(X,click(),at('4b',3),1.1);put(X,puf(),at('4b',5)-.02,1.0);put(X,ding(98),at('4b',5)+.1,.5);put(X,ding(103),at('4b',5)+.2,.5)
put(X,toot(1.0,196),at('4c',3)-.02,1.1);put(X,toot(.9,98),at('4c',3)-.02,.6);put(X,bigboom(2.2,30),at('4c',3)+.35,.7);put(X,brass((38,39,45),1.2),at('4c',7),.28);put(X,crowd(1.2)*1.6,at('4c',7),1.2)
# the gap
hop(at('5a',1),.45,210);put(X,whoosh(.9,300,4000),at('5a',2),.6);put(X,thud(75),at('5a',6)-.03,1.0);put(X,yell(.4,620),at('5a',6)+.1,.45,.3)
put(X,whoosh(.4,300,5000),E['tTHR'],1.1);put(X,fwump(),E['tLAND']+.05,.8,.3);put(X,hiss(.5),E['tLAND']+.1,.7,.3);hop(at('5b',5)+.33,.45,230);put(X,ding(95),at('5b',5)+.8,.4,.3)
put(X,brass((45,),.4),at('5c',3),.2);put(X,brass((44,),.7),at('5c',4)+.1,.2);put(X,run(.34),at('5c',7),.9);put(X,whoosh(.6,300,5000),at('5c',8)+.05,1.3);put(X,thud(60),at('5c',8)+.06,.7)
t=T(1.5);put(X,np.sin(2*np.pi*np.cumsum(300+560*np.sin(np.pi*t/3.0))/SR)*.16*np.minimum(1,t*4)*np.minimum(1,(1.5-t)*3),at('5c',8)+.1,.6)
for i in range(44):put(X,whoosh(.22,400,3000),at('5d',1)+.1+i*.03,.4,r.uniform(-.7,.7));put(X,puf(),at('5d',1)+.75+i*.032,.35,r.uniform(-.7,.7))
t=T(.9);put(X,np.sin(2*np.pi*np.cumsum(950*np.exp(-t*.8))/SR)*.25*np.minimum(1,t*8)*np.minimum(1,(.9-t)*6),at('5d',2)+.1,.6)
put(X,fwump(),E['tHEAP'],2.0);put(X,bigboom(1.3,48),E['tHEAP'],.7);hop(at('5d',5)+.2,.6,190);put(X,brass((57,62,66,69),1.1),at('5d',5)+.35,.5)
for i,n in enumerate((74,78,81,86)):put(X,bell(n,1.2),at('5d',5)+.4+i*.1,.35)
# the top
put(X,brass((50,51),.5),at('6a',0),.18);put(X,boing(95),at('6a',3),.3)
for i,n in enumerate((81,86,85,78)):put(X,bell(n,1.8),at('6a',4)+i*.28,.32,(i-1.5)*.2)
for i,n in enumerate((74,77,81)):put(X,bell(n,1.6),at('6b',0)+i*.4,.25)
put(X,bigboom(2.0,34),at('6c',1)-.03,.9);put(X,brass((38,44,50,53),1.0),at('6c',1),.35);put(X,brass((37,43,49),1.1),at('6c',2),.3);put(X,ding(70),at('6d',3),.4)
t=T(.5);put(X,bp(nz(.5),500,2400)*(t/.5)**2*.6,at('6e',4)-.55,.6)
put(X,bigboom(3.4,30),E['tSTOP']-.05,1.6);put(X,sweep(1.6,True),E['tWAVE']-.1,1.6);put(X,brass((50,57,62,66,69),1.8),E['tWAVE']+.05,.55)
for i,n in enumerate((74,78,81,86,90,93)):put(X,bell(n,1.8),E['tWAVE']+.15+i*.11,.4,(i-2.5)*.25)
for a,b in((4,0),(5,.05),(6,.25),(7,.25)):put(X,smack(),at('6f',a)+b+.1,.9,r.uniform(-.5,.5))
put(X,ding(78),at('6g',1)+.1,.3);put(X,ding(74),at('6g',3)+.1,.35)
put(X,bigboom(3.0,30),E['tCEIL'],1.4);put(X,brass((38,39,45,51),1.5),E['tCEIL'],.45);put(X,yell(.5,480),at('6g',5),.3)
for i in range(9):put(X,hiss(.25),E['tCEIL']+.3+i*.27,.45,r.uniform(-.7,.7))
put(X,brass((57,),.18),at('6g',8)+.45,.28);put(X,brass((56,),.18),at('6g',8)+.65,.28);put(X,brass((50,45,38),.6),at('6g',8)+.86,.4)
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
