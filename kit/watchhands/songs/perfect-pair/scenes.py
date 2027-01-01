import skia,math,random,numpy as np
W,SH=1080,1290                    # background area above the keys
TAU=math.tau
C4=skia.Color4f
def rgb(r,g,b,a=1.): return C4(r/255,g/255,b/255,a)
def P(c,style=0,w=1,blend=None,blur=0,**k):
    p=skia.Paint(AntiAlias=True,Color4f=c)
    if style: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join);p.setStrokeCap(skia.Paint.kRound_Cap)
    if blend=='add': p.setBlendMode(skia.BlendMode.kPlus)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def lin(y0,y1,cs,pos=None,x0=0,x1=0): return skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[c if isinstance(c,int) else c.toColor() for c in cs],pos)
NOISE='''uniform float t; uniform float k; uniform float m;
float h(float2 p){p=fract(p*float2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}
float n(float2 p){float2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+float2(1,0)),f.x),mix(h(i+float2(0,1)),h(i+float2(1,1)),f.x),f.y);}
float fb(float2 p){return n(p)*.52+n(p*2.03+7.1)*.27+n(p*4.1+3.7)*.14+n(p*8.3)*.07;}
'''
S=3                               # soft layers are drawn at a third of full size
def fx(body):
    r=skia.RuntimeEffect.MakeForShader(NOISE+body); return r[0] if isinstance(r,tuple) else r
SKY=fx('''half4 main(float2 q){float2 p=q/float2(360,430);float2 a=float2(p.x*1.6,p.y*2.6);
float w=fb(a*1.3+float2(t*.05,0));float c=fb(a*1.9+w*1.5+float2(-t*.16,t*.03));c=smoothstep(.36,.78,c);
float d=distance(p*float2(1,1.19),float2(.5,.40));float g=exp(-d*3.4);
float3 vi=mix(float3(.045,.03,.15),float3(.20,.07,.30),p.y);float3 rd=mix(float3(.16,.0,.03),float3(.85,.10,.03),p.y);
float3 b=mix(vi,rd,m);float3 gl=mix(float3(1.,.42,.12),float3(1.,.62,.15),m);
float3 cl=mix(mix(float3(.30,.13,.42),float3(1.,.50,.22),g*1.2),mix(float3(.30,.02,.03),float3(1.,.42,.08),g+p.y*.5),m);
float3 o=b+gl*g*(.55+.35*k);o=mix(o,cl*(.55+.8*g+.2*k),c*.8);return half4(half3(o),1);}''')
WATER=fx('''uniform shader up; half4 main(float2 q){float2 p=q/float2(360,430);float y=(q.y-250.)/180.; if(y<0.)return up.eval(q);
float z=1./(y+.10);float2 u=float2((p.x-.5)*z*1.7,z*2.6);
float a=fb(u*1.6+float2(t*.5,t*1.1));float b=fb(u*2.6-float2(t*.7,-t*.8));float r=(a+b-1.);
float2 s=float2(q.x+r*70.*(.25+y),250.-(q.y-250.)*1.18+r*60.*(.2+y));
float3 c=float3(up.eval(clamp(s,float2(1,1),float2(358,249))).rgb)*.95;
float cz=abs(n(u*2.2+float2(a*2.2,t*.9))-.5)*2.;cz=pow(1.-cz,7.);
float3 pool=mix(float3(.0,.28,.40),float3(.05,.85,.85),smoothstep(.0,1.,y)*(.45+.2*k));
c=mix(c,pool,.30+.35*y)+float3(.35,.95,.9)*cz*(.20+.5*y+.25*k)+pow(max(r,0.),2.)*float3(1.6,1.0,.6);
return half4(half3(c),1);}''')
DEEP=fx('''half4 main(float2 q){float2 p=q/float2(360,430);float y=p.y;
float2 s=float2(.5+.12*sin(t*.25),-.35);float2 d=p-s;float an=atan(d.x,d.y);
float ray=fb(float2(an*9.+t*.12,t*.18))*fb(float2(an*21.-t*.2,3.));ray=smoothstep(.16,.42,ray)*exp(-y*1.25);
float2 u=float2((p.x-.5)/(y+.16)*1.1,1./(y+.16));float w=n(u*1.7+t*.55+fb(u*2.+t*.4)*2.);float su=pow(1.-abs(w-.5)*2.,5.)*exp(-y*5.5);
float3 c=mix(float3(.02,.46,.56),float3(.03,.04,.20),smoothstep(0.,.95,y));
c+=float3(.40,.95,.90)*ray*(.95+.5*k)+float3(.8,1.,.9)*su*1.4;c+=float3(.0,.15,.18)*fb(p*4.+float2(t*.1,-t*.2))*(1.-y);
c+=float3(1.,.25,.12)*m*exp(-distance(p,float2(.5,.42))*4.)*(.2+.5*k);return half4(half3(c),1);}''')
FIRE=fx('''half4 main(float2 q){float2 p=q/float2(360,430);float2 u=float2(p.x*3.2,p.y*2.6);float y=1.-p.y;
float a=fb(u+float2(0,t*1.5));float b=fb(u*2.+a*2.2+float2(t*.2,t*2.6));float f=b*1.55-y*.95+.12+.14*k;
float3 c=float3(.06,.0,.02);c+=float3(1.,.10,.03)*smoothstep(.12,.55,f);c+=float3(.9,.30,.06)*smoothstep(.45,.85,f);c+=float3(1.,.55,.35)*smoothstep(.8,1.2,f);
c+=float3(.45,.02,.05)*fb(u*.8-float2(t*.2,-t*.3))*.8;return half4(half3(c),1);}''')
_s=skia.Surface(360,430); _u=skia.Surface(360,430)
def soft(e,t,k,m=0,child=None,surf=None):
    b=skia.RuntimeShaderBuilder(e); b.setUniform('t',float(t)); b.setUniform('k',float(k)); b.setUniform('m',float(m))
    if child is not None: b.setChild('up',child)
    s=surf or _s; s.getCanvas().drawPaint(skia.Paint(Shader=b.makeShader())); return s.makeImageSnapshot()
CUB=skia.SamplingOptions(skia.CubicResampler.Mitchell()); LINR=skia.SamplingOptions(skia.FilterMode.kLinear)
def blit(cv,im): cv.drawImageRect(im,skia.Rect.MakeWH(360,430),skia.Rect.MakeWH(W,SH),CUB)

def saw(r,teeth=26,hole=.2):      # circular saw blade
    p=skia.Path()
    for i in range(teeth):
        a=TAU*i/teeth; b=TAU*(i+1)/teeth; q=a+(b-a)*.28
        (p.lineTo if i else p.moveTo)(r*.88*math.cos(a),r*.88*math.sin(a))
        p.lineTo(r*1.04*math.cos(a+.02),r*1.04*math.sin(a+.02)); p.lineTo(r*.985*math.cos(q),r*.985*math.sin(q))
        p.quadTo(r*.86*math.cos(q+.05),r*.86*math.sin(q+.05),r*.88*math.cos(b),r*.88*math.sin(b))
    p.close(); return p
SAW=saw(1)
def moon(cv,x,y,r,rot,k,c0=(255,238,190),c1=(255,128,46)):
    cv.save(); cv.translate(x,y)
    cv.drawCircle(0,0,r*1.05,P(rgb(*c1,.5+.3*k),blur=r*.22,blend='add'))
    cv.rotate(rot); cv.scale(r,r)
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((-.25,-.3),1.5,[rgb(*c0).toColor(),rgb(*c1).toColor(),rgb(120,20,30).toColor()],[0,.62,1])); cv.drawPath(SAW,p)
    for i in range(6):                                                            # expansion slots
        a=TAU*i/6; cv.drawLine(.56*math.cos(a),.56*math.sin(a),.84*math.cos(a+.16),.84*math.sin(a+.16),P(rgb(120,24,30,.75),1,.022)); cv.drawCircle(.55*math.cos(a),.55*math.sin(a),.03,P(rgb(120,24,30,.8)))
    for q in(.36,.44,.72): cv.drawCircle(0,0,q,P(rgb(150,50,40,.25),1,.008))
    cv.drawCircle(0,0,.2,P(rgb(120,22,30,.9))); cv.drawCircle(0,0,.12,P(rgb(*c0))); cv.restore()
def skyline(seed,base,hmin,hmax,wmin,wmax):
    R=random.Random(seed); p=skia.Path(); L=[]; x=-40
    while x<W+40:
        w=R.randint(wmin,wmax); h=R.randint(hmin,hmax); p.addRect(skia.Rect.MakeLTRB(x,base-h,x+w,base+400))
        if R.random()<.5: p.addRect(skia.Rect.MakeLTRB(x+w*.3,base-h-R.randint(12,34),x+w*.62,base-h+2))
        if R.random()<.4: p.addRect(skia.Rect.MakeLTRB(x+w*.8,base-h-R.randint(40,90),x+w*.8+3,base-h))
        for yy in range(int(base-h+14),int(base),24):
            for xx in range(int(x+10),int(x+w-12),20):
                if R.random()<.42: L.append((xx,yy,R.random()))
        x+=w+R.choice([0,0,4,14])
    return p,L
CITY=[skyline(3,760,60,230,60,120),skyline(8,760,30,130,70,150)]; CITY2=[skyline(5,1290,260,640,80,150),skyline(9,1290,120,420,100,190)]
def city(cv,C,t,k,cols,win):
    for i,((p,L),c) in enumerate(zip(C,cols)):
        cv.save(); cv.translate(math.sin(t*.5)*(6+10*i),0); cv.drawPath(p,P(c))
        for x,y,r in L:
            f=.35+.65*(math.sin(t*(1+4*r)+r*40)>-.7); cv.drawRect(skia.Rect.MakeXYWH(x,y,9,13),P(rgb(*(win if r<.8 else (90,240,230)),f*(.55+.45*k)*(.5+.5*i))))
        cv.restore()
def rain(cv,t,n=90,a=.35,ang=.12):
    p=skia.Path()
    for i in range(n):
        r=random.Random(i); z=.4+.6*r.random(); y=((r.random()*1500+t*1900*z)%1500)-100; x=(r.random()*1300-60-(y*ang)); l=70*z; p.moveTo(x,y); p.lineTo(x-l*ang,y+l)
    cv.drawPath(p,P(rgb(190,230,255,a),1,2.4))
def embers(cv,t,n=70,c=(255,150,50),up=1,seed=0):
    for i in range(n):
        r=random.Random(i+seed*999); z=.3+.7*r.random(); y=(r.random()*1400-up*t*260*z)%1400-50; x=r.random()*1080+40*math.sin(t*2*z+i); s=2+5*z*r.random()
        cv.drawCircle(x,y,s*2.4,P(rgb(*c,.18*z),blend='add')); cv.drawCircle(x,y,s,P(rgb(255,235,180,.9*z),blend='add'))
def bubbles(cv,t,n=60):
    for i in range(n):
        r=random.Random(i+50); z=r.random()**2; y=1400-((r.random()*1500+t*(150+330*z))%1500); x=r.random()*1080+math.sin(t*2.2+i)*18; s=5+30*z
        cv.drawCircle(x,y,s,P(rgb(170,255,250,.12))); cv.drawCircle(x,y,s,P(rgb(200,255,250,.55),1,1.6+z)); cv.drawArc(skia.Rect.MakeLTRB(x-s*.7,y-s*.7,x+s*.7,y+s*.7),190,60,False,P(rgb(255,255,255,.9),1,2+2*z))
PET=skia.Path(); PET.moveTo(0,-1); PET.cubicTo(.9,-.6,.7,.6,0,1); PET.cubicTo(-.7,.6,-.9,-.6,0,-1)
def petals(cv,t,n=26,c=((230,30,50),(255,90,80)),v=60):
    for i in range(n):
        r=random.Random(i+7); z=.4+.6*r.random(); y=(r.random()*1500+t*v*z*2)%1500-100; x=(r.random()*1300+t*40*z+50*math.sin(t+i))%1200-60
        cv.save(); cv.translate(x,y); cv.rotate(t*70*z+i*50); cv.scale(20*z*(.35+.65*abs(math.sin(t*1.7+i))),24*z); cv.drawPath(PET,P(rgb(*c[i%2],.95))); cv.restore()
def bladepath(L,h): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-h*.5,-h/2,L,h/2),h/2,h/2))
def chain(cv,path,t,v,s,col,edge,link=(70,66,76)):     # moving saw chain along any path
    m=skia.PathMeasure(path,False); L=m.getLength(); n=max(1,round(L/(s*1.9))); st=L/n; T=skia.Path(); K=skia.Path(); D=[]
    for i in range(n+1):
        d=(i*st+t*v)%L; po,tg=m.getPosTan(d); a=math.atan2(tg.y(),tg.x()); c,q=math.cos(a),math.sin(a)
        f=lambda u,w:(po.x()+u*c-w*q,po.y()+u*q+w*c)
        T.moveTo(*f(-s*.75,-s*.25)); T.lineTo(*f(-s*.35,-s*1.15)); T.lineTo(*f(s*.62,-s*.86)); T.lineTo(*f(s*.42,-s*.2)); T.close()
        D.append(f(0,0))
    cv.drawPath(path,P(rgb(18,14,20),1,s*1.0)); cv.drawPath(path,P(rgb(*link),1,s*.55))
    cv.drawPath(T,P(edge,1,s*.22)); cv.drawPath(T,P(col))
    for d in D: cv.drawCircle(*d,s*.17,P(rgb(20,16,22)))
def chainsaw(cv,x,y,sc,rot,t,k,flip=1,mono=False):     # original machine: engine block + bar
    ink=rgb(14,10,18); O=(235,235,235) if mono else (255,112,18); O2=(120,120,120) if mono else (178,48,8); st=P(ink,1,13)
    cv.save(); cv.translate(x+math.sin(t*95)*4*sc,y+math.cos(t*83)*4*sc); cv.scale(sc,sc*flip); cv.rotate(rot*flip)
    hb=skia.Path(); hb.moveTo(-300,-60); hb.cubicTo(-440,-70,-440,110,-290,100); cv.drawPath(hb,P(ink,1,60)); cv.drawPath(hb,P(rgb(52,48,60),1,36))
    fr=skia.Path(); fr.moveTo(-200,-90); fr.cubicTo(-190,-230,-10,-230,10,-90); cv.drawPath(fr,P(ink,1,48)); cv.drawPath(fr,P(rgb(62,58,72),1,26))
    b=bladepath(700,120); g=skia.Paint(AntiAlias=True,Shader=lin(-60,60,[rgb(250,250,255),rgb(150,150,168),rgb(84,82,100)])); cv.drawPath(b,st); cv.drawPath(b,g)
    for u in(150,300,450): cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(u,-15,86,30),15,15),P(rgb(40,34,48)))
    cv.drawCircle(640,0,30,P(ink)); cv.drawCircle(640,0,17,P(rgb(210,210,220)))
    chain(cv,b,t,900+700*k,34,rgb(255,246,230),ink)
    bd=skia.Path(); bd.moveTo(-320,-95); bd.lineTo(30,-112); bd.quadTo(90,-100,92,-30); bd.lineTo(80,110); bd.lineTo(-270,125); bd.quadTo(-345,60,-320,-95); bd.close()
    cv.drawPath(bd,st); cv.drawPath(bd,skia.Paint(AntiAlias=True,Shader=lin(-110,125,[rgb(*[min(255,c+30) for c in O]),rgb(*O),rgb(*O2)],[0,.45,1])))
    for i in range(5): cv.drawLine(-265+i*30,-40,-275+i*30,62,P(ink,1,11))
    cv.drawCircle(-20,10,62,P(ink)); cv.drawCircle(-20,10,49,P(rgb(230,226,232) if mono else rgb(255,206,64)))
    cv.save(); cv.translate(-20,10); cv.rotate(t*700); [cv.drawLine(0,0,40*math.cos(TAU*i/5),40*math.sin(TAU*i/5),P(ink,1,9)) for i in range(5)]; cv.restore()
    cv.drawLine(-300,-74,10,-88,P(rgb(255,255,255,.65),1,8)); cv.restore()
def firework(cv,x,y,a,R,c,seed):
    if not 0<a<1.7: return
    r=random.Random(seed); e=1-math.exp(-a*4.2); al=max(0,1-a/1.6)**1.1
    cv.drawCircle(x,y,R*.9,P(rgb(*c,.38*al*math.exp(-a*2)),blur=R*.3,blend='add'))
    for ring in(1,.66,.33):
        n=int(34*ring+8); p=skia.Path()
        for i in range(n):
            q=TAU*i/n+r.random()*.12; rr=R*ring*e*(.92+.16*r.random()); s=max(.0,1-.32*al-.1); g=a*a*70
            p.moveTo(x+rr*s*math.cos(q),y+rr*s*math.sin(q)+g*.7); p.lineTo(x+rr*math.cos(q),y+rr*math.sin(q)+g)
        cv.drawPath(p,P(rgb(*c,al),1,7,blend='add')); cv.drawPath(p,P(rgb(255,245,210,al),1,2.6,blend='add'))
def speed(cv,t,c,n=70,cx=540,cy=520,r0=330,seed=0):
    R=random.Random(int(t*15)+seed); p=skia.Path()
    for i in range(n):
        a=TAU*(i+R.random())/n; r=r0*(1+.7*R.random()); w=.004+.018*R.random()
        p.moveTo(cx+r*math.cos(a),cy+r*math.sin(a)); p.lineTo(cx+1500*math.cos(a-w),cy+1500*math.sin(a-w)); p.lineTo(cx+1500*math.cos(a+w),cy+1500*math.sin(a+w)); p.close()
    cv.drawPath(p,P(c))
_dot=skia.Surface(26,26); _dot.getCanvas().drawCircle(6.5,6.5,5.6,P(rgb(10,8,12))); _dot.getCanvas().drawCircle(19.5,19.5,5.6,P(rgb(10,8,12))); DOT=_dot.makeImageSnapshot().makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,LINR)


INKC=rgb(26,12,24); HRT=skia.Path(); HRT.moveTo(0,.9); HRT.cubicTo(-1.5,-.1,-.8,-1.1,0,-.35); HRT.cubicTo(.8,-1.1,1.5,-.1,0,.9); HRT.close()
def heart(cv,x,y,s,c,ink=0,rot=0):
    cv.save(); cv.translate(x,y); cv.rotate(rot); cv.scale(s,s)
    if ink: cv.drawPath(HRT,P(INKC,1,ink/s*2))
    cv.drawPath(HRT,P(c)); cv.restore()
def poly(*a):
    p=skia.Path(); p.moveTo(*a[0]); [p.lineTo(*q) for q in a[1:]]; p.close(); return p
def shape(cv,p,c0,c1=None,ink=12,box=None):
    if ink: cv.drawPath(p,P(INKC,1,ink))
    b=p.getBounds(); cv.drawPath(p,skia.Paint(AntiAlias=True,Shader=lin(b.top(),b.bottom(),[c0,c1 or c0])))
def rr(x,y,w,h,r=8): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r))
def glowc(cv,x,y,r,c,a): cv.drawCircle(x,y,r,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r,[rgb(*c,a).toColor(),rgb(*c,a*.3).toColor(),rgb(*c,0).toColor()],[0,.4,1])))
def disc(cv,x,y,r,k):
    glowc(cv,x,y,r*2.1,(255,170,110),.42+.15*k); cv.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x-r*.3,y-r*.3),r*1.6,[rgb(255,250,226).toColor(),rgb(255,214,150).toColor(),rgb(240,150,110).toColor()],[0,.6,1])))
    for a,b,q in((-.35,-.1,.17),(.2,.3,.22),(.35,-.35,.12)): cv.drawCircle(x+a*r,y+b*r,q*r,P(rgb(232,160,110,.35)))
def bulbs(cv,pts,t,k,n=11):
    p=skia.Path(); p.moveTo(*pts[0])
    for a,b in zip(pts,pts[1:]): p.quadTo((a[0]+b[0])/2,max(a[1],b[1])+70,*b)
    cv.drawPath(p,P(INKC,1,5)); m=skia.PathMeasure(p,False); L=m.getLength()
    for i in range(n*(len(pts)-1)):
        q,_=m.getPosTan(L*(i+.5)/(n*(len(pts)-1))); f=.65+.35*math.sin(t*2.4+i*2.3)+.2*k; glowc(cv,q.x(),q.y()+12,46,(255,170,70),.55*f); cv.drawCircle(q.x(),q.y()+12,11,P(INKC)); cv.drawCircle(q.x(),q.y()+12,8,P(rgb(255,226,150)))
def cat(cv,x,y,s,c,c2,t,i,k,back=True,side=1):          # sitting cat; tails of the pair meet in a heart
    cv.save(); cv.translate(x,y); cv.scale(s,s*(1+.012*math.sin(t*2.2+i))); d=tuple(int(v*.72) for v in c)
    b=skia.Path(); b.moveTo(-96,0); b.cubicTo(-120,-120,-70,-200,-46,-236); b.lineTo(46,-236); b.cubicTo(70,-200,120,-120,96,0); b.quadTo(0,22,-96,0); b.close(); shape(cv,b,rgb(*c),rgb(*d),14)
    if not back:
        o=skia.Path().addOval(skia.Rect.MakeXYWH(-42,-190,84,130)); cv.drawPath(o,P(rgb(*c2)))
        for q in(-1,1): shape(cv,skia.Path().addOval(skia.Rect.MakeXYWH(q*34-28,-26,56,34)),rgb(*c2),None,8)
    cv.translate(0,-262-5*k); cv.rotate((9 if i else -9)+4*math.sin(t*1.94+i*3.14)); 
    for q in(-1,1):
        e=poly((q*74,-18),(q*70,-98),(q*16,-62)); e2=poly((q*64,-34),(q*62,-78),(q*32,-58)); shape(cv,e,rgb(*c),None,14); cv.drawPath(e2,P(rgb(255,160,150) if not back else rgb(*d)))
    h=skia.Path().addOval(skia.Rect.MakeXYWH(-84,-72,168,140)); shape(cv,h,rgb(*c),rgb(*[int(v*.86) for v in c]),14)
    for q in(-1,1): cv.drawPath(poly((q*66,-30),(q*68,-80),(q*24,-60)),P(rgb(*c)))
    if back: 
        for q in(-14,0,14): cv.drawLine(q,-66,q*.8,-38,P(rgb(*d),1,7))
    else:
        for q in(-1,1):
            cv.drawArc(skia.Rect.MakeXYWH(q*36-17,-14,34,30),200,140,False,P(INKC,1,7)); cv.drawCircle(q*54,24,13,P(rgb(255,120,120,.55)))
            for j in(0,1): cv.drawLine(q*50,20+j*12,q*104,12+j*22,P(INKC,1,4))
            cv.drawArc(skia.Rect.MakeXYWH(q*10-10,16,20,20),10,160,False,P(INKC,1,5))
        cv.drawPath(poly((-9,10),(9,10),(0,20)),P(rgb(240,100,110)))
    cv.restore()
OR,CR,CR2,ORB=(244,146,62),(246,232,214),(255,250,240),(255,232,205)
def pairc(cv,x,y,s,t,k,back):
    cat(cv,x-96*s,y,s,OR,ORB,t,0,k,back,1); cat(cv,x+96*s,y,s,CR,CR2,t,1,k,back,-1)
    if back:                                                             # the two tails make one heart
        cv.save(); cv.translate(x,y-4*s); cv.scale(s,s)
        for sd,c in((-1,OR),(1,CR)):
            q=skia.Path(); w=5*math.sin(t*1.9); q.moveTo(sd*92,-8); q.quadTo(sd*40,2,sd*4,-16); q.cubicTo(sd*(118+w),-86,sd*(104+w),-190,sd*46,-182); q.quadTo(sd*16,-176,sd*12,-140)
            cv.drawPath(q,P(INKC,1,42)); cv.drawPath(q,P(rgb(*c),1,25))
        cv.restore()
def mug(cv,x,y,s,c,t):
    cv.save(); cv.translate(x,y); cv.scale(s,s)
    for i in(-1,0,1):
        p=skia.Path(); p.moveTo(i*22,-96); [p.quadTo(i*22+18*math.sin(t*2+i+j*1.6),-116-j*34,i*22+8*math.sin(t*1.7+i+j),-132-j*34) for j in range(4)]; cv.drawPath(p,P(rgb(255,245,235,.38),1,11,blur=4))
    h=skia.Path().addOval(skia.Rect.MakeXYWH(34,-72,56,52)); cv.drawPath(h,P(INKC,1,30)); cv.drawPath(h,P(rgb(*c),1,15)); shape(cv,rr(-52,-90,104,92,18),rgb(*[min(255,v+24) for v in c]),rgb(*[int(v*.74) for v in c]),12); heart(cv,0,-46,20,rgb(255,240,220)); cv.restore()
def plant(cv,x,y,s,t,c=(204,98,70)):
    cv.save(); cv.translate(x,y); cv.scale(s,s)
    for i in range(9):
        a=(i-4)*.33+.05*math.sin(t*1.2+i); L=150-10*abs(i-4); cv.save(); cv.translate(0,-70); cv.rotate(math.degrees(a)); p=skia.Path(); p.moveTo(0,0); p.quadTo(-34,-L*.6,0,-L); p.quadTo(34,-L*.6,0,0); shape(cv,p,rgb(110,176,104),rgb(52,112,82),11); cv.drawLine(0,-8,0,-L*.8,P(rgb(36,84,66),1,4)); cv.restore()
    shape(cv,poly((-52,-76),(52,-76),(38,8),(-38,8)),rgb(*c),rgb(*[int(v*.7) for v in c]),12); cv.restore()
def snow(cv,t,n=90):
    for i in range(n):
        r=random.Random(i); z=.35+.65*r.random(); y=(r.random()*1400+t*150*z)%1400-40; x=(r.random()*1140+40*math.sin(t*z+i))%1140-30; cv.drawCircle(x,y,9*z,P(rgb(255,255,255,.55+.4*z)))
def floaty(cv,t,n=16,c=((255,96,110),(255,170,70))):
    for i in range(n):
        r=random.Random(i+31); z=.4+.6*r.random(); y=1380-((r.random()*1500+t*95*z)%1500); x=r.random()*1080+34*math.sin(t*1.1+i); heart(cv,x,y,17*z,rgb(*c[i%2],.85),0,14*math.sin(t+i))
PLNK=[(150,86,58),(138,76,52)]
def window(cv,t,k,u,v):
    blit(cv,soft(SKY,t*.6,k)); disc(cv,730,300,120,k); city(cv,[(CITY[0][0],CITY[0][1]),(CITY[1][0],CITY[1][1])],t,k,[rgb(60,40,92),rgb(34,22,58)],(255,196,96))
    cv.save(); cv.translate(0,160); city(cv,CITY,t+9,k,[rgb(44,28,70),rgb(24,14,42)],(255,180,90)); cv.restore(); rain(cv,t*.7,70,.3,.06)
    for i in range(16):                                                              # drops sliding on the glass
        r=random.Random(i+5); x=90+900*r.random(); y=(r.random()*1000+t*(40+90*r.random()))%1000; cv.drawLine(x,y-50,x,y,P(rgb(220,235,255,.2),1,6)); cv.drawCircle(x,y,8,P(rgb(235,245,255,.6)))
    F0,F1=rgb(255,226,190),rgb(214,150,108)
    for x in(520,): shape(cv,rr(x,0,40,960,4),F0,F1)
    shape(cv,rr(0,470,W,36,4),F0,F1); shape(cv,rr(-30,930,1140,64,14),rgb(236,120,88),rgb(188,70,56)); shape(cv,rr(-30,990,1140,400,6),rgb(158,90,60),rgb(92,46,40))
    for i in range(4): shape(cv,rr(30+i*265,1046,225,300,10),rgb(172,102,68),rgb(116,60,48),8)
    for sd in(-1,1):
        x0=0 if sd<0 else W; p=skia.Path(); p.moveTo(x0-sd*-40,-20); p.lineTo(x0-sd*230,-20); p.cubicTo(x0-sd*(200+8*math.sin(t)),340,x0-sd*90,560,x0-sd*70,700); p.cubicTo(x0-sd*120,820,x0-sd*150,900,x0-sd*165,985); p.lineTo(x0+sd*40,985); p.close(); shape(cv,p,rgb(248,178,112),rgb(204,98,72),13)
        for j in range(1,4): q=skia.Path(); q.moveTo(x0-sd*(230-j*56),0); q.cubicTo(x0-sd*(190-j*48),340,x0-sd*(80-j*16),560,x0-sd*(60-j*14),700); cv.drawPath(q,P(rgb(170,76,58,.7),1,7))
        shape(cv,rr(x0-sd*52-48,680,96,34,15),rgb(255,214,120),None,10)
    pairc(cv,540,948,1.28 if not v else 1.75,t,k,True); mug(cv,235,940,.9,(226,84,92),t); mug(cv,850,940,.9,(246,170,76),t+3); bulbs(cv,[(-30,40),(360,30),(720,30),(1110,40)],t,k)
def lake(cv,t,k,u,v):
    up=soft(SKY,t*.6,k); s2=skia.Surface(360,430); c=s2.getCanvas(); c.drawImage(up,0,0); c.scale(1/3,1/3); disc(c,600,330,170,k)
    M1=skia.Path(); M1.moveTo(-20,760)
    for i,h in enumerate((520,600,440,590,500,620,470,600,540)): M1.lineTo(i*138-20,h)
    M1.lineTo(1100,760); M1.close(); c.drawPath(M1,P(rgb(74,50,110)))
    blit(cv,soft(WATER,t*.55,k*.6,0,s2.makeImageSnapshot().makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LINR)))
    cv.save(); cv.clipRect(skia.Rect.MakeWH(W,751))
    for i in range(70): r=random.Random(i+3); cv.drawCircle(1080*r.random(),520*r.random(),2+3*r.random(),P(rgb(255,244,214,.4+.6*abs(math.sin(t*1.3+i)))))
    disc(cv,600,330,170,k); shape(cv,M1,rgb(98,66,136),rgb(58,40,92),10); cv.restore()
    def pine(x,y,s):
        cv.save(); cv.translate(x,y); cv.scale(s,s); shape(cv,rr(-14,-30,28,60,4),rgb(94,56,50))
        for j in range(4): w=120-j*24; yy=-20-j*78; shape(cv,poly((-w,yy),(0,yy-130),(w,yy)),rgb(66+j*8,128+j*10,116),rgb(32,72,78),11)
        cv.restore()
    for x,y,s in((70,800,1.05),(210,770,.7),(1010,800,1.1),(880,768,.68)): pine(x+4*math.sin(t+x),y,s)
    dk=poly((330,960),(750,960),(960,1420),(120,1420)); shape(cv,dk,rgb(186,112,74),rgb(116,62,50),13)
    for j in range(1,6): y=960+j*62; w=210+j*31; cv.drawLine(540-w,y,540+w,y,P(INKC,1,6))
    pairc(cv,540,1075,1.32 if not v else 1.7,t,k,True); mug(cv,330,1130,.95,(226,84,92),t); shape(cv,rr(716,1060,64,92,14),rgb(255,214,120),rgb(246,150,60),11); glowc(cv,748,1105,190,(255,160,60),.55+.2*k)
    for i in range(26): r=random.Random(i+70); glowc(cv,1080*r.random()+50*math.sin(t*.7+i),480+640*r.random()+30*math.cos(t*.9+i),24,(220,255,130),max(0,math.sin(t*1.6+i*1.9))*.95)
    bulbs(cv,[(-30,120),(540,60),(1110,120)],t,k,14)
def hearth(cv,t,k,u,v):
    cv.drawColor(rgb(112,60,78)); 
    for i in range(0,1080,108): cv.drawRect(skia.Rect.MakeXYWH(i,0,54,1290),P(rgb(124,68,84)))
    for i in range(9):
        for j in range(3): heart(cv,27+i*135+(j%2)*54,70+j*130,13,rgb(150,86,98))
    shape(cv,rr(120,500,840,900,10),rgb(196,96,74),rgb(132,56,54),14)
    for j in range(9):
        for i in range(-1,7): 
            x=132+i*140+(j%2)*70; a,b=max(132,x),min(948,x+128)
            if b-a>14: cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(a,514+j*88,b,514+j*88+76),8,8),P(rgb(*[(212,108,80),(188,88,68),(224,126,92)][(i*3+j*5+9)%3])))
    o=skia.Path(); o.moveTo(250,1300); o.lineTo(250,850); o.cubicTo(250,640,830,640,830,850); o.lineTo(830,1300); o.close(); cv.drawPath(o,P(INKC,1,22)); cv.save(); cv.clipPath(o,True); cv.save(); cv.translate(200,650); cv.scale(.64,.56); blit(cv,soft(FIRE,t*.8,.5+k*.6)); cv.restore(); cv.restore()
    for x,y,a in((400,1110,8),(500,1090,-10),(430,1050,3)): cv.save(); cv.translate(x,y); cv.rotate(a); shape(cv,rr(-90,-6,400,62,30),rgb(168,96,62),rgb(96,50,42),12); cv.restore()
    glowc(cv,540,960,620,(255,130,50),.34+.16*k); shape(cv,rr(60,440,960,76,12),rgb(176,104,68),rgb(116,62,48),14)
    for x,h in((150,120),(230,84),(900,104)): shape(cv,rr(x-24,440-h,48,h,8),rgb(255,240,214),rgb(236,196,160),11); f=skia.Path(); w=4*math.sin(t*9+x); f.moveTo(x-13,436-h); f.quadTo(x-16+w,404-h,x+w,376-h); f.quadTo(x+17+w,404-h,x+13,436-h); f.close(); glowc(cv,x,404-h,110,(255,160,60),.6+.2*k); cv.drawPath(f,P(rgb(255,206,90)))
    shape(cv,rr(420,190,240,250,10),rgb(236,180,116),rgb(190,120,76),13); cv.drawRect(skia.Rect.MakeXYWH(448,218,184,194),P(rgb(255,236,208))); heart(cv,540,312,62+6*k,rgb(236,76,92),7)
    shape(cv,rr(-30,1150,1140,260,4),rgb(172,102,68),rgb(116,60,48),13); [cv.drawLine(0,1150+q,W,1150+q,P(INKC,1,5)) for q in(46,100)]; glowc(cv,540,1180,420,(255,140,60),.28+.1*k)
    shape(cv,skia.Path().addOval(skia.Rect.MakeXYWH(130,1165,820,110)),rgb(110,160,138),rgb(66,108,104),13)
    if v: pairc(cv,540,1226,1.22,t,k,False)
    else: mug(cv,300,1230,1.05,(226,84,92),t); mug(cv,780,1230,1.05,(246,170,76),t+2)
    embers(cv,t*.6,34)
def vinyl(cv,t,k,u,v):
    cv.drawColor(rgb(250,234,210)); cv.save(); cv.rotate(18); cv.drawRect(skia.Rect.MakeLTRB(-200,-600,1700,1700),skia.Paint(Shader=DOT,AntiAlias=True,Alphaf=.16)); cv.restore()
    for i in range(18):
        a=TAU*i/18+t*.12
        if i%2: cv.drawPath(poly((540,600),(540+1600*math.cos(a),600+1600*math.sin(a)),(540+1600*math.cos(a+TAU/18),600+1600*math.sin(a+TAU/18))),P(rgb(250,176,130,.55)))
    r=470+16*k; cv.save(); cv.translate(540,600); cv.drawCircle(14,20,r,P(rgb(90,30,40,.35))); cv.drawCircle(0,0,r+8,P(INKC)); cv.drawCircle(0,0,r,P(rgb(44,28,46)))
    for i in range(9): cv.drawCircle(0,0,r*(.44+.06*i),P(rgb(92,66,92),1,3))
    cv.rotate(t*110); sw=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeSweep(0,0,[rgb(255,220,190,0).toColor(),rgb(255,220,190,.34).toColor(),rgb(255,220,190,0).toColor(),rgb(255,220,190,.34).toColor(),rgb(255,220,190,0).toColor()])); cv.drawCircle(0,0,r*.98,sw)
    cv.drawCircle(0,0,r*.36+7,P(INKC)); cv.drawCircle(0,0,r*.36,P(rgb(*((238,84,92) if v else (246,150,62))))); heart(cv,0,2,r*.20,rgb(255,240,220),6); cv.drawCircle(0,0,12,P(INKC)); cv.restore()
    a=skia.Path(); a.moveTo(1010,110); a.quadTo(1030,420,860,640); cv.drawPath(a,P(INKC,1,44)); cv.drawPath(a,P(rgb(236,214,196),1,24)); shape(cv,rr(812,620,86,60,12),rgb(246,170,76),None,12); cv.drawCircle(1010,110,60,P(INKC)); cv.drawCircle(1010,110,46,P(rgb(236,214,196)))
    for i in range(7): r_=random.Random(i); q=(t*.35+r_.random())%1; x=140+800*r_.random(); y=1150-1000*q; cv.save(); cv.translate(x+30*math.sin(t+i),y); cv.rotate(14*math.sin(t*2+i)); al=math.sin(q*3.14); c=rgb(*[(238,84,92),(246,150,62)][i%2],al); [ (cv.drawCircle(d,0,17,P(c)),cv.drawLine(d+14,0,d+14,-62,P(c,1,7))) for d in(0,46)]; cv.drawLine(14,-62,60,-62,P(c,1,13)); cv.restore()
def cafe(cv,t,k,u,v):
    blit(cv,soft(SKY,t*.5,k,.12)); disc(cv,880,190,84,k)
    def house(x,w,y,c,c2,wn):
        shape(cv,rr(x,y,w,1400-y,4),rgb(*c),rgb(*c2),13); shape(cv,poly((x-34,y+6),(x+w/2,y-150),(x+w+34,y+6)),rgb(110,64,90),rgb(80,44,70),13); s=skia.Path(); s.moveTo(x-44,y+14); s.lineTo(x+w/2,y-164); s.lineTo(x+w+44,y+14); cv.drawPath(s,P(INKC,1,38)); cv.drawPath(s,P(rgb(250,246,255),1,24))
        for a,b in wn: shape(cv,rr(x+a,b,84,108,8),rgb(255,216,130),rgb(250,160,70),11); cv.drawLine(x+a+42,b,x+a+42,b+108,P(INKC,1,7)); cv.drawLine(x+a,b+52,x+a+84,b+52,P(INKC,1,7)); glowc(cv,x+a+42,b+54,130,(255,160,60),.35+.12*k); shape(cv,rr(x+a-10,b+108,104,18,8),rgb(250,246,255),None,8)
    house(-90,330,420,(122,136,186),(84,90,140),((60,500),(190,500),(60,700))); house(850,330,400,(160,112,166),(112,74,130),((40,480),(160,480),(40,690))); house(200,680,390,(222,130,94),(170,80,72),((110,430),(300,430),(486,430)))
    shape(cv,rr(250,690,400,330,10),rgb(255,214,130),rgb(248,156,74),14)
    for j in(0,1): 
        cv.drawRect(skia.Rect.MakeXYWH(262,790+j*100,376,10),P(rgb(170,84,60)))
        for i in range(9): h=30+(i*17+j*9)%34; cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(274+i*40,790+j*100-h,28,h),5,5),P(rgb(*[(226,84,92),(110,160,138),(255,246,226),(124,72,96)][(i+j)%4])))
    glowc(cv,450,850,420,(255,160,70),.4+.15*k); shape(cv,rr(700,720,140,320,10),rgb(98,150,130),rgb(60,104,100),13); shape(cv,rr(726,750,88,130,8),rgb(255,214,130),None,8); heart(cv,770,812,24,rgb(236,76,92))
    for i in range(12): shape(cv,poly((226+i*52,640),(278+i*52,640),(272+i*55-12,720),(218+i*55-12,720)),rgb(*((255,240,220) if i%2 else (232,84,84))),None,7); cv.drawCircle(238+i*55,720,27,P(rgb(*((255,240,220) if i%2 else (232,84,84)))))
    g=skia.Path(); g.moveTo(-30,1060); g.cubicTo(300,1020,760,1080,1110,1030); g.lineTo(1110,1420); g.lineTo(-30,1420); g.close(); shape(cv,g,rgb(244,238,255),rgb(188,176,226),12)
    shape(cv,rr(286,1080,360,40,10),rgb(186,112,74),None,12); [shape(cv,rr(x,1116,28,70,4),rgb(116,62,50),None,10) for x in(310,594)]; pairc(cv,466,1088,1.05 if not v else 1.3,t,k,False); mug(cv,250,1200,1,(226,84,92),t); mug(cv,690,1200,1,(246,170,76),t+2)
    shape(cv,rr(926,560,26,640,6),rgb(70,50,84),None,11); shape(cv,rr(894,450,90,116,14),rgb(255,230,160),rgb(255,180,90),12); glowc(cv,939,508,300,(255,170,80),.6+.2*k); bulbs(cv,[(-30,300),(200,360),(880,360),(1110,300)],t,k,8); snow(cv,t)
def hearts(cv,t,k,u,v):
    blit(cv,soft(DEEP,t*.5,k,1)); cv.drawRect(skia.Rect.MakeWH(W,SH),P(rgb(250,120,96,.62)))
    for r,i in sorted(((40*math.exp(3.5*(1-((i-t*.55)%8)/8)),i) for i in range(8)),reverse=True):
        j=i%2; heart(cv,540,590,r,rgb(*((255,232,206) if j else (240,92,92) if i%4 else (250,160,84))),12+r*.02,3*math.sin(t+i))
    floaty(cv,t,20,((255,250,235),(255,206,120)))
SC=dict(window=window,lake=lake,hearth=hearth,vinyl=vinyl,cafe=cafe,hearts=hearts)
