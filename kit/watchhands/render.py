"""Neon stage look: black room, hollow neon tiles, electric key line, keys that fill with colour, cel-shaded anime hands."""
import sys,math,random,bisect,subprocess,os,numpy as np,skia
import plan as pl,sky
W,H,FPS,YK,YF,YL=1080,1920,30,1176,1470,1504
TAU=math.tau; SPEED=470.; BKL=169
COL={0:dict(c=(255,34,62),hi=(255,120,140),hot=(255,190,90),key=(232,8,40)),1:dict(c=(34,126,255),hi=(120,196,255),hot=(90,255,255),key=(6,84,255))}
SKIN={0:((244,82,90),(194,46,70),(255,170,168)),1:((86,156,252),(50,104,210),(176,216,255))}
ANT,BAN,INT=[skia.Typeface.MakeFromFile(f) for f in('anton.ttf','bangers.ttf','Inter-800.ttf')]
at=lambda a,t:float(a[min(len(a)-1,max(0,int(round(t*pl.SR))))])
N=pl.N; NT=[n['t'] for n in N]; NAMES='C C# D D# E F F# G G# A A# B'.split()
HIT=9.43; PRE=[b for b in pl.BEATS if b<HIT-.1][-3:]; END=84.0
def rgb(r,g,b,a=1.): return skia.Color4f(r/255,g/255,b/255,max(0,min(1,a)))
def P(c,w=0,add=False,blur=0):
    p=skia.Paint(AntiAlias=True,Color4f=c)
    if w: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    if add: p.setBlendMode(skia.BlendMode.kPlus)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def lin(y0,y1,cs,pos=None,x0=0,x1=0): return skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[c.toColor() for c in cs],pos)
def rad(x,y,r,cs,pos): return skia.GradientShader.MakeRadial((x,y),r,[c.toColor() for c in cs],pos)
def glow(cv,x,y,rx,ry,c,a):
    if a<=.01: return
    cv.save(); cv.translate(x,y); cv.scale(rx,ry); cv.drawCircle(0,0,1,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=rad(0,0,1,[rgb(*c,a),rgb(*c,a*.36),rgb(*c,a*.08),rgb(*c,0)],[0,.28,.62,1]))); cv.restore()
def text(cv,s,x,y,size,tf,p,out=None):
    f=skia.Font(tf,size); f.setSubpixel(True); w=f.measureText(s)
    if out: cv.drawString(s,x-w/2,y,f,out)
    cv.drawString(s,x-w/2,y,f,p)
RR=lambda l,t,r,b,q:skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l,t,r,b),q,q)
def poly(a):
    p=skia.Path(); p.moveTo(*a[0]); [p.lineTo(*q) for q in a[1:]]; p.close(); return p
class Cam:
    def __init__(s,t): s.kw=W/at(pl.SPAN,t); s.m=at(pl.MID,t)
    def x(s,x,y=YK): b=(x-s.m)*s.kw; return 540+b*(1+.13*max(0,y-YK)/(YF-YK))
def active(t):
    d={}
    for n in N[bisect.bisect_left(NT,t-2):bisect.bisect_right(NT,t)]:
        q=t-n['t']; on=q<n['d']; v=1 if on else math.exp(-(q-n['d'])*6.5)
        if v>.03 and v>=d.get(n['p'],(0,))[0]: d[n['p']]=(v,n['h'],q,n)
    return d
def room(cv,t,C,D):
    i=sum(b<=t for b in pl.BEATS)-1; k=math.exp(-(t-pl.BEATS[i])*4.5) if i>=0 and t<END else 0
    sky.draw(cv,t,k,W,YK+10); planes(cv,t); cv.drawRect(skia.Rect.MakeWH(W,YK+10),skia.Paint(Shader=lin(0,YK,[rgb(8,6,18,.30),rgb(8,6,18,.14),rgb(8,6,18,.46)],[0,.45,1])))
    sx_,sy_=sky.sun(t,W,YK+10); glow(cv,sx_,sy_,430,400,(255,170,80),.34+.14*k); glow(cv,sx_,sy_,120,120,(255,244,220),.95); glow(cv,sx_,sy_,620,26,(255,220,170),.28+.1*k)
    cv.drawRect(skia.Rect.MakeLTRB(0,YK,W,H),skia.Paint(Shader=lin(YK,H,[rgb(14,9,16),rgb(20,12,18),rgb(9,6,13)],[0,.45,1]))); glow(cv,800,YL+20,560,300,(255,140,60),.16)
    for h,x in((1,120),(0,960)):
        a=max([v for v,hh,_,_ in D.values() if hh==h],default=0); glow(cv,x,YK-20,560,420,COL[h]['c'],.10*a); glow(cv,x,1800,620,420,COL[h]['c'],.06+.03*a)
    for o in range(1,10): x=C.x(o*7-5); cv.drawLine(x,0,x,YK,P(rgb(255,236,214,.20),2))
def planes(cv,t):                                   # two paper planes flying together: the perfect pair
    for h,ph in((1,0.),(0,2.4)):
        sd=1 if h==0 else -1; pos=lambda s:(540+230*math.sin(s*.33+ph*.25)+sd*(155+40*math.sin(s*.62+ph*.5)),470+110*math.sin(s*.41+ph*.4)+sd*26*math.sin(s*.8)); (x,y),(x2,y2)=pos(t),pos(t+.12); c,sh,lt=COL[h]['c'],SKIN[h][1],SKIN[h][0]
        for i in range(34,0,-1): q=pos(t-i*.045); z=1-i/34; cv.drawCircle(q[0]-sd*0,q[1]+i*3.4,2.2+4.5*z,P(rgb(255,236,214,.34*z),blur=2.5))
        cv.save(); cv.translate(x,y); cv.rotate(max(-32,min(32,(x2-x)*3.2))); cv.scale(1.12,1.12-.07*math.sin(t*1.1+ph))
        L=poly([(0,-64),(-58,38),(-12,26)]); R_=poly([(0,-64),(58,38),(12,26)]); K=poly([(0,-64),(-12,26),(0,52),(12,26)])
        for p in(L,R_,K): cv.drawPath(p,P(rgb(24,12,26),8))
        cv.drawPath(L,P(rgb(*lt))); cv.drawPath(R_,P(rgb(*[min(255,v*.8+70) for v in lt]))); cv.drawPath(K,P(rgb(*sh))); cv.drawLine(0,-60,0,48,P(rgb(24,12,26),2.5)); cv.drawLine(3,-56,54,34,P(rgb(255,226,180,.9),3)); cv.restore()
def tiles(cv,t,C,mirror=False):
    for n in N[bisect.bisect_left(NT,t-1.5):bisect.bisect_right(NT,t+YK/SPEED+.1)]:
        yb=YK-(n['t']-t)*SPEED; yt=yb-max(52,n['d']*SPEED-12)
        if yt>=YK or yb<-20: continue
        b=pl.black(n['p']); w=C.kw*(.39 if b else .455); x=C.x(pl.kx(n['p'])); c=COL[n['h']]; on=n['t']<=t
        r=RR(x-w,yt,x+w,yb if not on else YK+30,min(w*.42,15))
        if mirror:
            y0=YL+70+(YK-min(yb,YK))*.42; y1=YL+70+(YK-yt)*.42
            if y0<H: cv.drawRRect(RR(x-w,y0,x+w,y1,10),P(rgb(*c['c'],.13*max(0,1-(y0-YL)/400)),4,blur=2.5))
            continue
        cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0,0,W,YK))
        if on:
            cv.drawRRect(r,skia.Paint(AntiAlias=True,Shader=lin(yt,YK,[rgb(*c['c'],.05),rgb(*c['c'],.40),rgb(*c['hi'],.95)],[0,.55,1])))
            cv.drawRRect(r,P(rgb(*c['c'],.9),22,True,13)); cv.drawRRect(r,P(rgb(*c['hi']),7)); cv.drawRRect(r,P(rgb(255,255,255,.75),2.5))
            for sd in(-1,1): glow(cv,x+sd*w,YK-64,16,74,c['hot'],.95)
            R=random.Random(n['p']+int(n['t']*99))
            for i in range(10): q=(t*1.5+R.random())%1; cv.drawCircle(x+(R.random()-.5)*w*1.5,YK-q*min(150,YK-yt),1.5+3*R.random(),P(rgb(255,255,255,.8*(1-q)),add=True))
        else:
            cv.drawRRect(r,P(rgb(8,6,16,.74))); cv.drawRRect(r,skia.Paint(AntiAlias=True,Shader=lin(yt,yb,[rgb(*c['c'],.03),rgb(*c['c'],.13)])))
            cv.drawRRect(r,P(rgb(*c['c'],.80),17,True,9)); cv.drawRRect(r,P(rgb(*[v*.55+c['hi'][i]*.45 for i,v in enumerate(c['c'])]),5.2))
        cv.restore()
        z=min(44,w*(1.62 if len(NAMES[n['p']%12])==1 else 1.34)); yy=min(yb,YK+40)-15
        if not on or yb<YK+46:
            cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0,0,W,YK)); s=NAMES[n['p']%12]; lc=rgb(255,255,255,.95) if on else rgb(*[v*.35+166 for v in c['hi']])
            text(cv,s,x,yy if not on else min(yb-15,YK+30),z,INT,P(lc),P(rgb(*c['c'],.55),9,True,7)); cv.restore()
WH=[p for p in range(21,109) if not pl.black(p)]; BK=[p for p in range(21,109) if pl.black(p)]
def liquid(cv,path,x,y0,y1,w,c,v,q,seed):          # colour pours down the key with a torn edge, a white streak and ink specks
    f=min(1,q/.16); f=1-(1-f)**2; ye=y0+(y1-y0)*f; R=random.Random(seed); cv.save(); cv.clipPath(path,True)
    e=[(x-w*1.5,y0-5)]+[(x-w*1.5,ye)]+[(x-w*1.5+w*3*i/9,ye+(R.random()-.5)*56*(1-f*.4)) for i in range(10)]+[(x+w*1.5,y0-5)]
    cv.drawPath(poly(e),skia.Paint(AntiAlias=True,Shader=lin(y0,y1,[rgb(*c['hi'],v),rgb(*c['key'],v),rgb(*c['key'],.94*v)],[0,.3,1]))); cv.drawPath(poly(e),P(rgb(255,255,255,.5*v*(1-f)),4))
    cv.drawLine(x-w*.1,y0+14,x-w*.1,y0+(ye-y0)*.48,P(rgb(255,255,255,.85*v),w*.16,blur=1.2)); cv.drawLine(x-w*.1,y0+(ye-y0)*.56,x-w*.1,y0+(ye-y0)*.62,P(rgb(255,255,255,.7*v),w*.13)); cv.restore()
def burst(cv,x,y,c,q,seed,s=1.):
    if q>.55: return
    R=random.Random(seed); e=1-(1-min(1,q/.3))**3; a=1-q/.55
    for i in range(12): g=TAU*i/12+R.random()*.3; r0=(26+34*e)*s; r1=r0+(20*(1-e)+5)*s; cv.drawLine(x+r0*math.cos(g),y+r0*math.sin(g)*.8,x+r1*math.cos(g),y+r1*math.sin(g)*.8,P(rgb(*[v*.45 for v in c['key']],a),4.5*s))
    for i in range(13): g=R.random()*TAU; r=(30+80*R.random())*e*s; cv.drawCircle(x+r*math.cos(g),y+r*math.sin(g)*.8,(1.5+3.5*R.random())*s,P(rgb(*([v*.35 for v in c['key']] if i%3 else (255,255,255)),a)))
    for i in range(2):                                 # four-point sparkles
        g=R.random()*TAU; r=(40+50*R.random())*s; xx,yy=x+r*math.cos(g),y+r*math.sin(g)*.7; z=15*s*math.sin(min(1,q/.5)*math.pi); k=skia.Path(); k.moveTo(xx,yy-z); k.quadTo(xx,yy,xx+z,yy); k.quadTo(xx,yy,xx,yy+z); k.quadTo(xx,yy,xx-z,yy); k.quadTo(xx,yy,xx,yy-z); cv.drawPath(k,P(rgb(255,255,255,.95)))
def keys(cv,t,C,D):
    X=C.x; kw=C.kw; cv.drawRect(skia.Rect.MakeLTRB(0,YK,W,YL+6),P(rgb(7,7,11)))
    for p in WH:
        x=pl.kx(p); l,r=x-.5,x+.5
        if X(r,YF)<-60 or X(l,YF)>W+60: continue
        v,h,q,n=D.get(p,(0,0,9,None)); dn=11*v; g=2.0; a=[(X(l)+g,YK),(X(r)-g,YK),(X(r,YF)-g,YF+dn),(X(l,YF)+g,YF+dn)]; k=poly(a)
        cv.drawPath(poly([a[3],a[2],(X(r,YL)-g,YL+dn*.4),(X(l,YL)+g,YL+dn*.4)]),skia.Paint(AntiAlias=True,Shader=lin(YF,YL,[rgb(112,112,122),rgb(56,56,66)])))
        cv.drawPath(k,skia.Paint(AntiAlias=True,Shader=lin(YK,YF,[rgb(206,206,216),rgb(164,164,174),rgb(142,142,152)],[0,.4,1])))
        cv.drawLine(a[3][0],YF+dn-5,a[2][0],YF+dn-5,P(rgb(214,214,224,.8),3))
        if p%12==0: text(cv,'C%d'%(p//12-1),X(x,YF-30),YF-24,kw*.34,INT,P(rgb(70,70,82)))
        if v: liquid(cv,k,X(x,YK+150),YK,YF+dn,kw*.5,COL[h],v,q,n['p']+int(n['t']*50)); cv.drawLine(a[0][0],YK,a[3][0],a[3][1],P(rgb(0,0,0,.45*v),6)) 
    # coloured light spilling over the keys from every hit
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0,YK,W,YF+12))
    for p,(v,h,q,n) in D.items(): glow(cv,X(pl.kx(p),YK+70),YK+40,kw*3.1,380,COL[h]['c'],.34*v); glow(cv,X(pl.kx(p)),YK,kw*1.9,210,(255,255,255),.40*v)
    cv.restore()
    for p in BK:
        x=pl.kx(p); w=.29; y1=YK+BKL
        if X(x+w,y1)<-40 or X(x-w,y1)>W+40: continue
        v,h,q,n=D.get(p,(0,0,9,None)); dn=9*v
        cv.drawPath(poly([(X(x-w)+10,YK),(X(x+w)+16,YK),(X(x+w,y1)+22,y1+16),(X(x-w,y1)+10,y1+16)]),P(rgb(10,10,24,.42),blur=5))
        body=poly([(X(x-w),YK),(X(x+w),YK),(X(x+w,y1),y1+dn),(X(x-w,y1),y1+dn)]); cv.drawPath(body,P(rgb(9,9,13)))
        top=poly([(X(x-w*.72),YK),(X(x+w*.72),YK),(X(x+w*.70,y1),y1-28+dn),(X(x-w*.70,y1),y1-28+dn)]); cv.drawPath(top,skia.Paint(AntiAlias=True,Shader=lin(YK,y1,[rgb(74,74,86),rgb(30,30,38),rgb(38,38,48)],[0,.5,1])))
        cv.drawPath(poly([(X(x-w*.70,y1),y1-26+dn),(X(x+w*.70,y1),y1-26+dn),(X(x+w*.9,y1),y1-3+dn),(X(x-w*.9,y1),y1-3+dn)]),P(rgb(72,72,86)))
        cv.drawLine(X(x-w*.48),YK+8,X(x-w*.5,y1),y1-50+dn,P(rgb(170,170,190,.5),3))
        if v: liquid(cv,body,X(x,YK+90),YK,y1+dn,kw*.29,COL[h],v,q,n['p']+int(n['t']*50))
    for p,(v,h,q,n) in D.items(): b=pl.black(p); burst(cv,X(pl.kx(p),YK+(118 if b else 205)),YK+(118 if b else 205),COL[h],q,n['p']+int(n['t']*77),kw/60)
def line(cv,t,C,D):
    xs=[(C.x(pl.kx(p)),v,h) for p,(v,h,q,n) in D.items()]
    for x,v,h in xs: glow(cv,x,YK-6,C.kw*2.3,250,COL[h]['c'],.62*v); glow(cv,x,YK-4,C.kw*1.15,104,(255,255,255),.85*v)
    g=skia.Path(); R=np.random.default_rng(int(t*FPS)//2); nz=R.normal(size=136)
    for i in range(136):
        x=i*8; u=sum(v*math.exp(-((x-a)/(C.kw*.62))**2) for a,v,_ in xs); y=YK-4*math.sin(x*.021+t*5)-3*math.sin(x*.047-t*8)-nz[i]*(1.3+4.2*min(1.5,u))-20*min(1.3,u); (g.lineTo if i else g.moveTo)(x,y)
    cv.drawPath(g,P(rgb(170,190,255,.55),34,True,17)); cv.drawPath(g,P(rgb(228,236,255,.9),13,True,5)); cv.drawPath(g,P(rgb(255,255,255),5))
    for n in N[bisect.bisect_left(NT,t-1.1):bisect.bisect_right(NT,t)]:     # wisps and dust coming off the line
        q=t-n['t']; x=C.x(pl.kx(n['p'])); c=COL[n['h']]; R=random.Random(int(n['t']*997)+n['p'])
        for i in range(15):
            L=.35+.75*R.random(); a=(R.random()-.5)*C.kw*1.5; v=70+230*R.random(); s=1.6+3.2*R.random(); w=R.random()*9
            if q<L: e=1-q/L; cv.drawCircle(x+a*(1+q)+12*math.sin(q*8+w),YK-v*q-4,s*(.5+e),P(rgb(*(c['hi'] if i%3 else (255,255,255)),e*.95),add=True))
# ---- hands: square palm, short thick straight fingers, curled tips, tucked thumb, thin line, soft side shadow
def tube(pts,ws):
    L=[];R=[];n=len(pts)
    for i,(x,y) in enumerate(pts):
        a,b=pts[max(0,i-1)],pts[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1; L.append((x-dy/d*ws[i],y+dx/d*ws[i])); R.append((x+dy/d*ws[i],y-dx/d*ws[i]))
    a,b=pts[-2],pts[-1]; an=math.atan2(b[1]-a[1],b[0]-a[0]); w=ws[-1]
    tip=[(b[0]+w*math.cos(an+math.pi/2-q*math.pi/12),b[1]+w*math.sin(an+math.pi/2-q*math.pi/12)) for q in range(1,12)]
    return poly(L+tip+R[::-1])
def bz(a,b,c,d,n=22): return [tuple((1-u)**3*a[i]+3*u*(1-u)**2*b[i]+3*u*u*(1-u)*c[i]+u**3*d[i] for i in(0,1)) for u in [j/(n-1) for j in range(n)]]
def curve(a,*r):
    p=skia.Path(); p.moveTo(*a)
    for q in r: (p.cubicTo if len(q)==6 else p.quadTo if len(q)==4 else p.lineTo)(*q)
    return p
KN=[(-112,118),(-75,8),(-25,0),(25,5),(74,22)]; WD=[(25,20.5),(25,20.4),(25,21),(25,20.4),(22.5,17.5)]
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(max(0,min(1,(x-a)/(b-a))))
def hand(cv,t,h,C):
    A=pl.H[h]; sd=1 if h==0 else -1; u=C.kw*1.06/50; g=C.kw/52; base,shade,lite=SKIN[h]; INK=rgb(*[v*.30 for v in shade]); LN=rgb(*[v*.50 for v in shade]); SH=rgb(*shade); BS=rgb(*base); X=C.x
    act=at(A['act'],t); hz=at(A['z'],t)*g*1.15; hy=YK+230*g; cx=X(at(A['c'],t),hy); vx=max(-40,min(40,cx-X(at(A['c'],t-.06),hy))); TY=[318,182,158,180,232]; raw=[]
    for f in range(5):
        q=A['F'][f]; pr=at(q['press'],t); b=at(q['black'],t); l=at(q['lift'],t); idl=at(q['idle'],t); y=YK+g*TY[f]+hz+g*((1-pr)*(17+17*idl)-13*l-9*pr)
        if b>0: y=y*(1-b)+min(y,YK+g*(150 if f else 176))*b                         # black notes: the tip has to be up on the black key
        raw.append((X(at(q['x'],t),y),y,pr,l,b,idl,at(q['hook'],t)))
    px=cx+sd*2*u-vx*.25+.25*(sum(r[0]-X(at(A['c'],t)+sd*pl.OFF[f],r[1]) for f,r in enumerate(raw) if f)/4); ky=YK+280*g+hz+5*act*g
    rot=math.radians(max(-13,min(13,(540-px)/540*4.5+vx*.09+at(A['roll'],t)))); ca,sa=math.cos(rot),math.sin(rot); loc=lambda x,y:(((x-px)*ca+(y-ky)*sa)/u,(-(x-px)*sa+(y-ky)*ca)/u)
    cv.save(); cv.translate(px,ky); cv.rotate(math.degrees(rot)); cv.scale(u,u); S=lambda x,y:(x*sd,y); FG=[]
    for f in range(5):
        x,y,pr,l,b,idl,hk=raw[f]; lx,ly=loc(x,y); k=S(*KN[f]); w0,w1=WD[f]; fr=1-pr
        if f:
            lx=k[0]+max(-50,min(50,lx-k[0]))+fr*sd*((f-2.35)*6+8*hk); ly=min(k[1]-58,max(-178,ly)); dx,dy=lx-k[0],ly-k[1]; cu=max(0,min(1,fr*(.72+.38*idl)+.25*l-.5*b))
            hook=(-sd*(f-2.3)*5+sd*15*hk)*fr+6*sd*(2.3-f)*.5*pr                     # the last joint bends sideways, every finger its own way
            pts=bz((k[0],k[1]+34),(k[0]+dx*.10-hook*.25,k[1]+dy*.30),(k[0]+dx*.66-hook*1.15,k[1]+dy*.90),(lx+hook*.35,ly)); ws=[w0+(w1-w0)*(i/21)+1.6*math.exp(-((i-14)/2.)**2) for i in range(22)]; J=14
        else:
            lx=k[0]+max(-52,min(44,lx-k[0]))+6*hk*fr; ly=max(-58,min(30,ly-10*fr*idl)); dx,dy=lx-k[0],ly-k[1]; cu=fr*.4; bd=sd*(9+7*hk)
            pts=bz((k[0]+sd*8,k[1]+18),(k[0]-bd*1.2,k[1]-14),(lx-bd*.9,ly+48),(lx+bd*.35,ly)); ws=[w0+4*(1-i/21)**2+(w1-w0)*(i/21)+1.5*math.exp(-((i-12)/2.2)**2) for i in range(22)]; J=12
        FG.append((pts,ws,tube(pts,ws),cu,J,pr))
    a_=S; palm=curve(a_(-100.5,10),(*a_(-102,50),*a_(-99,84)),(*a_(-104,98),*a_(-120,104)),(*a_(-146,112),*a_(-143,146)),(*a_(-136,176),*a_(-104,202)),(*a_(-80,222),*a_(-70,262)),a_(88,262),(*a_(90,214),*a_(98,160)),(*a_(103,90),*a_(97,24)),(*a_(74,0),*a_(49,4)),(*a_(24,-14),*a_(0,-6)),(*a_(-26,-16),*a_(-50,-2)),(*a_(-78,-4),*a_(-100.5,10))); palm.close()
    U=palm
    for F in FG: U=skia.Op(U,F[2],skia.PathOp.kUnion_PathOp) or U
    lf=max(0,at(A['bob'],t)); cv.save(); cv.translate(24+lf*.5,26+lf*.4); cv.drawPath(U,P(rgb(4,4,14,.46),blur=8+lf*.2)); cv.restore()     # shadow drifts away when the hand lifts
    cv.saveLayer(skia.Rect.MakeLTRB(-300,-330,300,300),None); cv.drawPath(U,P(INK,4.8)); cv.drawPath(palm,P(BS))
    def cel(p,ox=-12,oy=-1,bf=2.4): cv.save(); cv.clipPath(p,True); cv.drawPath(p,P(SH)); cv.translate(ox,oy); cv.drawPath(p,P(BS,blur=bf)); cv.restore()
    def joint(pts,ws,j,wd,bow,w=2.,a=1.):
        (x,y),(q0,q1)=pts[j],pts[min(21,j+1)]; d=math.hypot(q0-x,q1-y) or 1; tx,ty=(q0-x)/d,(q1-y)/d; q=ws[j]*wd; cv.drawPath(curve((x-ty*q,y+tx*q),(x+tx*bow,y+ty*bow,x+ty*q,y-tx*q)),P(rgb(*[v*.34 for v in shade],a),w))
    def finger(f):
        pts,ws,p,cu,J,pr=FG[f]; cv.drawPath(p,P(INK,4.8)); cel(p); x,y=pts[-1]; w=ws[-1]; an=math.atan2(pts[-1][1]-pts[-4][1],pts[-1][0]-pts[-4][0])+math.pi/2; c1=ss(.34,.62,cu)
        cv.save(); cv.clipPath(p,True)                                              # skin past the last joint sits in soft shade
        cv.save(); cv.translate(x,y); cv.rotate(math.degrees(an)); ed=(-w*.34)*c1+w*1.5*(1-c1); cv.drawPath(curve((-60,ed),(0,ed-9,60,ed),(60,-60),(-60,-60)),skia.Paint(AntiAlias=True,Shader=lin(ed+2,ed-(5+16*(1-c1)),[rgb(*shade,0),rgb(*shade,.78)])))
        if c1>.02:                                                                  # curled: the tip folds over behind one clean line
            cv.drawPath(curve((-w*1.1,-w*.30),(0,-w*.74,w*1.1,-w*.30)),P(rgb(*[v*.34 for v in shade],c1),2.1)); cv.drawPath(curve((-w*.6,-w*.74),(0,-w*1.0,w*.6,-w*.74)),P(rgb(*[v*.42 for v in shade],.75*c1),1.5))
        if c1<.98: n=RR(-w*.44,-w*.78,w*.44,w*.26,w*.40); cv.drawRRect(n,P(rgb(*[(lite[i]+base[i])/2 for i in range(3)],1-c1))); cv.drawRRect(n,P(rgb(*[v*.36 for v in shade],1-c1),1.6))
        cv.restore(); cv.restore()
        if c1<.98: joint(pts,ws,J,.5,5,1.9,1-c1); joint(pts,ws,18,.42,3,1.5,.7*(1-c1))
    [finger(f) for f in(4,1,3,2)]
    th=FG[0]; cv.drawPath(th[2],P(INK,4.8)); cel(th[2])
    cv.save(); cv.clipPath(U,True); cv.saveLayer(skia.Rect.MakeLTRB(-300,-330,300,300),None)                     # palm over the finger roots, melting in at the top
    cv.drawPath(palm,P(SH)); cv.save(); cv.clipPath(palm,True); cv.translate(-17,-3); q=skia.Op(palm,th[2],skia.PathOp.kUnion_PathOp) or palm; cv.drawPath(q,P(BS,blur=2.6)); cv.restore()
    cv.drawRect(skia.Rect.MakeLTRB(-300,-330,300,300),skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=lin(-8,16,[rgb(0,0,0,0),rgb(0,0,0,1)]))); cv.restore()
    for f in range(1,4):                                                                                          # shade pools in the gap between two fingers
        (x0,y0),(x1,y1)=S(*KN[f]),S(*KN[f+1]); x,y=(x0+x1)/2,(y0+y1)/2; cv.drawPath(curve((x-5,y-26),(x-17,y-8,x-10,y+8),(x-4,y+19,x+2,y+10),(x+7,y-2,x+1,y-26)),P(rgb(*shade,.9),blur=2.4))
    cv.restore()
    if sd<0: cv.save(); cv.clipPath(palm,True); cv.drawPath(curve((100,20),(96,70,98,100),(112,118,120,128),(104,140,86,116),(76,80,83,10)),P(SH,blur=2.6)); cv.restore()     # shadow in front of the thumb
    for f in range(1,5): x,y=S(*KN[f]); cv.drawPath(curve((x-13,y+12),(x-2,y+6,x+13,y+9)),P(LN,1.9))               # one flat crease under each finger
    pts,ws=th[0],th[1]; joint(pts,ws,13,.60,6,2.1); joint(pts,ws,4,.55,5,1.9,.85)
    cv.drawRect(skia.Rect.MakeLTRB(-300,160,300,300),skia.Paint(BlendMode=skia.BlendMode.kDstIn,Shader=lin(172,214,[rgb(0,0,0,1),rgb(0,0,0,0)])))
    cv.restore(); cv.restore()
def neon(cv,s,x,y,z,tf,c,a=1,fill=False):
    text(cv,s,x,y,z,tf,P(rgb(*c,.55*a),z*.16,True,z*.11)); text(cv,s,x,y,z,tf,P(rgb(5,5,11,.82*a)) if not fill else P(rgb(255,255,255,a)),P(rgb(*c,a),z*.075)); text(cv,s,x,y,z,tf,P(rgb(255,255,255,.92*a),z*.022))
def title(cv,t):
    i=sum(b<=t for b in pl.BEATS)-1; k=math.exp(-(t-pl.BEATS[i])*5) if i>=0 and t<END else 0; B,R=(70,160,255),(255,54,84); cv.save()
    if t<PRE[0]: a=min(1,t/.3)*min(1,(PRE[0]-t)/.15); neon(cv,'SOUND ON',540,420,150,BAN,B,a); neon(cv,'WAIT FOR THE DROP',540,560,118,BAN,R,a)
    elif t<HIT: j=sum(b<=t for b in PRE)-1; q=t-PRE[j]; s=1+.8*math.exp(-q*14); cv.translate(540,520); cv.scale(s,s); neon(cv,str(3-j),0,165,460,ANT,(B,R,(225,232,255))[j],1-max(0,(q-.6)/.2))
    elif t<HIT+4.6:
        q=t-HIT; s=(1+1.3*math.exp(-q*12))*(1+.02*k); a=min(1,(HIT+4.6-t)/1.1); cv.translate(540,500); cv.scale(s,s); neon(cv,'THE PERFECT',0,-30,178,ANT,B,a); neon(cv,'PAIR',0,190,226,ANT,R,a)
    elif t>END+.4:
        q=t-END-.4; e=min(1,q/.4); e2=max(0,min(1,(q-.5)/.4)); neon(cv,'THANKS FOR LISTENING!',540,400,116,BAN,B,e); neon(cv,'PICK THE NEXT SONG',540,570,138,BAN,R,e2); neon(cv,'comment it!',540,700,92,BAN,(225,232,255),e2)
    cv.restore()
def frame(cv,t):
    C=Cam(t); D=active(t); room(cv,t,C,D); tiles(cv,t,C,True); title(cv,t); tiles(cv,t,C); keys(cv,t,C,D); line(cv,t,C,D)
    im=skia.Image.open('hands/out/%05d.webp'%round(t*FPS)); y_=YK-40                        # the 3D hands, lit and posed in hands/main.js
    for dx,dy,bl,al in((30,26,13,.34),(11,11,5,.34)):
        p=skia.Paint(ColorFilter=skia.ColorFilters.Blend(rgb(6,4,16,al).toColor(),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(bl,bl)); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0,YK,W,H)); cv.drawImage(im,dx,y_+dy,skia.SamplingOptions(),p); cv.restore()
    cv.drawImage(im,0,y_)
    a=max(0,1-t/.35,(t-pl.DUR+.5)/.45); 
    if a>0: cv.drawRect(skia.Rect.MakeWH(W,H),P(rgb(0,0,0,a)))
if __name__=='__main__':
    S=skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType)); cv=S.getCanvas()
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]]; Z=skia.Surface(540*len(ts),960)
        for i,t in enumerate(ts): frame(cv,t); im=S.makeImageSnapshot(); Z.getCanvas().drawImageRect(im,skia.Rect.MakeXYWH(540*i,0,536,960),skia.SamplingOptions(skia.CubicResampler.Mitchell())); im.save('full.jpg',skia.kJPEG,93)
        Z.makeImageSnapshot().save('still.jpg',skia.kJPEG,92)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]
        e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -video_track_timescale 15360 tmp_{o}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): cv.clear(0xFF000000); frame(cv,i/FPS); e.stdin.write(S.makeImageSnapshot().tobytes())
        e.stdin.close(); assert e.wait()==0; os.rename('tmp_'+o,o)
