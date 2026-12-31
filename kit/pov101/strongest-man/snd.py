s=open('/root/.claude/skills/synced/baef2f00-8a9e-49bf-a91c-f3d7d6944a28_d0b3cd4c-267d-4473-9410-fc79d0d24ecc/pov-101-video/kit/sound.py').read()
s=s.replace('D=90.0','D=150.0')
i=s.index("EV=json.load(open('ev.json'))");j=s.index("B=60/104")
s=s[:i]+"""EV=json.load(open('ev.json'));AR,DP=EV['AR'],EV['DP'][:6];E=EV
# ---- music: one tune, each level adds a layer. 104 bpm
"""+s[j:]
s=s.replace("else t>=7.5:k=i","else t>=9.9:k=i").replace("return 6 if t<3.3 else k","return 6 if t<8.7 else 3 if t>E['BM']+3 else k")
i=s.index("cut=[");j=s.index("isin=lambda")
s=s[:i]+"cut=[(at('hook2',10),8.9),(at('d1',5)+.3,E['LD']+.15),(at('d1d',12),DP[1]+.1),(at('d2c',3),DP[2]+.1),(at('d3b',0)-.5,at('d3b',3)),(at('d3c',10),DP[3]+.3),(at('d4b',0)-.35,at('d4c',1)),(E['ST']-.6,at('d4e',1)),(at('d5b',8),E['LF']),(at('d6',12),at('d6b',2)),(E['PN']-.1,E['BM']+1.2),(at('e2',5)-.05,at('e2',7)),(at('e4',9),D)]\n"+s[j:]
i=s.index("WIND=fxb");j=s.index("def chirp")
s=s[:i]+"""WIND=fxb(140,620)*gu;RAIN=fxb(1500,9000);HISS=fxb(300,1100);RUMB=fxb(28,110)
bed(RAIN,AR[2]-.7,DP[2]+.9,.42);bed(HISS,AR[2]-.7,DP[2]+.9,.22)
for _ in range(190):put(A,click(),r.uniform(AR[2]-.3,DP[2]+.5),r.uniform(.05,.22),r.uniform(-.8,.8))
bed(WIND,AR[3]-.8,DP[3]+.8,1.1);bed(WIND,AR[4]-.8,E['tT']+.3,1.3);bed(WIND,E['tT'],E['ST'],3.2,.25);bed(HISS,E['tT'],E['ST'],1.0,.2);bed(WIND,at('d4e',1),DP[4]+1,2.0);bed(WIND,AR[5]-.6,DP[5]+.8,.5);bed(WIND,0,8.9,.8);bed(WIND,AR[6]-.6,E['PN'],1.0);bed(WIND,E['BM']+1,D,.45)
bed(RUMB,0,8.9,4.5,.3);bed(RUMB,AR[6]-1.5,E['IC']+1.5,3.2);bed(HISS,at('d3c',0),DP[3]+.5,.12)
for _ in range(70):put(A,click(),r.uniform(at('d3c',0),DP[3]),r.uniform(.1,.5),r.uniform(-.3,.3))
"""+s[j:]
i=s.index("for _ in range(16):put(A,chirp");j=s.index("# ---- flights")
s=s[:i]+"""for _ in range(26):q=r.uniform(AR[1],DP[1]) if _%2 else r.uniform(at('e1',4),D-1);put(A,chirp(r.uniform(2300,3600),int(r.integers(2,5))),q,.16,r.uniform(-.8,.8))
for a,b in((.2,3.2),(AR[6]-.3,E['SW']+.8),(E['LZ'],at('d6c',2)+.6)):put(X,crowd(b-a),a,1.3)
"""+s[j:]
s=s.replace("put(X,sweep(1.9,True),2.6,.8);put(X,sweep(1.7,False),AR[1]-1.75,.85)","put(X,sweep(1.9,True),8.6,.9);put(X,sweep(1.7,False),AR[1]-1.75,.85)").replace("ding(76+i*2),3.6+i*.16","ding(76+i*2),9.8+i*.14")
i=s.index("# ---- moments");j=s.index("# ---- mix")
s=s[:i]+"""# ---- moments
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
"""+s[j:]
s=s.replace("for k,n in enumerate((45,57,60,64,69,76)):put(M,pizz(n,1.6),D-1.35,.42,(k-2.5)*.15)","")
i=s.index("v,vs=sf.read('voice.wav')");j=s.index("def room(x)")
s=s[:i]+"duck=np.ones(N+SR*3)\nfor q in TM:\n    for w in q['words']:duck[int(max(0,w[1]-.08)*SR):int((w[2]+.12)*SR)]=.38\nduck=lp(duck,5)\n"+s[j:]
i=s.index("mx=V[:,None]*1.0+");s=s[:i]+"mx="+s[i+len("mx=V[:,None]*1.0+"):]
i=s.index("mx=np.tanh(");s=s[:i]+"sf.write('bed.wav',mx/2,SR,subtype='PCM_24');print(np.abs(mx).max(),duck.min())\n"
open('sound.py','w').write(s)
