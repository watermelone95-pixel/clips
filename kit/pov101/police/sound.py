import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TM=json.load(open('timing.json'));D=TM[-1]['t1'];N=int(D*SR);r=np.random.default_rng(4)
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

E=json.load(open('ev.json'));AR,DP=E['AR'],E['DP'][:6]
# ---- music: a sneaky cop-show groove in A minor, 116 bpm; each rank adds a layer
B=60/116
BASS=[[(0,45),(.75,45),(1,48),(1.5,50),(2.25,51),(2.5,50),(3,48),(3.5,43)],[(0,45),(.75,45),(1,48),(1.5,50),(2.5,52),(3,55),(3.5,52)],[(0,50),(.75,50),(1,53),(1.5,55),(2.5,53),(3,50),(3.5,48)],[(0,52),(.5,51),(1,50),(1.5,48),(2,47),(3,44),(3.5,40)]]
CH=[[69,72,76,79],[69,72,76,79],[69,74,77,81],[68,71,74,76]]
MEL=[[(0,81),(.5,84),(.75,81),(2,79),(2.5,81)],[(1,81),(1.5,84),(2,88),(2.75,86),(3.25,84)],[(0,86),(.5,84),(1,81),(2.5,79),(3,77)],[(0,76),(1,80),(1.5,83),(2.5,86),(3,83)]]
def slap(m,d=.24):t=T(d);return lp(np.tanh(2.6*(np.sin(2*np.pi*f(m-12)*t)+.5*np.sin(4*np.pi*f(m-12)*t)+.25*np.sin(6*np.pi*f(m-12)*t)*np.exp(-t*25))),1500)*np.minimum(1,t*300)*np.exp(-t*5)*np.minimum(1,(d-t)*40)*.55
def wah(n,d=.13):
    t=T(d);x=sum(np.sign(np.sin(2*np.pi*f(m)*t))for m in n)*.12;return bp(x,700,2600)*np.exp(-t*16)*np.minimum(1,t*400)
def bell(m,d=1.1):t=T(d);return(np.sin(2*np.pi*f(m)*t+1.6*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7))*np.exp(-t*4.2))*.4
def flute(m,d=.3):t=T(d);return(np.sin(2*np.pi*f(m)*t*(1+.003*np.sin(2*np.pi*6*t)))+.2*np.sin(4*np.pi*f(m)*t)+bp(nz(d),1500,5000)*.06)*np.minimum(1,t*30)*np.minimum(1,(d-t)*14)*.35
def lvl(t):
    if t<E['DP'][0]:return 3
    if t>=at('6f'):return 5
    k=0
    for i in range(1,7):
        if t>=(DP[i-1]+.6 if i>1 else AR[1]-.3):k=i
    return 3 if k==0 else k
cut=[(at('h3',2)-.02,DP[0]),(at('1a',8)-.05,at('1b')),(at('1b',6),at('1b',8)+.3),(at('2a',5),at('2a',7)+.5),(at('2b',3),at('2c',0)),(at('2c',1)+.1,at('2c',2)),(at('3b',3)-.1,at('3c',0)),(at('4a',7),at('4a',10)+.5),(at('4b',0)-.1,at('4b',2)+.4),(at('4c',0)-.1,at('4c',2)),(at('5b',5),at('5b',6)),(at('5c',3)-.05,DP[5]+.1),(at('6a',2)-.1,at('6b',0)),(at('6b',6)-.1,at('6e',3)),(at('6g',0)-.05,at('6g',2))]
isin=lambda t,L:any(p<=t<q for p,q in L)
for b in range(int(D/(4*B))+1):
    t0=b*4*B;q4=b%4
    for o,n in BASS[q4]:
        t=t0+o*B
        if t<D-1 and not isin(t,cut):put(M,slap(n,.26),t,.62)
    for q in range(16):
        t=t0+q*B/4+(.018 if q%2 else 0)
        if t>D-1 or isin(t,cut):continue
        L=lvl(t)
        if q in(0,6,8)or L>=5 and q==14:put(M,kick(),t,.42)
        if q in(4,12):put(M,snare(),t,.34)
        if q%2==0 or L>=3:put(M,hat(),t,.20 if q%4 else .30,.3)
        if L>=2 and q in(2,3,6,10,11,14):put(M,wah(CH[q4][:3]),t,.9,-.45)
        if L>=4 and q%4==2:put(M,pizz(CH[q4][q%3]+12,.25),t,.15,.5)
        if L>=5 and q in(0,10):put(M,brass(CH[q4][:3],.16),t,.13,.3)
    for o,n in MEL[q4]:
        t=t0+o*B
        if t>D-1.2 or isin(t,cut):continue
        L=lvl(t)
        if L in(1,2,4):put(M,flute(n,.28),t,.26,-.2)
        elif L==3:put(M,clar(n-12,.24),t,.24,.15);put(M,bell(n),t,.10,-.3)
        else:put(M,brass((n-12,n),.26),t,.17,-.15);put(M,bell(n),t,.12,.3)
# ---- places
A=np.zeros((N+SR*3,2));n0=r.standard_normal((N+SR*3,2));tt=np.arange(N+SR*3)/SR
fxb=lambda f1,f2:np.stack([sosfilt(butter(2,[f1,f2],'band',fs=SR,output='sos'),n0[:,q]) for q in(0,1)],1)
gu=(.6+.4*np.sin(2*np.pi*.17*tt+1)*np.sin(2*np.pi*.071*tt))[:,None]
def bed(x,a,b,g,fi=.6):
    a=max(0,a);b=min(D,b);i,j=int(a*SR),int(b*SR);t=np.arange(j-i)/SR;e=np.clip(np.minimum(t/fi,(b-a-t)/fi),0,1);A[i:j]+=x[i:j]*e[:,None]*g
def chirp(f0,n=3):
    o=[]
    for i in range(n):t=T(.075);o+=[np.sin(2*np.pi*(f0+900*np.sin(np.pi*t/.075)+i*140)*t)*np.sin(np.pi*t/.075)**2,np.zeros(int(.045*SR))]
    return np.concatenate(o)
NITE=fxb(60,260);CITY=fxb(200,900)*gu;WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000)
for a,b in((0,DP[0]+.2),(AR[2]-.5,DP[2]+.4)):bed(NITE,a,b,2.2,.1);bed(CITY,a,b,.5,.1)
bed(CITY,AR[1]-.5,DP[1]+.4,.6);bed(CITY,at('6g'),D,.6,.1);bed(RAIN,AR[3]-.5,DP[3]+.4,.14);bed(WIND,AR[5]-.5,DP[5]+.5,1.5);bed(WIND,at('5c',2),DP[5]+.5,1.6,.3);bed(NITE,AR[6]-.5,at('6g')-.05,1.3);bed(WIND,AR[4]-.5,at('4b',4),.35)
for k in range(6):bed(WIND,DP[k],AR[k+1],1.1,.2)
for a,b in((AR[1]-.3,DP[1]),(AR[4]-.3,at('4b',2)),(at('6g'),D-.3)):
    for _ in range(7):put(A,chirp(r.uniform(2300,3600),int(r.integers(2,5))),r.uniform(a,b),.22,r.uniform(-.8,.8))
# ---- flights
def sweep(d,up):
    t=T(d);x=nz(d);o=np.zeros_like(x);n=12;L=len(x)//n
    for i in range(n):
        k=(i+.5)/n;k=k if up else 1-k;s=bp(x,200+900*k,1200+5200*k);w=np.clip(1-np.abs(t*n/d-(i+.5)),0,1);o+=s*w
    return o*np.sin(np.pi*t/d)**1.2
for k in range(1,6):g_=AR[k+1]-DP[k];put(X,sweep(min(1.3,g_*.45),True),DP[k]+.02,.8,-.2);put(X,sweep(min(1.3,g_*.45),False),AR[k+1]-min(1.3,g_*.45),.85,.2);put(X,thud(52),AR[k+1]+.02,.5);put(X,ding(84+2*k),DP[k]+.75,.45);put(X,brass((45,52,57,64),.5),at('L%d'%(k+1),0),.24)
put(X,sweep(1.3,True),DP[0]-.05,.95);put(X,sweep(1.4,False),AR[1]-1.45,.85);put(X,brass((45,52,57,64),.5),at('L1',0),.24)
for i,o in enumerate((.28,.44,.58)):put(X,brass((57+i*3,64+i*3,69+i*3),.3),DP[0]+o,.34);put(X,thud(70),DP[0]+o,.5)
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
def honk(d=.42,a=300):t=T(d);p=2*np.pi*np.cumsum(a*(1+.28*np.sin(np.pi*np.minimum(1,t/d*1.3)))*(1+.03*np.sign(np.sin(2*np.pi*31*t))))/SR;return np.tanh(2.2*bp(np.sign(np.sin(p))+.7*np.sign(np.sin(p*.5)),420,2300))*np.minimum(1,t*60)*np.minimum(1,(d-t)*14)*.75
def quack(t,g=1,p=0):put(X,honk(.30,330),t,g,p);put(X,honk(.38,290),t+.27,g,p)
def siren(d,wob=3.2):t=T(d);p=2*np.pi*np.cumsum(820+330*np.sin(2*np.pi*wob*t))/SR;return lp(np.sin(p)+.3*np.sin(3*p),3000)*np.minimum(1,t*8)*np.minimum(1,(d-t)*5)*.28
def skid(d=.5):t=T(d);return(bp(nz(d),900,2600)*.4+np.sin(2*np.pi*np.cumsum(1150-260*t/d+50*np.sin(2*np.pi*47*t))/SR)*.28)*np.minimum(1,t*30)*np.minimum(1,(d-t)*7)
def alarm(d):t=T(d);return lp(np.sign(np.sin(2*np.pi*np.where(np.floor(t*5)%2,1050,820)*t)),2600)*np.minimum(1,t*20)*np.minimum(1,(d-t)*6)*.14
def gasp():t=T(.4);return bp(nz(.4),900,4200)*(t/.4)**1.5*.8
def chop(d):t=T(d);return lp(nz(d),900)*(.5+.5*np.sign(np.sin(2*np.pi*13*t)))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)*.9+np.sin(2*np.pi*52*t)*(.5+.5*np.sin(2*np.pi*13*t))*.3*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def steps(a,b,n,g=.35):
    for i in range(n):put(X,click(),a+(b-a)*i/n,g)
def cashreg(t,g=.6):put(X,click(),t,1);put(X,ding(93),t+.06,g);put(X,ding(98),t+.13,g)
def laugh(d):return crowd(d)*(.55+.45*np.sign(np.sin(2*np.pi*5.5*T(d))))[:int(d*SR)]*1.5
def drive(a):
    put(X,skid(.45),a-.05,.7,-.5);put(X,engine(1.5,85),a,1.5)
    for i in range(9):put(X,thud(120),a+.24+i*.1,.8,(i-4)*.18);put(X,boing(260+i*22)[:int(.16*SR)],a+.25+i*.1,.3,(i-4)*.18)
    put(X,bigboom(1.1,55),a+1.28,.9,.5);put(X,crash(),a+1.28,.8,.5)
# hook
put(X,alarm(at('h2')-.05),0,1.0);hop(.02,.4,150);hop(at('h1',1)+.1,.45,170);put(X,thud(70),at('h1',1)+.7,.6);quack(at('h1',3)-.03,1.0);cashreg(at('h1',4));put(X,bigboom(1.6,46),at('h1',3),.8);put(X,brass((45,52,57,61),.9),at('h1',4),.38)
for i in range(16):put(X,click(),at('h2')+i*.085,.35,r.uniform(-.6,.6))
put(X,honk(.75,270),at('h2',5),1.7);put(X,bigboom(1.2,60),at('h2',5),.6);put(X,gasp(),at('h2',7)-.05,1.0);put(X,yell(.5,520),at('h2',7),.5,-.4);put(X,yell(.45,430),at('h2',7)+.06,.5,.4)
for i in range(4):put(X,thud(85-i*8),at('h2',8)+.28+i*.06,.9,(i-1.5)*.4)
put(X,boing(95),at('h3',2)+.1,.3);put(X,brass((45,51,57,63),1.1),at('h3',4)-.02,.5);put(X,bigboom(1.8,38),at('h3',4)-.02,.9)
# 1. cadet
put(X,engine(.9,48),at('1a')-.1,.5);put(X,ding(86),at('1a',1),.3);drive(E['TA']);put(X,whoosh(.3),at('1a',8)-.25,.8);put(X,thud(190),at('1a',8),1.0);put(X,boing(210),at('1a',8),.8)
for i in range(5):put(X,ding(90+i%3*4),at('1a',8)+.15+i*.12,.2)
put(X,brass((57,61,64,69),.5),at('1b',4)+.1,.45);put(X,laugh(1.1),at('1b',5),.9);put(X,boing(85),at('1b',8),.55);put(X,brass((52,),.2),at('1b',8)+.35,.3);put(X,brass((46,),.5),at('1b',8)+.58,.3)
# 2. patrol
put(X,siren(at('2a',5)-at('2a')+.2),at('2a')-.1,.8);put(X,whoosh(.8,300,4000),at('2a')-.05,1.3,-.5);put(X,skid(.55),at('2a',1),1.0);put(X,skid(.5),at('2a',2),.7,-.6);steps(at('2a',3),at('2a',3)+.7,5)
t=T(.75);put(X,np.sin(2*np.pi*(150+90*t)*t)*.3*np.minimum(1,t*20)*np.minimum(1,(.75-t)*12)+lp(nz(.75),800)*.1,at('2a',5)+.03,.8);put(X,gasp(),at('2a',6),.8);quack(at('2a',7)-.02,1.5)
for i in range(7):put(X,bp(nz(.07),2500,7000)*np.sin(np.pi*T(.07)/.07),at('2b',0)+i*.1,.5)
put(X,smack(),at('2b',4)-.02,1.9);put(X,thud(110),at('2b',4)-.02,1.1);put(X,laugh(.9),at('2b',4)+.25,.6)
put(X,skid(.6),at('2c',2)+.02,1.1,-.5);put(X,engine(1.9,92),at('2c',2)+.05,1.3);put(X,siren(DP[2]-at('2c',2)+.3,2.8),at('2c',2)+.1,1.0);quack(at('2c',3),1.1);put(X,whoosh(.9,300,5000),at('2c',5),1.1,.5);put(X,brass((57,56,55),.3),at('2c',6)+.1,.25)
# 3. detective
put(X,pizz(57,.6),at('3a',0),.5);put(X,pizz(60,.6),at('3a',1),.5)
for n,i in((4,69),(5,67),(6,64)):put(X,bell(i,1.2),at('3a',n),.5);put(X,whoosh(.3,500,5000),at('3a',n)-.1,.6);steps(at('3a',n)+.1,at('3a',n)+.45,3)
put(X,brass((45,51),.5),at('3b',3)-.05,.3);put(X,bigboom(1.4,44),at('3b',5)-.02,.9);put(X,brass((45,51,57,60),.8),at('3b',5),.4)
put(X,whoosh(.4),at('3c',1),.6)
for i in range(7):put(X,bp(nz(.09),1200,5200)*np.exp(-T(.09)*34),at('3c',4)+i*.15,1.2,(-1)**i*.2);put(X,thud(140),at('3c',4)+i*.15,.25)
quack(at('3c',6)+.4,1.2)
# 4. sergeant
for o in(0,.9):put(X,snore(.85),at('4a',4)+o,1.4,-.3)
put(X,boing(150),at('4a',7),.4);put(X,brass((57,53),.25),at('4a',10)+.0,.3);put(X,brass((50,45),.6),at('4a',10)+.26,.3)
steps(at('4b',0),at('4b',1),3,.6);put(X,yell(.5,420),at('4b',1)-.05,.8);put(X,whoosh(.4,300,5000),at('4b',1),1.1);put(X,bigboom(2.0,42),E['TD'],1.7);put(X,crash(),E['TD'],1.1);put(X,thud(60),E['TD']+.2,1.4)
put(X,gasp(),at('4c',0)-.05,1.4)
for i in range(5):put(X,chirp(3900,1),at('4c',0)+.25+i*.14,.18)
put(X,crowd(DP[4]-at('4c',2)+.4),at('4c',2),2.3);put(X,toot(.7,392),at('4c',2),.6,.3)
for i,n in enumerate((69,73,76,81)):put(X,brass((n-12,n),.28),at('4c',2)+i*.13,.35)
for i in range(6):put(X,shot()*.5,at('4c',2)+.1+i*.13,.5,r.uniform(-.7,.7))
quack(at('4c',3),.9,.3)
# 5. captain
put(X,brass((57,61,64,69),.7),at('5a',4),.4);put(X,chop(at('5b',0)-at('5a',5)+.1),at('5a',5)-.06,2.0);put(X,chop(1.9),at('5b',5),.9);put(X,yell(.9,560),at('5a',5)+.15,.7);put(X,yell(1.0,640),at('5a',8),1.1)
t=T(1.6);put(X,np.sin(2*np.pi*np.cumsum(700+380*np.sin(2*np.pi*1.3*t))/SR)*.14*np.minimum(1,t*5)*np.minimum(1,(1.6-t)*4),at('5a',6),.7)
quack(at('5b',2),1.1);put(X,whoosh(.8,300,5000),at('5b',6),1.4);put(X,yell(.7,430),at('5b',6)+.05,.9);put(X,bigboom(1.3,48),E['TL'],1.4);put(X,thud(60),E['TL'],1.2)
quack(at('5c',0)+.15,1.1);put(X,boing(200),at('5c',0)+.1,.4);put(X,whoosh(.6,300,5000),at('5c',2)+.05,1.2);put(X,yell(.5,450),at('5c',2)+.1,.7)
tt1=at('5c',1);
while tt1<DP[5]+.2:put(X,lp(nz(.09),1400)*np.sin(np.pi*T(.09)/.09),tt1,.7,.4);tt1+=.13
put(X,brass((57,),.2),at('5c',5),.25);put(X,brass((52,),.45),at('5c',6),.25);t=T(1.3);put(X,np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*1.1))/SR)*.3*np.minimum(1,t*6)*np.minimum(1,(1.3-t)*5),at('5c',6)+.33,.9);put(X,yell(1.0,620)*np.exp(-T(1.0)*2.2),at('5c',6)+.33,1.1);quack(at('5c',6)+.2,.8,.4)
# 6. chief
t=T(.9);put(X,lp(np.sign(np.sin(2*np.pi*np.cumsum(95+55*t+18*np.sin(2*np.pi*7*t))/SR)),1100)*np.sin(np.pi*t/.9)*.35,at('6a',3),.9);put(X,bell(57,2.5),at('6a',3)+.2,.6);put(X,brass((45,51,57),1.0),at('6a',4),.3)
for i in range(4):put(X,thud(75),at('6a',4)+i*.22,.45);put(X,click(),at('6a',4)+i*.22,.4)
put(X,brass((45,51,57,63),.8),at('6a',6),.35)
for i,n in enumerate((1,2,3,5)):put(X,thud(65),at('6b',n if n>1 else 0)+(.12 if n==1 else -.05),1.1);cashreg(at('6b',n if n>1 else 0)+.2,.5)
put(X,bp(nz(.9),1500,6000)*np.sin(np.pi*T(.9)/.9)**2*.5,at('6b',7),1.0);put(X,bell(69,2.0),at('6b',10),.4);put(X,bell(75,2.4),at('6b',12),.4)
for i in range(3):put(X,thud(48),at('6x',0)+i*.62,.9);put(X,thud(48),at('6x',0)+i*.62+.17,.6)
t=T(.75);put(X,np.sin(2*np.pi*np.cumsum(600-430*(t/.75)**.6)/SR)*.3*np.minimum(1,t*20),at('6x',5)-.02,.8);put(X,bigboom(1.5,50),at('6x',6)+.02,1.5);put(X,thud(200),at('6x',6)+.02,1.0);put(X,ding(67),at('6x',6)+.03,.6)
put(X,brass((57,61,64,69),.35),at('6c',2),.35);put(X,brass((57,62,66,69,74),.8),at('6c',2)+.3,.35)
for i,(n,o)in enumerate(((76,0),(74,.45),(72,.9),(69,1.4),(67,2.1),(69,2.6),(72,3.1),(76,3.7),(81,4.3))):put(X,bell(n,1.9),at('6d')+o*(at('6e')-at('6d'))/5.0,.42,(i%3-1)*.3)
put(X,whoosh(.3),at('6e',3)-.25,.8);put(X,thud(120),at('6e',3)+.03,.8);put(X,brass((57,61,64,69,73),1.0),at('6e',3),.5);quack(at('6e',3)+.3,1.1,-.3);put(X,crowd(1.0),at('6e',3),1.6)
for i,n in enumerate((69,73,76,81,85)):put(X,bell(n,1.4),at('6e',3)+.1+i*.09,.35)
for i,n in enumerate((81,76,73,69)):put(X,bell(n+12,.8),at('6f',0)+i*.07,.25)
put(X,brass((57,64,69,73),.9),at('6f',3),.45);quack(at('6f',5)+.05,1.3);put(X,smack(),at('6f',0)+.15,.5)
put(X,engine(.9,46),at('6g')-.05,.5);drive(E['TG']);put(X,laugh(1.0),at('6g',5)+.2,1.0);put(X,brass((57,61,64,69),.5),D-.95,.45);put(X,thud(60),D-.95,.9)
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
