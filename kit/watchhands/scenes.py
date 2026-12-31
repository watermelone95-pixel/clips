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

def pool(cv,t,k,u,v):
    s=_u.getCanvas(); up=soft(SKY,t,k); s2=skia.Surface(360,430); c=s2.getCanvas(); c.drawImage(up,0,0); c.scale(1/3,1/3)
    moon(c,540,430,300+14*k,t*26,k); city(c,CITY,t,k,[rgb(38,20,66),rgb(16,10,34)],(255,190,90))
    blit(cv,soft(WATER,t,k,0,s2.makeImageSnapshot().makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LINR)))
    cv.save(); cv.clipRect(skia.Rect.MakeWH(W,751)); moon(cv,540,430,300+14*k,t*26,k); city(cv,CITY,t,k,[rgb(38,20,66),rgb(16,10,34)],(255,190,90)); cv.restore()
    cv.drawRect(skia.Rect.MakeXYWH(0,744,W,15),P(rgb(170,235,235))); cv.drawRect(skia.Rect.MakeXYWH(0,759,W,8),P(rgb(8,50,70)))
    for x in range(-60,1150,64): cv.drawLine(x,640,x,744,P(rgb(12,8,26,.9),1,4))
    for y in(642,690): cv.drawLine(0,y,W,y,P(rgb(12,8,26,.9),1,4))
    rain(cv,t); petals(cv,t,12)
def deep(cv,t,k,u,v):
    blit(cv,soft(DEEP,t,k,1 if v else 0)); 
    if v: chainsaw(cv,470+30*math.sin(t*1.3),560+40*math.sin(t*1.9),.92,-38+8*math.sin(t*1.1),t,k)
    petals(cv,t*.8,30,v=30); bubbles(cv,t)
def red(cv,t,k,u,v):
    blit(cv,soft(SKY,t*1.6,k,1)); moon(cv,540,470,390+30*k,-t*70,k,(255,250,215),(255,170,50)); city(cv,CITY2,t,k,[rgb(92,8,20),rgb(22,3,12)],(255,200,80)); embers(cv,t)
    if v: 
        e=1-(1-min(1,u*2.2))**3; chainsaw(cv,-420+760*e,560,1.0,-24+5*math.sin(t*7),t,k); chainsaw(cv,1500-760*e,900,1.0,180-24+5*math.cos(t*6),t,k,-1)
def manga(cv,t,k,u,v):
    cv.drawColor(rgb(246,242,234)); cv.save(); cv.rotate(18); cv.drawRect(skia.Rect.MakeLTRB(-200,-600,1700,1700),skia.Paint(Shader=DOT,AntiAlias=True,Alphaf=.35)); cv.restore()
    cv.save(); cv.translate(540,540); cv.rotate(t*80); q=430+45*k; cv.scale(q,q); cv.drawPath(SAW,P(rgb(226,20,34))); cv.drawCircle(0,0,.62,P(rgb(12,9,14),1,.02)); cv.drawCircle(0,0,.2,P(rgb(12,9,14))); cv.restore(); speed(cv,t,rgb(12,9,14),90,r0=400-40*k)
    chainsaw(cv,300 if not v else 780,820 if not v else 780,1.16+.06*k,-52 if not v else 232,t,k,1 if not v else -1,True)
    R=random.Random(int(u*4)+v*9)
    for i in range(26): a=R.random()*TAU; r=200+500*R.random()**.6; cv.drawCircle(540+r*math.cos(a),560+r*math.sin(a),4+22*R.random()**3,P(rgb(12,9,14)))
def fest(cv,t,k,u,v):
    blit(cv,soft(SKY,t,k,.25)); 
    for j in range(-3,7):
        i=int(t/.8)*2+j; r=random.Random(i*7+1); firework(cv,90+900*r.random(),130+560*r.random(),t-i*.4,230+170*r.random(),[(255,80,30),(255,40,70),(255,190,60),(60,230,220)][i%4],i)
    city(cv,CITY2,t,k,[rgb(54,16,60),rgb(16,6,26)],(255,190,80)); embers(cv,t,50,up=-.6)
def tunnel(cv,t,k,u,v):
    blit(cv,soft(FIRE,t,k)); 
    for i in range(6,-1,-1):
        z=((i-t*.8)%7)/7; r=60*math.exp(3.2*(1-z)); cv.save(); cv.translate(540,560); cv.rotate((1 if i%2 else -1)*t*60+i*20)
        c=skia.Path().addCircle(0,0,r); chain(cv,c,t if i%2 else -t,500,max(7,r*.115),rgb(255,240,215) if i%2 else rgb(255,120,20),rgb(16,8,14)); cv.restore()
    embers(cv,t,80)
SC=dict(pool=pool,deep=deep,red=red,manga=manga,fest=fest,tunnel=tunnel)
