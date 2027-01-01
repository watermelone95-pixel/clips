"""Flying over a sea of clouds at sunset, ray-marched. Original scene."""
import skia,math,numpy as np
SW,SH=390,426
SRC='''uniform float t; uniform float k;
float h(float2 p){p=fract(p*float2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13);}
float n(float2 p){float2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+float2(1,0)),f.x),mix(h(i+float2(0,1)),h(i+float2(1,1)),f.x),f.y);}
float bil(float2 p){float a=n(p);a=1.-abs(a*2.-1.);return a;}
float hgt(float2 p){p*=1.75;float b=n(p*.16)*1.15;float a=(1.-bil(p*.42+3.1))*.62+(1.-bil(p*.95))*.30;return b*.9+a*(.55+b*.5);}
float det(float2 p){p*=1.75;return (1.-bil(p*2.1))*.15+(1.-bil(p*4.3))*.07+n(p*9.)*.03;}
half4 main(float2 q){q*=300./390.;
 float2 uv=float2((q.x-150.)/164.,(128.-q.y)/164.);
 float ro=.035*sin(t*.23);uv=float2(uv.x*cos(ro)-uv.y*sin(ro),uv.x*sin(ro)+uv.y*cos(ro));uv.y+=.012*sin(t*.4);
 float3 rd=normalize(float3(uv.x,uv.y,1.15));float3 sd=normalize(float3(.52,.155,1.15));float sun=max(dot(rd,sd),0.);
 float y=max(rd.y,0.);
 float3 sky=mix(float3(1.,.56,.20),float3(.30,.36,.46),smoothstep(0.,.34,y));sky=mix(sky,float3(.13,.19,.31),smoothstep(.25,.75,y));
 float2 w=rd.xz/(y+.10);w=float2(w.x*.55+w.y*.20,w.y*.55);float c=n(w*float2(1.1,3.2)+float2(t*.05,0.))*.5+n(w*float2(2.6,7.5)+4.+float2(t*.08,0.))*.3+n(w*float2(6.,17.))*.2;
 c=smoothstep(.44,.74,c)*smoothstep(0.,.10,y);float3 cc=mix(float3(.30,.24,.26),float3(1.15,.66,.30),pow(sun,5.));sky=mix(sky,cc,c*.78);
 float s2=pow(sun,900.)*3.+pow(sun,120.)*1.15+pow(sun,18.)*.62+pow(sun,5.)*.30;sky+=(float3(1.,.60,.24)*(s2*.62)+float3(1.,.92,.75)*pow(sun,900.)*2.2)*(1.+.16*k);
 float3 col=sky;
 if(rd.y<.03){
  float3 ro3=float3(t*.30,3.0,t*1.25);float d=0.;float hit=-1.;float3 p=ro3;float st=(ro3.y-2.1)/max(-rd.y,.0125);d=min(st,52.);float dd=.0;
  for(int i=0;i<44;i++){p=ro3+rd*d;float g=p.y-hgt(p.xz);if(g<.004*d){break;}d+=max(g*.62,.010*d);if(d>110.)break;} hit=d;
  if(hit>0.){
   float e=.05+.012*hit;float fa=exp(-hit*.095);float2 P=p.xz;float H=hgt(P)+det(P)*fa;
   float hx=hgt(P+float2(e,0.))+det(P+float2(e,0.))*fa;float hz=hgt(P+float2(0.,e))+det(P+float2(0.,e))*fa;
   float3 N=normalize(float3(H-hx,e*1.25,H-hz));float l=max(dot(N,sd),0.);float rim=pow(max(dot(N,normalize(sd+float3(0.,.35,0.))),0.),3.);
   float top=smoothstep(.55,1.75,H);float3 L=mix(float3(.085,.07,.125),float3(.30,.21,.25),top);
   L+=float3(1.25,.60,.24)*(l*.72+rim*.42)*(.35+1.05*top)*(.75+1.25*pow(sun,3.));L+=float3(.16,.18,.30)*max(N.y,0.)*.38*top;
   L*=mix(.55,1.,smoothstep(.35,1.1,H));
   float3 hz3=mix(float3(.55,.34,.26),float3(1.25,.72,.32),pow(sun,6.));float fog=1.-exp(-hit*hit*.0008);col=mix(L,hz3,clamp(fog,0.,1.));
   float ray=pow(sun,10.);col+=float3(1.,.62,.28)*ray*.30*(.7+.3*n(float2(atan(uv.x-.45,uv.y-.1)*9.,t*.4)));
  }else{col=mix(float3(.55,.34,.26),float3(1.25,.72,.32),pow(sun,6.));}
  col=mix(sky,col,smoothstep(.03,-.012,rd.y+.006*n(float2(uv.x*14.+t*.2,2.))));
 }
 col=col/(1.+col*.28)*1.10;col=mix(float3(dot(col,float3(.3,.59,.11))),col,1.10);return half4(half3(clamp(col,0.,1.)),1);}'''
e=skia.RuntimeEffect.MakeForShader(SRC); E=e[0] if isinstance(e,tuple) else e
S=skia.Surface(SW,SH); CUB=skia.SamplingOptions(skia.CubicResampler.Mitchell())
def sun(t,W,H):
    ro=.035*math.sin(t*.23); x,y=.52,.155-.012*math.sin(t*.4); c,s=math.cos(ro),math.sin(ro); return (150+164*(x*c+y*s))*W/300,(128-164*(y*c-x*s))*H/327.7
def draw(cv,t,k,W,H):
    b=skia.RuntimeShaderBuilder(E); b.setUniform('t',float(t)); b.setUniform('k',float(k)); S.getCanvas().drawPaint(skia.Paint(Shader=b.makeShader())); cv.drawImageRect(S.makeImageSnapshot(),skia.Rect.MakeWH(W,H),CUB)
if __name__=='__main__':
    import time; Z=skia.Surface(1080*2,1184)
    for i,t in enumerate((3.,40.)):
        q=skia.Surface(1080,1184); a=time.time(); draw(q.getCanvas(),t,.3,1080,1184); print(round(time.time()-a,2),'s'); Z.getCanvas().drawImage(q.makeImageSnapshot(),i*1080,0)
    Z.makeImageSnapshot().save('sky.jpg',skia.kJPEG,90)
