# python3 parts/spin.sound.py  -> f_spin/out/mix.wav
import os,sys; K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(K); sys.path.insert(0,K+'/v3')
from snd import *
import re,json
M=json.loads(re.search(r'//@@META(.*)',open('parts/spin.js').read())[1]); A=M['at']; E=M['ev']; setup(60)
# ---- crowd words, from the voice kit
src=open('voice3.py').read().split("L=json.load(open(f'parts")[0]; sys.argv=['x','spin']; G={}; G['__file__']=K+'/voice3.py'; exec(src,G)
def chant(t,sp=1.05,n=14):
    o=np.zeros(round(3*SR)); r=np.random.default_rng(len(t)); vs=['you','pal','man','gran','narr']; m=0
    base={v:resample_poly(G['polish'](G['say'](t,v,sp),v),2,1) for v in vs}
    for k in range(n): b=base[vs[k%5]]; q=1+r.uniform(-.1,.12); y=np.interp(np.arange(0,len(b),q),np.arange(len(b)),b); a=int(r.uniform(0,.05)*SR); o[a:a+len(y)]+=y*r.uniform(.4,1); m=max(m,a+len(y))
    return np.tanh(norm(o[:m])*1.6)*.7
voices('f_spin',A)
put(chant('Two!'),0,-9,-.2,.25); put(chant('One!'),.47,-9,.2,.25); put(chant('Happy new year!'),1.42,-12,0,.35); put(chant('Three!'),58.05,-5,-.1,.2); put(chant('Two!'),59.0,-4,.1,.15)
# ---- crowd and city beds
def bed(x,a,db,fi=.05,fo=.05,**k): put(x*env(len(x),fi,fo),a,db,**k)
ch=crowdcheer(3.2); bed(ch[:round(2.6*SR)],0,-15,.01,.15,to='amb'); bed(crowdcheer(3.6)*.7,4.95,-23,.2,.5,to='amb'); bed(crowdcheer(2),58,-14,.3,.02,to='amb'); bed(crowdcheer(8.6),49.95,-22,.2,.8,to='amb')
for t,p,d in[(1.45,-.5,-11),(1.95,.5,-13),(2.2,0,-14),(50.6,.5,-15),(52.2,-.6,-17),(54.2,.4,-18)]: put(firework(),t,d,p,.45)
# ---- hook: launch, slow motion, rewind
put(riser(1.0),1.45,-12); put(boom(2.8),E['stop0'],-1,send=.3); put(glass(1.4),E['stop0']+.05,-13,.5); put(whoosh(.7,200,5000,.25),E['stop0']-.12,-6,[-.7,.7]); bed(lp(wind(1.8,90,500),380),2.6,-9,.1,.1); 
for k,(t,p) in enumerate([(3.0,-.4),(3.5,.5),(3.95,0)]): put(lp(hit(52,.5),500),t,-13,p,.3)
put(rewind(.7),E['rew'],-10); put(whoosh(.4,3000,400,.3),4.6,-10)
# ---- New York, 788 mph
put(riser(1.0,300,3000),6.0,-19); put(hit(90,.4),7.1,-11); put(bell(84,1.2),7.1,-20)
for k in range(9): put(step(),5.1+k*.23,-23,.2*(-1)**k,.2)
for t in(7.25,7.7,8.15,8.55): put(step(),t,-17,.1)
put(whoosh(.45),6.85,-11,[-.6,.6]); put(sip(.25),8.05,-22); put(coo(),9.8,-19,-.5); put(coo(.4),10.9,-20,-.5); bed(wind(2.7,300,1600,.4),8.9,-19,.3,.3)
# ---- brakes, a held breath, launch
put(whoosh(.5),11.35,-11,[.6,-.6]); put(hit(60,.5,.5),E['brake'],-4); put(screech(1.15),E['brake'],-9,[-.4,.4]); put(boom(1.6,38,.2),E['brake'],-6); bed(roar(1.3),12.5,-15,.1,.5)
bed(wind(1.6,200,900,.3),13.1,-15,.5,.02); put(flap(1.5,12),13.2,-22,.3); put(riser(.75),13.95,-13)
put(boom(3.2,42,1),E['stop1'],1,send=.3); put(whoosh(.9,150,6000,.2),E['stop1']-.1,-3,[-.9,.9]); put(crash(),14.95,-8,-.6); put(glass(1.6),15.05,-10,.6); put(crash(1.3),15.3,-10,.5)
# ---- flying through the city
bed(wind(9.4,350,2600,.45,1.6),14.8,-12,.05,.3,pan=[-.3,.3,-.3,.2]); bed(roar(9.4),14.8,-17,.05,.3); bed(flap(9.2,19),14.9,-23,.1,.3,pan=.25)
put(whoosh(.5),15.75,-8,[-.8,.8]); put(chant('Ahhhh!',.8,8),15.9,-17,.5,.5); put(whoosh(.4),16.65,-9,[.8,-.8]); put(rubber(200),16.95,-14,.3); put(whoosh(.5,150,2200),17.4,-7,[-.8,.6]); put(crash(.9),17.75,-13,.5,.3)
for t,f in((17.62,392),(17.98,392)): put(tone(f,.2,(1,.7,.5,.4))*env(round(.2*SR),.01,.04)+tone(f*1.26,.2,(1,.7,.5))*env(round(.2*SR),.01,.04),t,-24,.4,.2)
put(coo(.6),18.1,-16,.4); put(whoosh(.5),18.5,-9,[-.8,.8]); put(crash(.7),19.3,-15,-.6,.3)
for k in range(5): put(rubber(330+60*k),19.5+k*.17,-19,-.5+.2*k)
put(boom(2.2,40,.9),20.5,-3); put(glass(2.2,60),20.55,-7,[.8,-.5]); put(glass(1.8,40),21.3,-10,-.6); put(crash(1.4),21.0,-9,-.4); put(crash(1.2),21.75,-10,.6); put(whoosh(.5),22.3,-9,[.8,-.8]); put(crash(1),23.0,-12,.6,.2)
for t in np.arange(20.7,23.9,.37): put(whoosh(.35,400,3000),t,-15,[-.9,.9])
# ---- the ocean
n=round(7.4*SR); rr=roar(7.4)*curve(n,[(0,.15),(.28,.8),(.32,.75),(.4,1),(.8,.85),(.95,.5),(1,0)]); put(rr,24.0,-5,[-.5,.1,.2,-.1]); put(boom(3,34,.4),24.2,-6,send=.4); put(whoosh(.6),23.8,-9,[-.7,.7])
for t,p in((24.9,.4),(25.6,-.5),(26.1,.2),(26.7,-.3),(27.2,0)): put(splash(1.4),t,-9,p,.2)
put(crash(1.2),26.4,-10,.4); put(crash(1),26.9,-11,-.5)
for t in(27.7,28.3,28.9,29.5,31.1): put(splash(1.1),t,-13,float(rng.uniform(-.6,.6)))
bed(wind(4,300,1800,.4),27.3,-17,.1,.1); put(whoosh(1.1,250,2600,.5),29.95,-7,[-.7,.7]); put(splash(1.6),31.0,-6); put(hit(55,.5),31.0,-6); put(coo(.4),30.5,-17,.4)
# ---- the pole: almost nothing
bed(wind(9.3,220,900,.6,.5),31.4,-24,.25,.3); put(whoosh(.5,2000,200,.2),31.25,-14)
for k in range(3): put(tone(140-8*np.sin(np.pi*tt(.5)*2),.5,(1,.5,.3))*env(round(.5*SR),.1,.2),34.0+k*2.3,-31,.1)
put(sip(.55),39.25,-14); put(norm(lp(noise(.7),900)*env(round(.7*SR),.15,.5)),40.0,-21); put(tone(np.linspace(95,120,round(1.9*SR)),1.9,(1,.6,.5,.3))*(.5+.5*np.sign(np.sin(TAU*24*tt(1.9)))),36.9,-33)
# ---- one second is up
for k,t in enumerate(np.arange(40.6,43.0,.3)): put(tick(2100 if k%2 else 1600),t,-13+k*.6,.3*(-1)**k); 
bed(lp(wind(1.5,90,420),350),40.5,-13,.1,.1); put(coo(.35),41.2,-14,.4); put(rubber(180,.25),41.55,-15,-.2); put(riser(1.15,150,8000),41.9,-6)
put(boom(3.6,36,1),E['restart'],2,send=.45); put(whoosh(1.2,120,7000,.18),E['restart']-.08,-3,[-.9,.9]); bed(roar(2),E['restart'],-9,.02,1.4)
bed(wind(2.6,350,2600,.4,1.6),44.05,-11,.02,2.2); put(whoosh(1.3,4500,180,.1),44.1,-7,[.8,-.4]); put(screech(.8)*np.linspace(1,0,round(.8*SR)),44.2,-20)
put(boing(.4,190),46.6,-17); put(coo(.45),47.4,-14,.4); put(tone(np.geomspace(1500,260,round(.95*SR)),.95,(1,.15))*env(round(.95*SR),.05,.03),49.0,-16,[-.2,.2]); put(whoosh(.9,300,2600,.85),49.02,-10)
# ---- the balloons
put(hit(62,.5,.5),E['land'],-3); put(boom(1.6,44,.25),E['land'],-5); put(boing(.7),E['land'],-8)
for k in range(16): put(rubber(float(rng.uniform(170,460)),float(rng.uniform(.1,.24))),E['land']+.05+k*.075+float(rng.uniform(0,.05)),-13-k*.4,float(rng.uniform(-.8,.8)))
put(whoosh(.4),50.55,-10,[-.6,.6]); 
for k in range(7): put(bell(72+[0,2,4,7,9,12,14][k],.7),50.8+k*.12,-19,-.6+.2*k)
put(hit(52,.5,.6),51.5,-5); put(crash(.7),51.5,-15); put(whoosh(.4),52.25,-11,[.6,-.6]); put(whoosh(.5,1800,300,.4),52.9,-15); put(rubber(240),53.42,-9); put(boing(.35,210),53.44,-13); put(sip(.2),54.0,-17)
bed(roar(2.5),54.25,-13,.6,.2); bed(crowdcheer(.01),54,-60); put(whoosh(2.3,120,900,.9),54.2,-12,[-.9,-.2]); put(rubber(300,.2),56.5,-18,.5); put(rubber(230,.2),57.4,-19,-.5); put(whoosh(.4),57.85,-10,[-.6,.6])
# ---- the music, written for this film (120 beats a minute, A minor to C major)
def kick(): return hit(50,.32,.25,1800)
def snare(): t=tt(.24); return norm(bp(noise(.24),180,7000)*np.exp(-t*18)+np.sin(TAU*190*t)*np.exp(-t*22)*.7)
def hat(d=.06): return hp(noise(d),7000)*np.exp(-tt(d)*70)*.4
def pluck(m,d=.32): f=hz(m); t=tt(d); return norm(tone(f,d,(1,.5,.33,.2,.12))*np.exp(-t*9))
def tom(f=95): return hit(f,.45,.25,900)
def bass(m,d): x=saw(hz(m),d,.004,3,520); s=np.sin(TAU*hz(m)*tt(d)); return (x*1.1+s*.7)*env(round(d*SR),.008,.05)
def pad(ns,d,cut=1500,a=.3,r=.4): return sum(saw(hz(m),d,.01,5,cut) for m in ns)*env(round(d*SR),min(a,d/3),min(r,d/3))/len(ns)**.5
def brass(ns,d): x=pad(ns+[ns[0]-12],d,3200,.03,.12); return np.tanh(x*1.8)
b=.5; Am,F_,C_,G_,Dm,E_=[57,60,64],[53,57,60],[55,60,64],[55,59,62],[57,62,65],[56,59,64]; root={0:33}
R={id(Am):33,id(F_):29,id(C_):36,id(G_):31,id(Dm):38,id(E_):28}
def m(x,t,db,pan=0,s=.1): put(x,t,db,pan,0,'mus',s)
# 0-2.45 build
m(pad(Am,2.45,1800,.02,.05),0,-13); 
for k in range(10): m(tom(80+k*6),k*.245,-15+k*.8,.3*(-1)**k)
m(brass(Am,.9),E['stop0'],-10); m(pad([45,52,57],1.8,500,.2,.3),2.45,-13)
# 5-11.6 light and curious
def groove(a,e,ch,db=-15,beat=1,arp=(0,1,2,1)):
    k=0; t=a
    while t<e-.05:
        c=ch[int((t-a)/(4*b)+1e-6)%len(ch)]; m(pluck(c[arp[k%4]]+12+(12 if k%8>5 else 0)),t,db,.35*(-1)**k,.25)
        if k%8==0: L=min(4*b,e-t); m(bass(R[id(c)],min(L,.42)),t,db+2); m(pad(c,L,900,.1,.2),t,db-3)
        if k%8 in(3,6): m(bass(R[id(c)],.2),t,db)
        if beat and k%4==0: m(kick(),t,db+1)
        if beat and k%8==4: m(snare(),t,db-5)
        if beat and k%2: m(hat(),t,db-7,.2)
        k+=1; t=a+k*b/2
groove(4.95,11.6,[Am,F_,C_,G_],-14)
# 11.6-14.7 tension
m(pad([45,51,57],1.0,900,.3,.1),11.6,-13); m(pad([44,50,56],2.1,1100,.05,.05),12.6,-10); 
for k in range(6): m(hit(48,.3,.05,300),13.0+k*.28,-9)
# 14.75-31 the chase, driving, then bigger with the wave
def chase(a,e,ch,db=-11,big=0,step=.125):
    t=a;k=0
    while t<e-.05:
        c=ch[int((t-a)/2+1e-6)%len(ch)]; r=R[id(c)]; m(bass(r+(12 if k%8 in(3,6) else 0),.115),t,db+(1.5 if k%4==0 else -1))
        if k%4==0: m(kick(),t,db+4)
        if k%8==4: m(snare(),t,db+1); 
        if k%2==0: m(hat(),t,db-4,.25)
        if k%16==0: L=min(2,e-t); m(brass(c,min(.45,L)),t,db); m(pad([x+12 for x in c],L,2200,.02,.1),t,db-4)
        if k%16 in(6,12): m(brass(c,.2),t,db-1)
        if big and k%4==2: m(tom(70+20*(k%3)),t,db+1,.5*(-1)**(k//4))
        if big and k%2==0: q=[0,2,1,2][k//2%4]; m(pluck(c[q]+24,.2),t,db-3,.4*(-1)**(k//2),.3)
        k+=1; t=a+k*step
chase(14.75,24.1,[Am,F_,Dm,E_],-12); chase(24.1,31.25,[Am,C_,F_,G_],-11,1)
# 31.9-40.5 music box, very small
for k,(t,n) in enumerate([(32.0,76),(32.5,72),(33.0,79),(34.6,76),(35.8,72),(36.4,74),(36.9,76),(37.4,79),(37.9,84),(38.6,79),(39.9,72)]): m(bell(n,1.8),t,-24,.3*(-1)**k,.7)
# 40.6-43 held, then the climax
m(pad([45,52,57],2.4,700,.4,.05),40.6,-13); m(riser(2.3,120,5000),40.7,-15)
chase(43.1,49.0,[F_,G_,Am,C_],-10,1); m(pad([65,69,72,77],2,3500,.02,.1),43.1,-12); m(pad([67,71,74,79],2,3500,.02,.1),45.1,-12); m(pad([69,72,76,81],1.9,3800,.02,.1),47.1,-12)
# 49.95-58 happy landing, then the loop back
m(brass(C_,.6),49.95,-9); groove(49.95+.5,54.4,[C_,G_,Am,F_],-13); m(pad([41,47,53],2.0,800,.5,.2),54.35,-12)
for k in range(4): m(hit(46,.4,.1,300),54.5+k*.5,-9)
groove(56.45,58.0,[C_],-15); m(pad(Am,2.0,1800,.4,.01),58,-13)
for k in range(8): m(tom(70+k*5),58+k*.245,-18+k*.5,.3*(-1)**k)
finish('spin',[(2.33,2.45,-30),(14.6,14.75,-34),(31.25,31.45,-14),(42.93,43.1,-36),(49.86,49.95,-24)])
