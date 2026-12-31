import sys,math,random,bisect,subprocess,numpy as np,skia
import plan as pl, scenes as sc
from scenes import P,rgb,lin,TAU
W,H,FPS,YK=1080,1920,30,1250
WL,BLH=270,168; LOOK=2.3; B=1.5; YT=130; YH=(YT-YK/(1+B))/(1-1/(1+B))
COL={0:((255,44,84),(255,150,165),(120,0,36)),1:((255,156,20),(255,226,130),(130,58,0))}
if True: ANT,BAN,INT=[skia.Typeface.MakeFromFile(f) for f in('anton.ttf','bangers.ttf','Inter-800.ttf')]
F0=pl.P; HIT=pl.BARS[0]; END=F0+56.3
at=lambda a,t:float(a[min(len(a)-1,max(0,int(round(t*pl.SR))))])
NAMES='C C# D D# E F F# G G# A A# B'.split(); N=pl.N; NT=[n['t'] for n in N]
glow=skia.Surface(128,128); glow.getCanvas().drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((64,64),64,[0xFFFFFFFF,0x66FFFFFF,0x00FFFFFF],[0,.28,1]))); GLOW=glow.makeImageSnapshot()
def spr(cv,x,y,rx,ry,c,a):
    p=skia.Paint(BlendMode=skia.BlendMode.kPlus,ColorFilter=skia.ColorFilters.Blend(rgb(*c,min(1,a)).toColor(),skia.BlendMode.kModulate)); cv.drawImageRect(GLOW,skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),sc.LINR,p)
def text(cv,s,x,y,size,tf,p,anchor=.5,out=None):
    f=skia.Font(tf,size); f.setSubpixel(True); w=f.measureText(s); 
    if out: cv.drawString(s,x-w*anchor,y,f,out)
    cv.drawString(s,x-w*anchor,y,f,p); return w
# ---- edit: which scene on which bar (cuts land on the bar line), and hits on every beat
SEQ=['pool0','pool0','red0','red1','manga0','manga1','deep0','deep1','fest0','fest0','tunnel0','red1','pool0','pool0','manga1','manga0','fest0','red1','deep0','deep0','deep1','tunnel0','manga0','manga1','red0','red1','fest0','fest0','tunnel0','manga1','red1','fest0','pool0','pool0']
SMASH={3,5,11,15,23,25,29,30}                       # bars that also cut on the second beat
CUTS=[(0,'deep0'),(2.0,'pool0'),(2.8,'red0'),(3.6,'tunnel0')]
for i,b in enumerate(pl.BARS):
    CUTS.append((b,SEQ[i]))
    if i in SMASH and i+1<len(pl.BARS): CUTS.append(((b+pl.BARS[i+1])/2,{'manga1':'manga0','manga0':'manga1','red1':'tunnel0'}.get(SEQ[i],SEQ[i])))
CUTS=[c for i,c in enumerate(CUTS) if not i or CUTS[i-1][1]!=c[1]]; CT=[c[0] for c in CUTS]
ALLB=sorted(set([2.0,2.8,3.6]+[b for b in pl.BEATS if b>4]))
def beat(t):
    i=bisect.bisect_right(ALLB,t)-1; return (math.exp(-(t-ALLB[i])*5.5) if i>=0 and t<END else 0),i
def warp(x,s): return 540+(x-540)*s
def zy(z): s=1/(1+B*z); return YH+(YK-YH)*s,s
def background(cv,t,k,bi):
    i=bisect.bisect_right(CT,t)-1; a,n=CUTS[i]; b=CT[i+1] if i+1<len(CT) else pl.DUR; u=(t-a)/(b-a); q=t-a
    cv.save(); cv.clipRect(skia.Rect.MakeWH(W,YK+6))
    z=1.05+.05*u+.035*k+.35*math.exp(-q*13)*(a>0); R=random.Random(int(t*30)); sh=11*k
    cv.translate(540+sh*(R.random()-.5)*2,560+sh*(R.random()-.5)*2); cv.scale(z,z); cv.rotate((.6*math.sin(t*.8)+(3.5 if i%2 else -3.5)*math.exp(-q*11)*(a>0))); cv.translate(-540,-560)
    sc.SC[n[:-1]](cv,t,k,u,int(n[-1])); cv.restore()
    d=.10 if n.startswith('manga') else .30 if n.startswith('tunnel') else .18           # shade so tiles read
    cv.drawRect(skia.Rect.MakeWH(W,YK),skia.Paint(Shader=lin(0,YK,[rgb(6,3,14,d+.12),rgb(6,3,14,d-.06),rgb(6,3,14,d+.28)],[0,.45,1])))
    if a>=2 and q<.12: cv.drawRect(skia.Rect.MakeWH(W,YK),P(rgb(255,246,226,.55*(1-q/.12))))
def title(cv,t,k):
    if t<2: 
        e=min(1,t/.25); sl=(1-e)**3*500
        for s,y,c,d in(('SOUND ON',430,(255,255,255),-1),('WAIT FOR THE DROP',560,(255,176,40),1)): text(cv,s,540+d*sl,y,150 if y<500 else 122,BAN,P(rgb(*c)),out=P(rgb(16,8,18),1,22))
    elif t<HIT:
        i=min(2,int((t-2)/.8)); q=(t-2)-.8*i; s=480*(1+.9*math.exp(-q*14)); al=1-max(0,(q-.6)/.2)
        text(cv,str(3-i),540,560+s*.37,s,ANT,P(rgb(255,255,255,al)),out=P(rgb(230,20,40,al),1,34))
    elif t<END+.4:
        q=t-HIT; e=1+1.6*math.exp(-q*12); al=.93 if q<3 else max(.42,.93-(q-3)*.5); al=min(.95,al+.25*k); al*=1-max(0,min(1,(t-END+.2)/.5))
        cut=9+16*math.exp(-q*3)+9*k; y=620
        cv.save(); cv.translate(540,y); cv.scale(e*(1+.025*k),e*(1+.025*k)); cv.rotate(-4)
        for sg in(-1,1):                                               # title sawn in half along a slanted line
            cv.save(); h=skia.Path(); h.moveTo(-900,-58); h.lineTo(900,-138); h.lineTo(900,900*sg); h.lineTo(-900,900*sg); h.close(); cv.clipPath(h,True); cv.translate(sg*cut,sg*cut*.25)
            text(cv,'IN THE POOL',9,9,218,ANT,P(rgb(226,16,40,al))); text(cv,'IN THE POOL',0,0,218,ANT,skia.Paint(AntiAlias=True,Shader=lin(-190,0,[rgb(255,255,255,al),rgb(255,206,130,al)])),out=P(rgb(14,6,18,al*.9),1,14)); cv.restore()
        cv.restore()
    else:
        q=t-END-.4; e=1-(1-min(1,q/.45))**3
        text(cv,'THANKS FOR LISTENING!',540,430+(1-e)*-300,128,BAN,P(rgb(255,255,255)),out=P(rgb(16,8,18),1,22))
        e2=1-(1-max(0,min(1,(q-.5)/.4)))**3; pu=1+.03*math.sin(t*7)
        if e2>0:
            cv.save(); cv.translate(540,640); cv.scale(e2*pu,e2*pu); text(cv,'PICK THE NEXT SONG',0,0,150,BAN,P(rgb(255,176,40)),out=P(rgb(16,8,18),1,24)); text(cv,'comment it!',0,130,96,BAN,P(rgb(255,70,96)),out=P(rgb(16,8,18),1,18)); cv.restore()
def tiles(cv,t,X,kw):
    i0=bisect.bisect_left(NT,t-1.2); i1=bisect.bisect_right(NT,t+LOOK)
    for n in reversed(N[i0:i1]):
        a=(n['t']-t)/LOOK; b=(n['t']+n['d']-t)/LOOK
        if b<=0: continue
        on=a<=0; ya,sa=zy(max(0,a)); yb,sb=zy(min(b,1.3)); yb=min(yb+5*sb,ya-14*sa) if not on else yb
        bk=pl.black(n['p']); w=kw*(.35 if bk else .455); x=X(pl.kx(n['p'])); c,hi,dk=COL[n['h']]; fade=min(1,(1-a)*6)
        xa,xb=warp(x,sa),warp(x,sb); wa,wb=w*sa,w*sb; p=skia.Path(); r=min(wa*.55,(ya-yb)/2)
        p.moveTo(xa-wa,ya); p.lineTo(xb-wb,yb); p.lineTo(xb+wb,yb); p.lineTo(xa+wa,ya); p.close()
        ce=skia.CornerPathEffect.Make(max(1,r))
        g=P(rgb(*c,(.75 if on else .34)*fade),1,(16 if on else 9)*sa,blend='add'); g.setPathEffect(ce); cv.drawPath(p,g)
        f=skia.Paint(AntiAlias=True,PathEffect=ce,Shader=lin(yb,ya+1,[rgb(*[int(v*(.62 if bk else .8)) for v in c],fade),rgb(*(hi if on else c),fade)])); cv.drawPath(p,f)
        o=P(rgb(*(255,255,255) if on else hi,.95*fade),1,2.8*sa); o.setPathEffect(ce); cv.drawPath(p,o)
        z=(20 if bk else 24)*sa*min(1.15,kw/29)
        if ya-yb>z*.95 and not on: text(cv,NAMES[n['p']%12],xa,ya-6*sa,z,INT,P(rgb(255,255,255,fade)),out=P(rgb(*dk,.8*fade),1,3.5*sa))
def hits(t):
    d={}
    for n in N[bisect.bisect_left(NT,t-1.6):bisect.bisect_right(NT,t)]:
        q=t-n['t']; e=n['d']; v=1 if q<e else math.exp(-(q-e)*7)
        if v>.02: d[n['p']]=max(d.get(n['p'],(0,0)),(v,n['h']))
    return d
WH=[p for p in range(21,109) if not pl.black(p)]; BK=[p for p in range(21,109) if pl.black(p)]
def keys(cv,t,X,kw,D,k):
    y0,y1=YK,YK+WL
    cv.drawRect(skia.Rect.MakeLTRB(0,y0,W,H),P(rgb(12,7,16)))
    for i,p in enumerate(WH):
        x=X(pl.kx(p)); 
        if not -kw<x<W+kw: continue
        v,h=D.get(p,(0,0)); c,hi,dk=COL[h]; dn=7*v; r=skia.Rect.MakeLTRB(x-kw/2+.9,y0,x+kw/2-.9,y1+dn)
        cv.drawRRect(skia.RRect.MakeRectXY(r,5,5),skia.Paint(AntiAlias=True,Shader=lin(y0,y1,[rgb(186,180,186),rgb(250,247,242),rgb(236,231,226)],[0,.25,1])))
        cv.drawRect(skia.Rect.MakeLTRB(r.left(),y1-58+dn,r.right(),y1-20+dn),P(rgb(224,30,46) if i%2 else rgb(22,16,26)))        # manga spine band + volume number
        text(cv,str(i+1),x,y1-32+dn,kw*.52,INT,P(rgb(255,255,255)))
        if v: cv.drawRRect(skia.RRect.MakeRectXY(r,5,5),skia.Paint(AntiAlias=True,Shader=lin(y0,y1,[rgb(*hi,v),rgb(*c,.95*v),rgb(*c,.6*v)],[0,.4,1])))
        cv.drawRect(skia.Rect.MakeLTRB(r.left(),y1+dn-5,r.right(),y1+9),P(rgb(150,142,148)))
    for p in BK:
        x=X(pl.kx(p)); w=kw*.31
        if not -kw<x<W+kw: continue
        v,h=D.get(p,(0,0)); c,hi,dk=COL[h]; yb=y0+BLH+5*v
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w+5,y0,x+w+7,yb+9),5,5),P(rgb(20,8,20,.38)))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w,y0,x+w,yb),5,5),P(rgb(14,10,17)))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w*.68,y0,x+w*.68,yb-15),4,4),skia.Paint(AntiAlias=True,Shader=lin(y0,yb,[rgb(34,28,40),rgb(84,76,92)])))
        if v: cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w,y0,x+w,yb),5,5),skia.Paint(AntiAlias=True,Shader=lin(y0,yb,[rgb(*hi,v),rgb(*c,.85*v)])))
    cv.drawRect(skia.Rect.MakeLTRB(0,y1+9,W,H),skia.Paint(Shader=lin(y1,H,[rgb(70,14,24),rgb(30,8,20),rgb(8,4,12)],[0,.06,1])))
    for p,(v,h) in D.items(): spr(cv,X(pl.kx(p)),y1+30,90,80,COL[h][0],.5*v)
def sparks(cv,t,X):
    for n in N[bisect.bisect_left(NT,t-.7):bisect.bisect_right(NT,t)]:
        q=t-n['t']; x=X(pl.kx(n['p'])); c,hi,_=COL[n['h']]; R=random.Random(int(n['t']*1000)+n['p'])
        f=math.exp(-q*9)+(.35 if q<n['d'] else 0); spr(cv,x,YK,70+60*f,90*f+20,c,.9*f); spr(cv,x,YK,34,34,(255,255,255),f)
        if q<.6:
            p=skia.Path()
            for i in range(9):
                a=-math.pi/2+(R.random()-.5)*2.3; v=260+620*R.random(); L=.25+.35*R.random()
                if q>L: continue
                g=lambda s:(x+v*math.cos(a)*s,YK+v*math.sin(a)*s+900*s*s); p.moveTo(*g(q)); p.lineTo(*g(max(0,q-.035)))
            al=1-q/.6; cv.drawPath(p,P(rgb(*c,.6*al),1,8,blend='add')); cv.drawPath(p,P(rgb(255,240,205,al),1,3.2,blend='add'))
# ---- gloves: tapered tubes shaded in layers, saw chain down every finger
def tube(cv,pts,ws,ramp):
    m=len(ramp)
    for j,(c,s,ox,oy) in enumerate(ramp):
        p=skia.Path(); L=[];R=[]; n=len(pts)
        for i,(x,y) in enumerate(pts):
            a=pts[max(0,i-1)];b=pts[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1; w=ws[i]*s; q=(x+ox*ws[i],y+oy*ws[i])
            L.append((q[0]-dy/d*w,q[1]+dx/d*w)); R.append((q[0]+dy/d*w,q[1]-dx/d*w))
        p.moveTo(*L[0]); [p.lineTo(*q) for q in L[1:]]; [p.lineTo(*q) for q in R[::-1]]; p.close()
        for i in(0,-1): x,y=pts[i]; p.addCircle(x+ox*ws[i],y+oy*ws[i],ws[i]*s)
        p.setFillType(skia.PathFillType.kWinding); cv.drawPath(p,P(c))
        if i==-1 and n>4: pass
def bez(a,b,c,d,n=14): return [tuple((1-u)**3*a[i]+3*u*(1-u)**2*b[i]+3*u*u*(1-u)*c[i]+u**3*d[i] for i in(0,1)) for u in [j/(n-1) for j in range(n)]]
INK=rgb(12,8,14)
def ramp(b): return [(INK,1.13,0,0),(rgb(*[v*.42 for v in b]),1,0,0),(rgb(*[v*.68 for v in b]),.84,-.08,-.07),(rgb(*b),.62,-.16,-.1),(rgb(*[min(255,v*1.32+14) for v in b]),.34,-.26,-.12),(rgb(*[min(255,v*1.7+46) for v in b]),.12,-.36,-.12)]
BLKR=ramp((74,68,86)); ORG=ramp((255,112,18))
def hand(cv,t,h,X,kw):
    A=pl.H[h]; sd=1 if h==0 else -1; u=max(.93,kw/27.5); cxw=at(A['c'],t); cx=X(cxw); prs=at(A['act'],t); br=math.sin(t*2.1+h)*3
    c0=X(at(A['c'],t-.05)); vx=max(-60,min(60,(cx-c0)))                              # wrist trails the fingers a little
    cx-=vx*.35; tips=[]
    for f in range(5):
        q=A['F'][f]; x=X(at(q['x'],t)); x=max(cx-250*u,min(cx+250*u,x)); pr=at(q['press'],t); b=at(q['black'],t); l=at(q['lift'],t)
        idle=[62,14,0,8,34][f]; y=YK+(196 if f else 226)+idle*(1-pr)*.7-b*92*(1 if f else 1.15)+7*pr-20*l+br*(1-pr); tips.append((x,y,pr,l))
    xm=sum(p[0] for p in tips[1:])/4; px=.55*xm+.45*cx+6*sd; py=YK+432*1.0+8*prs+br-.18*sum(YK+200-p[1] for p in tips[1:])/4
    lean=(540-px)*.10; wx,wy=px+lean*.8-vx*.3,py+215; ex,ey=px+lean*2.6+sd*50,H+140
    K=[(px+sd*(-78)*u,py+44*u)]+[(px+sd*o*u,py-62*u+d*u) for o,d in((-68,-2),(-22,-15),(25,-9),(70,14))]
    WS=[29,26,27,25.5,22]
    def fing(f):
        x,y,pr,l=tips[f]; kx_,ky=K[f]; up=(26*(1-pr)+30*l)*u
        if f: pts=bez((kx_,ky),(kx_+(x-kx_)*.18,ky-70*u-up),(x-(x-kx_)*.02,y+58*u-up*.4),(x,y))
        else: pts=bez((kx_,ky),(kx_-sd*46*u,ky-34*u),(x-sd*16*u,y+76*u),(x,y))
        ws=[WS[f]*u*((1.28 if f==0 and i<5 else 1.12)-.26*(i/13)+.07*math.exp(-((i-6.5)/1.3)**2)) for i in range(14)]; return pts,ws
    FG=[fing(f) for f in range(5)]
    sh=skia.Path()                                                                 # contact shadow
    for (pts,ws),(x,y,pr,l) in zip(FG,tips):
        g=16*(1-pr)+6; q=skia.Path(); q.moveTo(pts[0][0]+g,pts[0][1]+g); [q.lineTo(a+g+4,b_+g*.9) for a,b_ in pts[1:]]; cv.drawPath(q,P(rgb(20,4,20,.42),1,ws[6]*2,blur=9))
    # sleeve + wrist
    sl=[(wx,wy-20),(wx+(ex-wx)*.33,wy+80),(wx+(ex-wx)*.7,wy+190),(ex,ey)]; tube(cv,sl,[68*u,84*u,96*u,108*u],ramp((255,112,18)))
    # palm: hull of knuckles to wrist, shaded in layers
    def palm(s,ox,oy,g):
        q=skia.Path(); L=[(K[1][0]-sd*26*u,K[1][1]-4),(K[2][0],K[2][1]-18*u),(K[3][0],K[3][1]-17*u),(K[4][0]+sd*24*u,K[4][1]),(px+sd*90*u,py+70*u),(wx+sd*60*u,wy),(wx-sd*60*u,wy),(px-sd*112*u,py+62*u),(px-sd*104*u,py-6*u)]
        L=[(px+(a-px)*s+ox,py+40+(b-py-40)*s+oy) for a,b in L]; n=len(L); q.moveTo((L[-1][0]+L[0][0])/2,(L[-1][1]+L[0][1])/2)
        for i in range(n): b=L[(i+1)%n]; q.quadTo(*L[i],(L[i][0]+b[0])/2,(L[i][1]+b[1])/2)
        q.close(); cv.drawPath(q,g)
    def onef(f):
        pts,ws=FG[f]; tube(cv,pts,ws,BLKR if f else BLKR); pr=tips[f][2]; c,hi,_=COL[h]
        q=skia.Path(); q.moveTo(*pts[2]); [q.lineTo(*a) for a in pts[3:11]]                                       # chain down the finger
        sc.chain(cv,q,t*(1 if h==0 else 1.1),60+330*pr,9.5*u,rgb(255,240,215),INK,link=(255,120,20))
        tube(cv,pts[10:],[w*1.07 for w in ws[10:]],ORG)                              # orange fingertip cap
        x,y=pts[6]; cv.drawCircle(x,y,ws[6]*.62,P(INK)); cv.drawCircle(x,y,ws[6]*.46,P(rgb(255,112,18))); cv.drawCircle(x-2,y-3,ws[6]*.2,P(rgb(255,214,150)))
        if pr>.05: spr(cv,pts[-1][0],pts[-1][1]-8,60*u,46*u,c,.75*pr)
    onef(0)
    for f in(4,3,2,1): onef(f)
    palm(1.045,0,0,P(INK)); 
    for c,s,o in((rgb(34,30,42),1,0),(rgb(52,47,62),.9,-5),(rgb(74,68,86),.76,-11),(rgb(98,91,112),.55,-18)): palm(s,o*.9,o,P(c,blur=5 if s<1 else 0))
    cv.save(); cv.translate(px-4,py+26*u); cv.rotate(lean*.12+vx*.1); r=62*u                                    # saw blade on the back of the hand
    cv.save(); cv.rotate(t*(90+500*prs)*sd); cv.scale(r,r); cv.drawPath(sc.SAW,P(INK,1,.2)); cv.drawPath(sc.SAW,skia.Paint(AntiAlias=True,Shader=lin(-1,1,[rgb(255,252,246),rgb(196,192,208),rgb(120,114,134)]))); cv.drawCircle(0,0,.62,P(rgb(120,110,130,.7),1,.05)); cv.restore()
    cv.drawCircle(0,0,r*.4,P(INK)); cv.drawCircle(0,0,r*.29,P(rgb(*COL[h][0]))); cv.drawCircle(-r*.08,-r*.1,r*.09,P(rgb(255,255,255,.9))); cv.restore()
    a=math.atan2(ey-wy,ex-wx); cv.save(); cv.translate(wx,wy); cv.rotate(math.degrees(a)-90)                      # cuff strap
    r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-76*u,-26,76*u,30),14,14); cv.drawRRect(r,P(INK,1,10)); cv.drawRRect(r,skia.Paint(AntiAlias=True,Shader=lin(0,0,[rgb(255,196,70),rgb(255,112,18),rgb(150,44,6)],[0,.45,1],-76*u,76*u)))
    q=skia.Path(); q.moveTo(-70*u,2); q.lineTo(70*u,2); sc.chain(cv,q,t,60+300*prs,13*u,rgb(255,246,230),INK); cv.restore()
def frame(cv,t):
    k,bi=beat(t); background(cv,t,k,bi); kw=W/at(pl.SPAN,t); mid=at(pl.MID,t); X=lambda x:540+(x-mid)*kw
    title(cv,t,k); D=hits(t)
    g=skia.Path()
    for o in range(1,10):                                                          # faint lane lines at each C
        x=X(o*7-5+0); y,s=zy(1); g.moveTo(x,YK); g.lineTo(warp(x,s),y)
    cv.drawPath(g,P(rgb(255,255,255,.13),1,2)); tiles(cv,t,X,kw); keys(cv,t,X,kw,D,k)
    e=skia.Path(); e.moveTo(-60,YK); e.lineTo(W+60,YK); act=max(at(pl.H[0]['act'],t),at(pl.H[1]['act'],t))
    spr(cv,540,YK,900,60,(255,90,30),.35+.4*k); sc.chain(cv,e,_tr(t),1.,20,rgb(255,246,226),INK)     # tiles get cut by a running saw chain
    sparks(cv,t,X); hand(cv,t,1,X,kw); hand(cv,t,0,X,kw)
    if t<.35: cv.drawRect(skia.Rect.MakeWH(W,H),P(rgb(0,0,0,1-t/.35)))
    if t>pl.DUR-.5: cv.drawRect(skia.Rect.MakeWH(W,H),P(rgb(0,0,0,min(1,(t-pl.DUR+.5)/.45))))
_v=np.cumsum(380+420*np.maximum(pl.H[0]['act'],pl.H[1]['act']))/pl.SR
_tr=lambda t:at(_v,t)
if __name__=='__main__':
    S=skia.Surface.MakeRaster(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType)); cv=S.getCanvas()
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]]; Z=skia.Surface(540*len(ts),960)
        for i,t in enumerate(ts): frame(cv,t); Z.getCanvas().drawImageRect(S.makeImageSnapshot(),skia.Rect.MakeXYWH(540*i,0,536,960),sc.CUB)
        Z.makeImageSnapshot().save('still.jpg',skia.kJPEG,90)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); o=sys.argv[4]
        e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 19 -maxrate 22M -bufsize 30M -pix_fmt yuv420p -video_track_timescale 15360 tmp_{o}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): cv.clear(0xFF000000); frame(cv,i/FPS); e.stdin.write(S.makeImageSnapshot().tobytes())
        e.stdin.close(); assert e.wait()==0; import os; os.rename('tmp_'+o,o)
