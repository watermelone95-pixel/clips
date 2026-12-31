import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;TM=json.load(open('timing.json'));D=json.load(open('ev.json'))['DUR'];N=int(D*SR);r=np.random.default_rng(4)
S={s['id']:s for s in TM};at=lambda i,w=None:S[i]['t0'] if w is None else S[i]['words'][w][1]
mm=lambda n:np.lib.format.open_memmap('/tmp/ny_%s.npy'%n,'w+','f4',(N+SR*3,2))
M=mm('M');X=mm('X');A=mm('A')
def put(B,x,t,g=1,p=0):
    i=int(t*SR);x=np.asarray(x)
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


from functools import lru_cache
def wt(i,w,n=0):
    k=0
    for a in S[i]['words']:
        if w.lower() in a[0].lower():
            if k==n:return a[1]
            k+=1
    raise SystemExit('no word %s %s'%(i,w))
end=lambda i:S[i]['t1']
EV=json.load(open('ev.json'));AR,DP=EV['AR'],EV['DP'];tS,tB,pf,ZA=EV['tS'],EV['tB'],EV['pf'],EV['ZA']
C=lambda fn:lru_cache(None)(fn)
pizz,tuba,clar,brass=map(C,(pizz,tuba,clar,brass))
@C
def bell(m,d=1.1):t=T(d);return(np.sin(2*np.pi*f(m)*t+1.6*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7))*np.exp(-t*4.2))*.4
@C
def pad(n,d,o=0):t=T(d);return lp(sum(np.sin(2*np.pi*f(m+o)*t*(1+k*.003)+k)+.4*np.sin(4*np.pi*f(m+o)*t) for m in n for k in(-1,1)),1500)*np.minimum(1,t*2)*np.minimum(1,(d-t)*3)*.06
@C
def organ(m,d=.25):t=T(d);return sum(a*np.sin(2*np.pi*f(m)*k*t) for k,a in((1,.5),(2,.35),(3,.2),(4,.12)))*np.minimum(1,t*80)*np.minimum(1,(d-t)*30)*(1+.2*np.sin(2*np.pi*6.5*t))*.6
@C
def pluck(m,d=.5):
    n=int(SR/f(m));y=np.random.default_rng(m).standard_normal(n);o=np.zeros(int(d*SR))
    for i in range(0,len(o),n):o[i:i+n]=y[:len(o)-i];y=.996*.5*(y+np.roll(y,1))
    return lp(o,4500)*.35
@C
def marim(m,d=.5):t=T(d);return(np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*3.9*t)*np.exp(-t*22))*np.exp(-t*8)*.55
def clap(g=1):
    y=np.zeros(int(.2*SR));
    for d in(0,.011,.023):j=int(d*SR);z=bp(nz(.12),900,3200)*np.exp(-T(.12)*45);y[j:j+len(z)]+=z
    return y*g
def honk(p=1.0,d=.62):
    t=T(d);f0=(255+70*np.exp(-((t-.10)/.07)**2)-60*np.clip((t-.32)/.3,0,1))*p;ph=2*np.pi*np.cumsum(f0)/SR
    s=sum(np.sin(ph*k+.3*k)/k**.55 for k in range(1,22));s=s*(1+.55*np.sin(2*np.pi*47*t));y=bp(s,650,1300)*1.5+bp(s,1900,2900)*.9+lp(s,500)*.25+bp(nz(d),900,3000)*.25
    e=np.minimum(1,t*70)*np.minimum(1,(d-t)*14)*(1-.55*np.exp(-((t-.27)/.03)**2));y=np.tanh(y*e*.55);return y/np.abs(y).max()*.9
def fw(g=1):
    t=T(1.8);b=np.sin(2*np.pi*(46*t+5*(1-np.exp(-t*16))))*np.exp(-t*5)+lp(nz(1.8),900)*np.exp(-t*6)*.9;c=hp(nz(1.8),3500)*(r.random(len(t))>.985)*np.exp(-((t-.55)/.45)**2)*2.2;return(b+c)*g
def rise(d=.8):t=T(d);return np.sin(2*np.pi*np.cumsum(700+1500*(t/d)**1.5)/SR)*np.sin(np.pi*t/d)*.16+bp(nz(d),2500,7000)*np.sin(np.pi*t/d)*.12
def applause(d,n=60):
    y=np.zeros(int(d*SR)+SR)
    for q in np.sort(r.uniform(0,d,int(n*d))):z=bp(nz(.05),700,3000)*np.exp(-T(.05)*90)*r.uniform(.2,1);j=int(q*SR);y[j:j+len(z)]+=z
    y=y[:int(d*SR)];t=np.arange(len(y))/SR;return y*np.minimum(1,t*4)*np.minimum(1,(d-t)*2)*.5
def cheer(d):t=T(d);e=np.minimum(1,t*5)*np.minimum(1,(d-t)*1.2);return(bp(nz(d),500,1500)*.5+bp(nz(d),1500,3200)*.22)*e*(1+.25*np.sin(2*np.pi*3.1*t))+crowd(d)*1.8
def sweep(d,up):
    t=T(d);x=nz(d);o=np.zeros_like(x);n=12
    for i in range(n):
        k=(i+.5)/n;k=k if up else 1-k;o+=bp(x,200+900*k,1200+5200*k)*np.clip(1-np.abs(t*n/d-(i+.5)),0,1)
    return o*np.sin(np.pi*t/d)**1.2
def chirp(f0,n=3):
    o=[]
    for i in range(n):t=T(.075);o+=[np.sin(2*np.pi*(f0+900*np.sin(np.pi*t/.075)+i*140)*t)*np.sin(np.pi*t/.075)**2,np.zeros(int(.045*SR))]
    return np.concatenate(o)
def cluck(p=1):t=T(.13);return np.sin(2*np.pi*np.cumsum((520+500*np.sin(np.pi*t/.13))*p)/SR)*np.sin(np.pi*t/.13)*(1+.6*np.sin(2*np.pi*60*t))*.4
def pop(p=1):t=T(.11);return np.sin(2*np.pi*np.cumsum(420*p+900*p*t/.11)/SR)*np.exp(-t*32)*.6
def tick(q=2100):t=T(.04);return np.sin(2*np.pi*q*t)*np.exp(-t*140)*.7
def slam():t=T(1.6);return thud(55).tolist() and (np.pad(thud(55),(0,len(t)-int(.4*SR)))+sum(np.sin(2*np.pi*q*t)*np.exp(-t*(3+q/400))*.13 for q in(211,347,523,812,1240)))
def sad(b=62):return np.concatenate([brass((n,n-12),.32 if i<3 else .9)*.9 for i,n in enumerate((b,b-1,b-2,b-3))])
def splash():t=T(1.7);return(lp(nz(1.7),2600)*np.exp(-t*3.4)+hp(nz(1.7),2500)*np.exp(-((t-.25)/.3)**2)*.35)*np.minimum(1,t*90)
# ---- where the music shuts up so the joke lands
cut=[(wt('1b','Not')-.15,AR[1]+0 if 0 else end('1b')),(wt('1f','And')+.05,at('1g',0)+.9),(at('1j',0)-.05,end('1j')-.05),(wt('2b','two')-.1,end('2b')-.05),(wt('2e','Then')-.05,end('2e')-.05),(at('2h',0)-.2,end('2h')+.0),
(at('3d',0)-.1,end('3d')),(at('3h',0),end('3H')),(wt('4a','But')-0,wt('4a','But')+.01),(at('4f',5),at('4h',0)-.2),(wt('4h','cat',0)-.1,end('4h')),(wt('4m','is')+.1,at('4n',0)-.05),(wt('5e','alone')-.65,end('5e')),(wt('5h','floor')-.8,end('5h')),(wt('5j','She')-.05,end('5k')),
(at('6f',0)-.1,end('6f')),(at('6k',0)-.1,end('6m')),(at('7e',0)-.05,end('7h')),(at('7k',0)-.2,DP[7]+1.0),(at('8d',0)-.1,end('8d')),(at('8h',0)-1.6,wt('8i','again')-.1),(at('8j',0)-.2,at('8k',0)+.6),
(wt('9c','I',1 if 0 else 0) if 0 else wt('9c','need')-.1,end('9c')),(at('9f',0)-.2,end('9g')),(at('9i',0)-.1,at('9j',2)),(at('9k',0)-.1,DP[9]+.4),(at('10d',0)-.1,at('10e',0)),(wt('10e','It\'s',2)-.5,end('10e')-.1),(at('10g',0)-.1,wt('10g','locked')+0),(at('10H',0)-.4,end('10H')+.1),(wt('10k','closes')-.25,DP[10]+.4),
(at('11c',0)-.1,end('11d')),(at('11i',0)-.3,end('11m')),(at('12g',0)-.2,at('12i',0)),(at('12m',0)-.1,end('12m')),(at('12p',0)-.15,end('12p')),(at('12H',0)-.3,at('12r',0)),(end('12t')-.0,end('12t')+.01),(wt('12x','nice')-.35,end('12x')),(at('ZH',0)-.25,D+9)]
cut=[c for c in cut if c[1]-c[0]>.05]
isin=lambda t:any(p<=t<q for p,q in cut)
# ---- twelve months of music: chords, a tune, and its own band. every month is its own little song
MJ=[(48,(60,64,67)),(43,(59,62,67)),(45,(57,60,64)),(41,(57,60,65))];MN=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))];SP=[(45,(57,60,64)),(46,(58,62,65)),(45,(57,60,64)),(40,(56,59,64))]
TA=[[(0,76),(.75,79),(1.5,76),(2.5,72)],[(0,74),(.75,79),(1.5,74),(3,71)],[(0,72),(.75,76),(1.5,81),(2.5,79)],[(0,77),(1,76),(2,74),(3,72)]]
TB=[[(0,76),(.75,72),(1.5,69),(2.5,72)],[(0,77),(.75,72),(1.5,69),(3,72)],[(0,79),(.75,76),(1.5,72),(2.5,76)],[(0,74),(.75,71),(1.5,67),(3,71)]]
TC=[[(0,69),(1,72),(1.5,76),(2.5,75)],[(0,74),(1,70),(2,77),(3,74)],[(0,76),(.5,75),(1,76),(2.5,72)],[(0,71),(1,68),(2,64),(3,68)]]
#        chords tune lead    bpm transpose drums bass   chop
BAND={0:(MN,TB,'brass',104,0,1,'tuba','pizz'),1:(MJ,TA,'bell',108,0,1,'pizz','pizz'),2:(MN,TB,'clar',84,-2,0,'tuba','pizz'),3:(MN,TB,'pizz',124,2,1,'tuba','pizz'),4:(MJ,TC[:0] or TA,'clar',100,-3,0,'pizz','marim'),5:(MJ,TA,'organ',112,-5,2,'tuba','organ'),
6:(MJ,TB and TA,'marim',118,2,3,'pizz','pluck'),7:(MJ,TA,'brass',120,-2,4,'tuba','pizz'),8:(MJ,TA,'marim',92,5,3,'pizz','marim'),9:(MJ,TA,'pluck',100,-5,0,'pizz','pluck'),10:(SP,TC,'bell',92,0,0,'tuba','pizz'),11:(MJ,TA,'clar',96,-7,0,'pizz','pluck'),12:(MN,TB,'brass',126,0,2,'tuba','pizz'),13:(MJ,TA,'brass',116,0,2,'tuba','pizz')}
INS={'bell':(bell,1.1,.24),'brass':(lambda m,d:brass((m-12,m),.34),.34,.17),'clar':(lambda m,d:clar(m-12,.3),.3,.26),'pizz':(pizz,.4,.34),'organ':(organ,.28,.17),'marim':(marim,.5,.30),'pluck':(pluck,.6,.34)}
SEG=[(0,3.35,12),(3.35,DP[0]+1.2,0)]
for k in range(1,13):SEG.append((DP[k-1]+1.2,(DP[k]+1.2) if k<12 else end('12t')-1.2,k))
SEG+=[(end('12t')-1.2,DP[12]+1.2,13),(DP[12]+1.2,D-2,1)]
for a,b,k in SEG:
    CH,TU,ld,bpm,tr,dr,ba,co=BAND[k];B=60/bpm;n=0;t0=a
    while t0<b-.1:
        root,c=CH[n%4];land=AR[k] if 2<=k<=12 and a>13 else a
        full=t0>=land-.4;ph=(n//4)%4;hot=k==12 and t0>=at('12i',0)
        if not isin(t0+.01):put(M,pad(c,round(4*B+.2,3),tr),t0,.55 if not full or k in(8,10,11) else .36)
        for q in range(16):
            t=t0+q*B/4+(B/12 if k in(5,) and q%4==2 else 0)
            if t>=b or isin(t):continue
            if dr and full:
                if dr==4:
                    if q%4==0:put(M,kick(),t,.26)
                    if q in(4,6,7,12,14,15):put(M,snare(),t,.15 if q%4 else .24)
                else:
                    if q%4==0:put(M,kick(),t,.36 if hot else .26)
                    if q%8==4:put(M,clap() if k in(5,6,8) else snare(),t,.22)
                    if q%2==0:put(M,shaker() if dr==3 else hat(),t,.20,.3)
                    if hot and q%2:put(M,hat(),t,.12,-.3)
            elif full and q%4==2 and k!=10:put(M,shaker(),t,.10,.3)
            if q in((0,6,8,14) if k in(5,7) else (0,3,6,10)):put(M,(tuba if ba=='tuba' else pizz)(root-12+tr+(7 if q in(6,14) and k in(5,7) else 0),.32),t,.5)
            if full and (q%4==2 or (k in(6,9) and q%2==1 and ph%2)):
                fn,d,g=INS[co]
                for j,m in enumerate(c):
                    if k in(9,11) and (q//2)%3!=j:continue
                    put(M,fn(m+tr,.3),t,g*.5,(j-1)*.4)
        if full and ph!=3:
            fn,d,g=INS[ld]
            for o,m in TU[n%4]:
                t=t0+o*B
                if t>=b or isin(t):continue
                if ph==2 and o==0:m=m+(5 if CH is MJ else 3)-(5 if CH is MJ else 3)
                put(M,fn(m+tr,d),t,g,-.2)
                if ph==1 or hot or k==13:put(M,bell(m+12+tr),t,.12,.3)
        t0+=4*B;n+=1
# ---- places
tt=np.arange(20*SR)/SR;n0=r.standard_normal((20*SR,2))
def fxb(a,b):
    y=np.stack([sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),n0[:,q]) for q in(0,1)],1);w=np.linspace(0,1,SR)[:,None];z=y[:-SR].copy();z[:SR]=y[:SR]*w+y[-SR:]*(1-w);return z
def bed(x,a,b,g,fi=.6):
    a=max(0,a);b=min(D,b);i,j=int(a*SR),int(b*SR);t=np.arange(j-i)/SR;e=np.clip(np.minimum(t/fi,(b-a-t)/fi),0,1);A[i:j]+=(x[np.arange(i,j)%len(x)]*e[:,None]*g).astype('f4')
gu=(.6+.4*np.sin(2*np.pi*tt[:19*SR]/9.5+1)*np.sin(2*np.pi*tt[:19*SR]/19))[:,None]
WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000);HISS=fxb(300,1100);SEA=fxb(300,2600)*(.25+.75*np.clip(np.sin(2*np.pi*tt[:19*SR]/6.333),0,1)**1.5)[:,None]
seg=lambda k:(AR[k]-.7,DP[k]+.9)
def scat(k,fn,rate,g,a=None,b=None):
    a0,b0=seg(k);a=a or a0;b=b or b0
    for _ in range(int((b-a)*rate)):put(A,fn(),r.uniform(a,b),g*r.uniform(.4,1),r.uniform(-.8,.8))
BL=crowd(9)
def murmur(a,b,g):
    q=a
    while q<b-.5:put(X,BL[:int(min(9,b-q+.5)*SR)]*1.0,q,g,r.uniform(-.3,.3));q+=7.5

bed(HISS,*seg(1),.08);murmur(AR[1],DP[1],.35);scat(1,lambda:thud(90)*.5,.7,.5)
bed(WIND,*seg(2),.45)
bed(RAIN,*seg(3),.22);bed(HISS,*seg(3),.14);scat(3,click,6,.18)
bed(HISS,*seg(4),.07);t=T(min(30,DP[4]-AR[4]));put(A,(np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t))*.05*np.minimum(1,t*2)*np.minimum(1,(t[-1]-t)),AR[4]-.2,.5)
bed(HISS,*seg(5),.18);scat(5,lambda:tick(3200),1.6,.35);murmur(AR[5],wt('5e','six')-.3,.3)
bed(SEA,*seg(6),.9);scat(6,lambda:chirp(r.uniform(1500,2100),2),.25,.14);murmur(AR[6],DP[6],.35)
bed(HISS,*seg(7),.05);scat(7,lambda:chirp(4300,2),.8,.05);murmur(AR[7],at('7e',0),.5)
bed(SEA,*seg(8),.22);scat(8,lambda:chirp(r.uniform(2300,3600),3),.35,.12);murmur(AR[8],at('8h',0)-1.4,.3)
bed(WIND,*seg(9),.4);scat(9,lambda:chirp(r.uniform(2300,3600),int(r.integers(2,5))),.45,.14)
bed(WIND,*seg(10),1.5);bed(HISS,*seg(11),.10);scat(11,lambda:tick(3000),1.2,.3,AR[11],at('11d',0));scat(11,click,5,.10);murmur(AR[11],at('11c',0)+4,.4)
bed(WIND,*seg(12),.35);murmur(AR[12],at('12h',0),.8);murmur(at('12i',0),end('12l'),1.2);murmur(end('12t'),DP[12]+.5,.7);bed(WIND,0,DP[0]+1,.45);murmur(0,DP[0],.8)
# ---- flights over the pyramid
put(X,sweep(1.9,True),2.6 if 0 else DP[0]+.1,.8)
for k in range(1,13):
    if k>1:put(X,sweep(1.7,True),DP[k-1]+.1,.75,-.2)
    put(X,sweep(1.7,False),AR[k]-1.75,.85,.2);put(X,thud(52),AR[k]+.02,.45);put(X,ding(80+k),at('L%d'%k,0)-.35,.5);put(X,brass((45,52,57,64),.5),at('L%d'%k,0)-.25,.14)
for i in range(12):put(X,ding(72+i),wt('h5','Twelve',1)+i*.09,.28,(i-5.5)*.12)
put(X,sweep(1.7,True),DP[12]+.1,.75);put(X,sweep(1.5,False),ZA-1.5,.8);put(X,thud(52),ZA,.4)
# ---- numbers and words popping on
for p in json.load(open('pops.json')):
    q,w,txt=p[:3];q=at(q,w)
    if 'HONK' in txt:continue
    dg=''.join(c for c in txt if c.isdigit())
    if dg and txt.strip('!').isdigit():put(X,ding(74+int(int(dg)*.2)),q,.30);put(X,thud(85),q+.04,.18)
    else:put(X,pop(1+.1*r.uniform(-1,1)),q,.55)
# ---- Gary
for i,g in(('3H',1.15),('10H',1.1),('12H',1.45),('ZH',1.25)):put(X,honk(),at(i,0),g)
put(X,honk(1.08,.4),wt('h2','standing'),.55);put(X,honk(1.1,.35),at('3g',2)+.3,.35,.5);put(X,honk(1.15,.35),at('3g',5),.3,-.5);put(X,honk(1.05,.45),wt('10e','ghost'),.7);put(X,honk(1.05,.4),wt('10g','gate')-.0 if 0 else wt('10g','slams')+1.0,.45);put(X,honk(),at('10i',0)-.05,.45);put(X,honk(),at('10i',1)-.05,.45);put(X,honk(1,.5),at('12r',0)+.1,.35);put(X,honk(1,.5),at('12t',0)+.9,.5)
hb=lambda t:(put(X,thud(48),t,.8),put(X,thud(44),t+.17,.55))
for i in range(6):hb(7.4+i*.86)
# ---- jokes
put(X,tick(),.3,.5);[put(X,tick(1900+300*(i%2)),i*.5,.35) for i in range(14)]
for i,n in enumerate((60,64,67,72,76)):put(X,ding(n+12),at('1a',0)+i*.07,.35,(i-2)*.2)
put(X,applause(2.0),at('1b',0),1.1);put(X,crowd(1.2),wt('1b','laughs'),1.2)
put(X,thud(60),wt('1f','kisses'),1.0);put(X,boing(140),wt('1f','kisses')+.1,.4);[put(X,thud(46),at('1h',0)+i*.42,.8) for i in range(5)]
[put(X,ding(m),wt('1l','buy',i),.35) for i,m in enumerate((84,86,88))]
put(X,thud(70),wt('2a','missed'),.5);put(X,sad(57),wt('2b','weeks')+.3,.32);put(X,pop(.8),at('2e',0),.5)
[put(X,np.sin(2*np.pi*160*T(.32))*np.sign(np.sin(2*np.pi*22*T(.32)))*.35,at('2f',2)+i*.45,.7) for i in range(2)];put(X,ding(93),wt('2f','bill'),.5);put(X,ding(98),wt('2f','bill')+.08,.4)
put(X,thud(120)*.6,wt('2i','drop'),.8);put(X,sweep(.7,True),wt('2i','rolls'),.35);put(X,brass((60,64,67),.8),wt('2l','alive'),.3)
put(X,brass((45,46,51),1.1),wt('3c','see')-.1,.35);put(X,run(6.5,9),at('3f',0),.5);put(X,run(8,11),at('3g',0),.45);[put(X,ding(80+3*i),wt('3g','lap',i),.35) for i in range(3)]
put(X,boing(260),at('3H',0)+.35,.5)
[put(X,ding(96+i%3*2),wt('4b','teeth')+i*.08,.13) for i in range(5)];put(X,brass((60,64,67,72),.4),at('4c',2),.25);put(X,ding(94),wt('4d','costs')+.6,.5)
for i in range(6):put(X,shaker()*2,at('4e',0)+1+i*.0+i*.5,.0);put(X,whoosh(.22),at('4f',0)+i*.16,.5)
for i in range(14):put(X,shaker()*2.4,wt('4f','shake')+i*.115,.6,(-1)**i*.3)
put(X,lp(nz(1.6),1800)*np.exp(-T(1.6)*3.5),pf,1.2);put(X,thud(50),pf,1.0)
[put(X,bell(72+[0,4,7,11,14,19][i%6]),wt('4i','hear')+i*.11,.30,np.sin(i)) for i in range(16)];put(X,thud(55),wt('4k','crash'),1.0);put(X,sad(62),wt('4l','backwards'),.32);put(X,boing(95),wt('4m','sand')+.35,.55)
[put(X,ding(84+i*4),wt('5b','Day',i)-.05,.35) for i in range(3)];[put(X,bell(76+m),wt('5b','singing')+i*.17,.4) for i,m in enumerate((0,3,7,12,7))]
put(X,brass((60,64,67,72),.8),wt('5c','cheat'),.3);[put(X,thud(100-i*8),t,.7) for i,t in enumerate((wt('5f','Burgers'),wt('5f','Fries'),wt('5f','Pancakes'),wt('5f','cake')-.0))]
put(X,boing(85),wt('5h','floor'),.6);put(X,thud(50),wt('5h','floor'),.7);put(X,ding(91),wt('5i','count'),.5);put(X,thud(90),wt('5l','burger'),.7);put(X,ding(88),wt('5l','balance'),.5)
put(X,boing(210),wt('6b','another'),.45);put(X,sweep(.5,True),wt('6e','turns'),.6);put(X,crash(),wt('6f','cannot')-.0,.0);[put(X,tick(1500),at('6g',i),.8) for i in range(3)];put(X,brass((64,69,73),.6),at('6g',3),.45);put(X,cheer(2.0),at('6g',3)+.1,.5)
put(X,cheer(1.6),at('6i',0),.5);put(X,sad(60),wt('6i','goodbye')+.2,.32);put(X,lp(nz(.6),2500)*np.exp(-T(.6)*9),wt('6j','face')+.2,.9);put(X,thud(60),wt('6j','face')+.2,.8);[put(X,pad((60,64,67),4.0,0),wt('6n','first')+i*.0,.8) for i in(0,)]
for i in range(5):put(X,rise(),AR[7]+i*4.1+.3,.5,(-1)**i*.6);put(X,fw(),AR[7]+i*4.1+1.0,.45,(-1)**i*.6)
[put(X,pop(1+i*.2),wt('7b','open')+i*.16,.55) for i in range(4)]
t=T(.5);put(X,(bp(nz(.5),700,4200)*np.exp(-((t-.09)/.07)**2)*2.4+lp(nz(.5),900)*np.exp(-t*12)),wt('7f','sneeze'),1.0);put(X,snare(1.6),at('7g',0),1.4);put(X,shot(),at('7g',0),1.2);put(X,sad(58),wt('7i','headband')+.3,.32)
for i in range(4):put(X,rise(),at('7j',0)+i*1.0-.5,.4,(-1)**i*.6);put(X,fw(),at('7j',0)+i*1.0+.2,.5,(-1)**i*.6)
put(X,thud(40),wt('7k','zero'),1.2)
[put(X,ding(84+i*3),wt('8b','drink')+i*.08,.25) for i in range(3)];put(X,splash(),wt('8c','pool'),.45);put(X,thud(42),wt('8d','quit'),1.0);put(X,brass((60,64,67,72),.9),wt('8e','amazing'),.25)
[put(X,tick(1300+i*70),wt('8f','climbs')+i*.17,.35) for i in range(7)];t=T(.8);put(X,np.sin(2*np.pi*np.cumsum(1100-650*t)/SR)*.3*np.sin(np.pi*t/.8),tS-.8,.6);put(X,splash(),tS,1.2);put(X,clap(2),tS,1.0);put(X,crowd(1.2)*1.2+lp(nz(1.2),700)*np.sin(np.pi*T(1.2)/1.2)*.3,wt('8h','ooh'),1.0);put(X,ding(91),wt('8i','again'),.5);put(X,brass((60,64,67,72),1.0),end('8l')-1.2,.3)
[put(X,cluck(r.uniform(.9,1.2)),at('9d',0)+i*.42+r.uniform(0,.15),.6,r.uniform(-.6,.6)) for i in range(26)];put(X,run(3,10),at('9d',2),.4);put(X,run(3,10),wt('9d','chases'),.45);put(X,honk(1.8,.3)*.6,wt('9d','chases'),.0)
[put(X,thud(75),at('9f',0)+4+i*.62,.4) for i in range(12)];put(X,brass((45,51,57),1.3),wt('9g','eighty'),.25);[put(X,ding(79),at('9i',i),.35) for i in range(5)];put(X,brass((60,64,67,72),1.0),wt('9j','fifty'),.35);put(X,brass((44,45,50),1.4),wt('9k','Gary')-.05,.4)
[put(X,pop(1.3),wt('10a','candy')+i*.09,.3) for i in range(5)];t=T(3.0);put(X,np.sin(2*np.pi*np.cumsum(330+90*np.sin(2*np.pi*.4*t)+8*np.sin(2*np.pi*6*t))/SR)*.16*np.sin(np.pi*t/3.0),at('10c',0),.8);put(X,brass((45,46,51),1.6),wt('10d','neck')-.1,.35)
t=T(.9);put(X,(np.sin(2*np.pi*np.cumsum(900+300*np.sin(2*np.pi*9*t))/SR)*.3)*np.sin(np.pi*t/.9),wt('10f','scream'),.6);[put(X,pop(r.uniform(.9,1.6)),wt('10f','candy')+i*.05,.35,r.uniform(-.7,.7)) for i in range(12)];[put(X,cluck(.7),wt('10f','eats')+i*.13,.5) for i in range(8)]
put(X,slam(),wt('10g','slams'),1.2);[put(X,thud(80),at('10h',0)+3+i*.7,.35) for i in range(8)];put(X,brass((60,64,67,72),1.0),at('10j',0),.4);t=T(1.4);cr=np.sin(2*np.pi*np.cumsum(260+120*np.sin(2*np.pi*1.1*t)+30*np.sign(np.sin(2*np.pi*23*t)))/SR);put(X,bp(np.sign(cr),500,2500)*np.sin(np.pi*t/1.4)*.3,wt('10k','opens'),.6);put(X,bp(np.sign(cr),500,2500)*np.sin(np.pi*t/1.4)*.3,wt('10k','closes'),.6);put(X,slam(),wt('10k','closes')+1.3,.8)
put(X,ding(100),wt('11d','fork'),.6);put(X,ding(97),wt('11d','fork')+.16,.35);put(X,thud(60),at('11e',2),.6);put(X,brass((45,52,57,64),.9),at('11e',4),.3);[put(X,thud(75),q*.36+at('11g',0),.4) for q in range(int((end('11h')-at('11g',0))/.36))]
t=T(1.3);put(X,bp(np.sign(np.sin(2*np.pi*np.cumsum(90+60*t+25*np.sin(2*np.pi*7*t))/SR)),200,1400)*np.minimum(1,t)*.35,tB-1.35,.6)
put(X,thud(40),tB,1.5);put(X,shot(),tB,1.3);put(X,crash(),tB+.05,1.0);[put(X,ding(int(r.integers(86,104))),tB+.1+r.exponential(.45),.3,r.uniform(-.8,.8)) for _ in range(16)];[put(X,thud(int(r.integers(70,120))),tB+.2+r.exponential(.4),.5,r.uniform(-.8,.8)) for _ in range(8)];put(X,lp(nz(.4),1200)*np.exp(-T(.4)*12),wt('11j','potatoes'),.7);put(X,thud(42),wt('11k','One'),.7);put(X,thud(42),wt('11k','Short'),.9);put(X,brass((45,52,57),1.6),wt('11m','one'),.4)
t=T(.35);put(X,bp(nz(.35),900,4000)*np.exp(-((t-.08)/.07)**2)*1.6,wt('12a','cold'),.7);[put(X,bell(m+12),wt('12a','married')+i*.2,.4) for i,m in enumerate((67,72,71,72))];[put(X,bp(nz(.18),2500,8000)*np.exp(-T(.18)*16),wt('12a','wrapping')+i*.2,.35) for i in range(4)]
put(X,brass((45,52,57,64),1.6),wt('12c','tonight')-.1,.4);[put(X,cheer(1.3),t,.45) for t in(wt('12d','Brock'),wt('12d','waitress'),wt('12d','kid'),wt('12d','Grandma'))]
put(X,whoosh(.35),wt('12e','slip'),.9);put(X,thud(60),wt('12e','slip')+.4,.9);t=T(.75);put(X,np.tanh(3*np.sin(2*np.pi*np.cumsum(520+50*np.minimum(1,t*9)-170*np.clip((t-.45)/.3,0,1)+14*np.sin(2*np.pi*7*t))/SR))*np.minimum(1,t*40)*np.minimum(1,(.75-t)*10)*.5,wt('12f','blows')+.1,.8);put(X,thud(60),wt('12f','Sixty')-.2,.6)
[hb(at('12h',0)+i*1.05) for i in range(int((end('12h')-at('12h',0))/1.05))];[put(X,ding(79),at('12i',i),.4) for i in range(4)]
[put(X,cheer(1.0),at('12k',3+i),.5) for i in range(3)];[hb(at('12m',0)-.1+i*.8) for i in range(int((end('12n')-at('12m',0))/.8))]
for i,(q,w) in enumerate((('12n',7),('12n',8),('12n',9),('12o',0),('12o',1),('12q',0),('12q',1),('12s',0),('12s',1))):put(X,cheer(.8),at(q,w),.55+.04*i);put(X,thud(55),at(q,w),.6);put(X,tick(1500),at(q,w),.7)
put(X,sweep(1.2,True),at('12r',0)+.6,.6)
z=at('12t',0);put(X,fw(1.3),z+.55,1.0);put(X,cheer(6.5),z+.4,.8);put(X,applause(7,90),z+.8,.6)
for i,(m,dl) in enumerate(((60,0),(64,.24),(67,.48),(72,.72),(67,1.05),(72,1.3),(76,1.62))):put(X,brass((m-12,m,m+4 if m!=76 else m+3),.24 if i<6 else 1.6),z+.55+dl,.45)
for i in range(17):q=z+.9+i*1.55+r.uniform(-.3,.3);g=.6 if i<3 else .2;put(X,rise(),q-.75,g*.6,r.uniform(-.7,.7));put(X,fw(),q,g,r.uniform(-.7,.7))
put(X,ding(88),wt('12x','nice')-.25,.0);put(X,brass((60,64,67,72),.8),wt('Z2','pull'),.4)
# sudden jumps, a ticking clock on every trip round the map, and the moment he gets huge
_E=json.load(open('ev.json'))
for i,q in enumerate(_E['J']):put(X,whoosh(.28),max(0,q-.12),.55,(-1)**i*.4)
for k in range(1,12):
    for i in range(8):put(X,tick(1500 if i%2 else 1100),_E['DP'][k]+.5+i*.5,.55)
_u=at('12u',0)
for i in range(5):put(X,pop(.55+i*.12),_u+.25+i*.17,.7)
put(X,thud(38),at('12u',2),1.5);put(X,crash(),at('12u',2),.5);put(X,brass((45,52,57,64),1.2),at('12u',2),.5)
# ---- mix, a minute at a time
v,vs=sf.read('../voice.wav');v=resample_poly(v,2,1) if vs==24000 else v;V=np.zeros(N+SR*3,'f4');n=min(N,len(v));V[:n]=v[:n];del v
V=hp(V,75).astype('f4')
V*=1.15
for i,g_ in [('h3',1.25),('6m',1.3),('6n',1.15),('8e',1.15),('10i',1.15),('12f',1.2),('6f', 1.35), ('7f', 1.35), ('9j', 1.3), ('12r', 1.6)]:V[int(at(i,0)*SR):int((end(i)+.2)*SR)]*=g_
for i in('3H','10H','12H','ZH'):V[int((at(i,0)-.05)*SR):int((at(i,0)+.75)*SR)]=0
V[int(at('12u',0)*SR):int(end('12u')*SR)]*=1.35;env=lp(np.abs(V),6);duck=(1-.72*np.clip(env/.045,0,1)).astype('f4');del env
out=np.lib.format.open_memmap('/tmp/ny_out.npy','w+','f4',(N,2));L=60*SR;pk=0
def room(x,i,j):
    o=np.array(x[i:j],'f8')
    for d,g in((.031,.30),(.047,.24),(.071,.18),(.113,.12)):
        k=int(d*SR);a=max(0,i-k);o[a+k-i:]+=x[a:j-k]*g*.5
    return o
rms={}
for i in range(0,N,L):
    j=min(N,i+L);d=duck[i:j,None];parts={'V':V[i:j,None]*np.ones(2),'M':room(M,i,j)*.30*d,'X':room(X,i,j)*.42*(1-.86*(1-d)),'A':A[i:j]*.17*(1-.3*(1-d))}
    out[i:j]=sum(parts.values());print(i//L,{k:round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1) for k,q in parts.items()},flush=True)
pk=float(np.abs(out).max());print('peak',pk)
g=1.25/1.0
for i in range(0,N,L):out[i:i+L]=np.tanh(out[i:i+L]*g)/g
out[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None];sf.write('mix.wav',out/np.abs(out).max()*.92,SR,subtype='PCM_16')
# check: how far the voice sits above everything else on each line
for s in TM:
    if s['id'][-1]=='H':continue
    i,j=int(s['words'][0][1]*SR),int(s['words'][-1][2]*SR);d=duck[i:j,None];vm=lp(np.abs(V[i:j]),12)>.03;sp=lambda x:float(np.sqrt((bp(x,300,4000)[vm]**2).mean()))
    o=(np.array(M[i:j])*.42*d+np.array(X[i:j])*.57*(1-.86*(1-d))+np.array(A[i:j])*.17)[:,0];q=20*np.log10(sp(V[i:j])/(sp(o)+1e-9))
    if q<5:print(s['id'],round(q,1),end=' | ')
print()
