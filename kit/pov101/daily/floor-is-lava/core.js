import * as T from 'three';
import {INK,cv,rnd,person,goose} from './draw.js';
import {U,W3,loadSkies,sky,dotT,dustT} from './world.js';
export {T,cv,rnd,INK,U};
export const W=1080,H=1920,IK=+(window.IK||1),IW=Math.round(W*IK),IH=Math.round(H*IK);
export const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});
R.setSize(IW,IH,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
export const tex=(w,h,f,rx,ry)=>{const c=cv(w,h);f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;if(rx){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry||rx)}return t};
const blobT=tex(128,128,(c)=>{const g=c.createRadialGradient(64,64,4,64,64,62);g.addColorStop(0,'rgba(20,5,25,.8)');g.addColorStop(1,'rgba(20,5,25,0)');c.fillStyle=g;c.fillRect(0,0,128,128)});
const blob=(r,to)=>{const m=new T.Mesh(new T.PlaneGeometry(r*2,r*1.1),new T.MeshBasicMaterial({map:blobT,transparent:true,depthWrite:false}));m.rotation.x=-Math.PI/2;m.position.y=.04;to.add(m);return m};
// actor = drawn canvas on a card that turns to the camera
// pose keys: a.acts=[[time,{armL,armR,expr,look,tilt,...}],...]. Each change springs past its mark and settles.
const DEF={armL:[190,650],armR:[450,650],bendL:.2,bendR:-.2,look:[0,0],tilt:0,lean:0,turn:0,neck:0,headRot:0,eat:0,squash:0,hatUp:0,push:0,dip:0,shake:0,up:0,belly:0,snow:0,honk:0,flap:0,spin:0,one:0,seat:0,buff:0};
const spr=x=>x<=0?0:1-Math.exp(-x*13)*Math.cos(x*17);
function acted(a,lt){if(!a.acts)return a.p;const q={...a.p};let last=-9;for(const[at,o]of a.acts){if(lt<at)break;const k=spr(lt-at);last=at;for(const n in o){const v=o[n],f=q[n]??DEF[n];if(typeof v==='number'&&typeof f==='number')q[n]=f+(v-f)*k;else if(n==='rate'){if(v!==q.rate){q.rate=v;q.rt=at}}else if(Array.isArray(v)&&Array.isArray(f))q[n]=v.map((e,i)=>f[i]+(e-f[i])*k);else q[n]=v}}
  const d=lt-last,w=Math.exp(-d*7);if(d<1){q.squash=(q.squash||0)+Math.sin(d*20)*w*.75;q.hatTilt=(q.hatTilt??-.05)-Math.sin(d*17)*w*.16;q.hatUp=(q.hatUp||0)+Math.max(0,Math.sin(d*14))*w*22;q.tilt=(q.tilt||0)+Math.sin(d*15-.8)*w*.05}return q}
// characters: harder contrast and richer colour, so they stand clear of the world
export const RIM={rd:{value:new T.Vector2(1,.5)},rc:{value:new T.Vector3(1,.8,.4)},ra:{value:.9}};
const punch=m=>{m.onBeforeCompile=s=>{Object.assign(s.uniforms,RIM);s.fragmentShader='uniform vec2 rd;uniform vec3 rc;uniform float ra;\n'+s.fragmentShader;s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  {vec3 k=pow(max(diffuseColor.rgb,0.),vec3(.4545));k=mix(k,k*k*(3.-2.*k),.46);float l=dot(k,vec3(.3,.59,.11));k=mix(vec3(l),k,1.28);k=clamp(k*1.05,0.,1.);diffuseColor.rgb=pow(k,vec3(2.2));}`).replace('#include <opaque_fragment>',`{vec2 o=rd*vec2(sign(dFdx(vMapUv.x)),1.)*.0052;float e=1.-texture2D(map,vMapUv+o).a,e2=1.-texture2D(map,vMapUv+o*2.1).a;outgoingLight=mix(outgoingLight,rc*1.25,clamp(e*.9+e2*.12,0.,1.)*ra*diffuseColor.a);}\n#include <opaque_fragment>`)};return m};
class Actor{constructor(kind,w,h,cw,ch,foot,p,res){this.kind=kind;this.p={...p};this.c=cv(cw*res,ch*res);this.x=this.c.getContext('2d');this.t=new T.CanvasTexture(this.c);this.t.colorSpace=T.SRGBColorSpace;this.t.generateMipmaps=true;this.t.minFilter=T.LinearMipmapLinearFilter;
  this.g=new T.Group();const g=new T.PlaneGeometry(w,h);g.translate(0,h/2-foot,0);this.m=new T.Mesh(g,punch(new T.MeshBasicMaterial({map:this.t,transparent:true,alphaTest:.06,side:T.DoubleSide,fog:false})));this.m.castShadow=true;this.g.add(this.m);if(!p.noBlob)this.blob=blob(kind==='man'?.6:kind==='emu'?.9:w*.42,this.g);this.flip=1;this.scale=1}
  at(x,y,z,s=1,flip=1){this.g.position.set(x,y,z);this.g.scale.setScalar(s);this.flip=flip;return this}
  draw(t,cam,tint,lt=0){const p=this.p,q=acted(this,lt);this.q=q;const pu=q.push||0;let th=0;if(pu>.01){const r=+q.rate||0,dip=r?.5-.5*Math.cos((lt-q.rt)*r*6.2832):(q.dip||0);this.dip=dip;th=pu*(1.20+dip*.27);const h=(.42+.92*Math.cos(th))/.00222,k=x=>q.push>.6?x:0;const hx=320+Math.min(330,h);const e=dip*.42;q.armR=q.one?[300,560]:[hx,486];q.armL=[hx-26,424];q.bendR=q.one?.6:-e;q.bendL=-e*.8;q.squash=(q.squash||0)*.3;if(q.shake)this.g.position.x+=0}this.th=th;(p.goose?goose:person)(this.x,q,t);this.t.needsUpdate=true;this.m.material.color.set(p.tint||tint||'#fff');this.m.scale.x=this.flip;if(!p.fixed)this.m.rotation.y=Math.atan2(cam.position.x-this.g.position.x,cam.position.z-this.g.position.z)-this.g.rotation.y;const f=this.flip<0?-1:1;this.m.rotation.z=-th*f+(q.spin||0)+(q.shake?Math.sin(t*47)*.012*q.shake:0);this.m.position.y=(pu?.40*pu:0)+(q.up||0);if(this.blob)this.blob.visible=pu<.5&&!(q.up>.3)}}

export const man=(p,res=1)=>new Actor('man',2,2.2222,900,1000,.045,p,res);
export {punch};
export const drawActor=Actor;

// ---------------- photo surfaces: colour + height packed in one texture
export const TX={},HGT={};const N=1024;
export async function loadTex(){const im=s=>new Promise((r,j)=>{const i=new Image;i.onload=()=>r(i);i.onerror=j;i.src=s});
  for(const n of['asphalt','block','brick','wood','snow','grass','marble','dirt','concrete','cliff','tower','plaster']){const[a,b]=await Promise.all([im(`tx/${n}.jpg`),im(`tx/${n}_h.png`)]);const c=cv(N,N),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(b,0,0);const h=g.getImageData(0,0,N,N).data;g.drawImage(a,0,0);const d=g.getImageData(0,0,N,N).data,o=new Uint8Array(d.length),H1=new Uint8Array(N*N);for(let i=0;i<N*N;i++){o[i*4]=d[i*4];o[i*4+1]=d[i*4+1];o[i*4+2]=d[i*4+2];o[i*4+3]=H1[i]=h[i*4]}
    const t=new T.DataTexture(o,N,N);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;TX[n]=t;HGT[n]=H1}}
export const hAt=(n,u,v)=>{const x=((u%1)+1)%1*N,y=((v%1)+1)%1*N,i=x|0,j=y|0,a=x-i,b=y-j,q=(p,o)=>HGT[n][(o%N)*N+p%N]/255;return(q(i,j)*(1-a)+q(i+1,j)*a)*(1-b)+(q(i,j+1)*(1-a)+q(i+1,j+1)*a)*b};
// ---------------- light and mirrors shared by every material
export const RFW=IW/2|0,RFH=IH/2|0;export const rfT=new T.WebGLRenderTarget(RFW,RFH,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter});
export const L4=[...Array(4)].map(()=>new T.Vector4(0,-999,0,1)),C4=[...Array(4)].map(()=>new T.Vector3());
export const Q={lp:{value:L4},lc:{value:C4},rf:{value:rfT.texture},rm:{value:new T.Matrix4()},ra:{value:0},rp:{value:new T.Vector4(0,1,0,0)},wet:{value:0},rain:{value:0},s0:{value:null},s1:{value:null},sk:{value:0},sv:{value:1}};
const LOC=`uniform vec4 lp[4];uniform vec3 lc[4];
vec3 locL(vec3 P,vec3 n){vec3 s=vec3(0.);for(int i=0;i<4;i++){vec3 d=lp[i].xyz-P;float q=length(d);s+=lc[i]*(.22+.78*max(dot(n,d/q),0.))*pow(max(0.,1.-q/lp[i].w),2.);}return s;}`;
export const SKY=`uniform sampler2D s0,s1;uniform float sk,sv;vec3 skyC(vec3 d){d=normalize(d);vec2 u=vec2(atan(d.z,d.x)*.15915494+.5,asin(clamp(d.y,-1.,1.))*.31830989+.5);return mix(textureLod(s0,u,0.).rgb,textureLod(s1,u,0.).rgb,sk)*sv;}`;
const COM='uniform sampler2D nz;uniform vec3 sunD,fa,fb;uniform float dens,outd,expo,sat;uniform vec3 au,ad;uniform float tmw,cshade;\n';
export const TONE=`vec3 tone(vec3 c){c*=expo;c=c*(1.+c*.16)/(1.+c*.62);float l=dot(c,vec3(.25,.65,.1));return max(mix(vec3(l),c,sat),0.);}
vec3 fogg(vec3 c,vec3 P){vec3 dv=P-cameraPosition;float fd=length(dv);float ff=1.-exp(-pow(fd*dens,1.35));float sg=pow(max(dot(dv/fd,sunD),0.),5.);return mix(c,mix(fa,fb,sg),clamp(ff,0.,.96));}`;
export const FOG=COM;
export const uni=()=>({nz:U.nz,sunD:U.sun,fa:U.fa,fb:U.fb,dens:U.dens,outd:U.out,tmw:U.tm,expo:U.exp,sat:U.sat,au:U.au,ad:U.ad,cshade:U.cs,...Q});
// textured surface. s: repeats per unit, b: bump, spec/gl: shine, loc: follow the object, rf: mirror amount, puddle: rain pools, glow: colour emits, snow: settled snow
const mc={};
export function tm(n,o={}){const key=n+JSON.stringify(o);return mc[key]??=(()=>{const m=new T.MeshLambertMaterial({color:o.tint||'#fff',side:o.two?T.DoubleSide:T.FrontSide});const f=v=>Number(v).toFixed(4);
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,uni(),{tx:{value:TX[n]}});
    s.vertexShader='varying vec3 vP,vN0,vW;varying mat3 vM;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
    {vec4 wq=vec4(transformed,1.);mat4 mm=modelMatrix;
    #ifdef USE_INSTANCING
    mm=modelMatrix*instanceMatrix;
    #endif
    vW=(mm*wq).xyz;${o.loc?'vP=transformed;vN0=objectNormal;vM=mat3(viewMatrix)*mat3(mm);':'vP=vW;vN0=mat3(mm)*objectNormal;vM=mat3(viewMatrix);'}}`);
    s.fragmentShader='varying vec3 vP,vN0,vW;varying mat3 vM;uniform sampler2D tx,rf;uniform mat4 rm;uniform float ra,wet,rain;uniform vec4 rp;\n'+COM+LOC+TONE+`vec3 gT,gB,gW;vec2 gG;float gH,gS;vec2 gU;
vec2 ring(vec2 p,float t){vec2 s=vec2(0.);for(int k=0;k<2;k++){vec2 q=p*(1.6+float(k)*.7)+float(k)*7.3,c=floor(q);float r=fract(sin(dot(c,vec2(41.3,289.1)))*4758.5),a=fract(t*1.3+r);vec2 o=fract(q)-.5-(vec2(fract(r*17.),fract(r*53.))-.5)*.5;float d=length(o);s+=o/(d+.01)*sin((d-a*.45)*55.)*smoothstep(.09,0.,abs(d-a*.45))*(1.-a);}return s;}\n`
    +s.fragmentShader.replace('#include <map_fragment>',`{vec3 an=abs(vN0);if(an.y>an.x&&an.y>an.z){gU=vP.xz;gT=vec3(1.,0.,0.);gB=vec3(0.,0.,1.);}else if(an.x>an.z){gU=vP.zy;gT=vec3(0.,0.,1.);gB=vec3(0.,1.,0.);}else{gU=vP.xy;gT=vec3(1.,0.,0.);gB=vec3(0.,1.,0.);}
      vec2 u=gU*${f(o.s??.25)};float D=distance(vW,cameraPosition);vec4 c=texture2D(tx,u);float far=${o.crisp?'0.':'smoothstep(18.,70.,D)'};${o.nofar?'':`c=mix(c,texture2D(tx,u*.27+.31),far*.6);`}gH=c.a;float e=1./512.;gG=vec2(texture2D(tx,u+vec2(e,0.)).a-c.a,texture2D(tx,u+vec2(0.,e)).a-c.a)*${f(o.b??3)}*(1.-far);
      ${o.crisp?`{vec2 v=u*4.37+.19;vec4 c2=texture2D(tx,v);gG+=vec2(texture2D(tx,v+vec2(e*2.,0.)).a-c2.a,texture2D(tx,v+vec2(0.,e*2.)).a-c2.a)*${f((o.b??3)*.8)};c.rgb*=mix(.55,1.5,c2.a);c.a=mix(c.a,c2.a,.4);gH=c.a;}`:''}
      float n1=texture2D(nz,vW.xz*.021+vW.yy*.013).r,n2=texture2D(nz,vW.xy*.17+vW.zz*.11).r;vec3 k=c.rgb*mix(.78,1.16,n1)*mix(.9,1.08,n2)*mix(.62,1.12,smoothstep(.1,.7,c.a));gS=1.;
      ${o.moss?`{float up=smoothstep(.62,.8,n1+n2*.35)*(an.y>.5?1.:.75);k=mix(k,vec3(.10,.17,.045)*(.6+gH),up*.75);}`:''}
      ${o.alp?`{vec3 wn=normalize(vN0);float sl=wn.y,rk=n1*.6+n2*.6;k=mix(vec3(.10,.09,.15),vec3(.62,.50,.48),smoothstep(.2,.8,c.a))*mix(.6,1.3,rk);k*=mix(.75,1.2,step(.5,fract(vW.y*.055+n1*1.6+c.a*.5)));float sn=smoothstep(.44,.52,sl+c.a*.5-.22)*smoothstep(70.,120.,vW.y+(rk-.6)*120.);k=mix(k,${o.volc?'vec3(.40,.30,.36)':'vec3(1.05,1.1,1.25)'}*(.75+.35*c.a),sn);${o.volc?'float rv=abs(texture2D(nz,vW.xz*.0042+vec2(vW.y*.0016)).r-.5);k=mix(k,vec3(7.,1.7,.2),smoothstep(.022,.004,rv)*smoothstep(150.,20.,vW.y));':''}}`:''}
      ${o.stain?`k*=mix(1.,.80,smoothstep(.45,.75,texture2D(nz,vec2(gU.x*.35,gU.y*.03)).r)*(1.-step(.5,an.y)));`:''}
      diffuseColor.rgb*=k;}`)
    .replace('#include <normal_fragment_maps>',`{normal=normalize(normal-vM*(gT*gG.x+gB*gG.y)*(gl_FrontFacing?1.:-1.));gW=normalize((vec4(normal,0.)*viewMatrix).xyz);}`)
    .replace('#include <opaque_fragment>',`{float cs=smoothstep(.27,.50,texture2D(nz,vW.xz*.0065+vec2(tmw*.011,tmw*.004)).r);outgoingLight*=mix(vec3(1.),mix(vec3(.66,.69,.80),vec3(1.12,1.10,1.04),cs),outd*cshade);
      float uy=gW.y*.5+.5;float ao=mix(.55,1.,smoothstep(.05,.6,gH));outgoingLight+=diffuseColor.rgb*(mix(ad,au,uy)*ao+locL(vW,gW));
      vec3 V=normalize(cameraPosition-vW),Hh=normalize(V+sunD);float sh=clamp(dot(reflectedLight.directDiffuse,vec3(.333))/max(dot(diffuseColor.rgb,vec3(.333)),.02),0.,1.5);outgoingLight+=vec3(1.,.93,.82)*pow(max(dot(gW,Hh),0.),${f(o.gl??22)})*${f(o.spec??.12)}*sh*(.4+gH);
      for(int i=0;i<4;i++){vec3 d=lp[i].xyz-vW;float q=length(d);outgoingLight+=lc[i]*pow(max(dot(gW,normalize(V+d/q)),0.),${f((o.gl??22)*1.5)})*${f((o.spec??.12)*3)}*pow(max(0.,1.-q/lp[i].w),2.);}
      ${o.glow?`outgoingLight=mix(outgoingLight,texture2D(tx,gU*${f(o.s??.25)}).rgb*${f(o.glow)},smoothstep(.25,.5,dot(texture2D(tx,gU*${f(o.s??.25)}).rgb,vec3(.33))));`:''}
      ${o.snow?`{float w=smoothstep(.35,.7,vN0.y+gH*.25-.1);outgoingLight=mix(outgoingLight,vec3(.86,.90,1.)*(mix(ad,au,.95)*1.25+locL(vW,gW)+vec3(1.,.9,.8)*sh*.7),w);}`:''}}
  #include <opaque_fragment>
  gl_FragColor.rgb=tone(gl_FragColor.rgb);
  ${o.rf||o.puddle?`{vec3 V=normalize(cameraPosition-vW);float on=step(abs(dot(rp.xyz,vW)+rp.w),.35)*ra;
    float pud=${o.puddle?`smoothstep(.40,.62,texture2D(nz,vW.xz*.09).r+(.5-gH)*.35)*wet`:'0.'},base=${f(o.rf||0)};
    float amt=max(base,max(pud,${o.puddle?'wet*.34':'0.'}));vec3 nn=mix(gW,rp.xyz,${o.puddle?'max(pud,.45)':f(o.flat??.93)});vec2 rg=${o.puddle?`ring(vW.xz,tmw)*pud*rain*.035`:'vec2(0.)'};
    vec4 q=rm*vec4(vW,1.);vec2 uv=q.xy/q.w+(nn-rp.xyz).xz*.10+rg;float dd=distance(vW,cameraPosition);float lod=${o.puddle?'mix(3.4,.2,pud)':f(o.lod??.6)};
    vec3 r=textureLod(rf,clamp(uv,.002,.998),lod).rgb;float F=mix(${f(o.f0??.10)},1.,pow(1.-max(dot(V,rp.xyz),0.),${f(o.fp??3)}));
    gl_FragColor.rgb=mix(gl_FragColor.rgb*(1.-${o.puddle?'.45*amt':'0.'}),r,clamp(F*amt*on*${f(o.boost??1.25)},0.,.97));}`:''}
  gl_FragColor.rgb=fogg(gl_FragColor.rgb,vW);`).replace('#include <fog_fragment>','')};m.customProgramCacheKey=()=>key;return m})()}
// ---------------- water: rippled mirror with fresnel, depth colour and sun glitter
export function water(o={}){return new T.ShaderMaterial({uniforms:{...uni(),deep:{value:new T.Color(o.deep||'#0a3a52')},shal:{value:new T.Color(o.shal||'#1f8a94')},am:{value:o.amp??1},sc:{value:o.scale??1},big:{value:o.big?1:0}},vertexShader:'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:COM+SKY+TONE+`varying vec3 vW;uniform sampler2D rf;uniform mat4 rm;uniform float ra,am,sc,big;uniform vec4 rp;uniform vec3 deep,shal;
  float hh(vec2 p){return texture2D(nz,p*.050*sc+tmw*vec2(.010,.006)).r*.6+texture2D(nz,p*.13*sc-tmw*vec2(.013,-.017)).r*.3+texture2D(nz,p*.41*sc+tmw*vec2(-.03,.024)).g*.10;}
  void main(){vec3 V=cameraPosition-vW;float D=length(V);V/=D;float e=.10+D*.004,h=hh(vW.xz);float k=am*1.7/(1.+D*.012);vec3 n=normalize(vec3((h-hh(vW.xz+vec2(e,0.)))*k/e*.5,1.,(h-hh(vW.xz+vec2(0.,e)))*k/e*.5));
   float F=mix(.045,1.,pow(1.-max(dot(V,n),0.),4.2));vec3 rd=reflect(-V,n);rd.y=abs(rd.y)+.01;vec3 sk=skyC(rd);float on=step(abs(dot(rp.xyz,vW)+rp.w),.35)*ra;
   vec4 q=rm*vec4(vW,1.);vec3 r=textureLod(rf,clamp(q.xy/q.w+n.xz*.055,.002,.998),.4).rgb;sk=mix(sk,r,on);
   vec3 b=mix(deep,shal,smoothstep(.3,.75,h)*.6+.2*pow(max(dot(V,n),0.),3.))*(au*1.1+.35*max(sunD.y,.1));vec3 c=mix(tone(b),sk,clamp(F*1.12+mix(.30,.06,big),0.,1.));
   float g=pow(max(dot(reflect(-V,normalize(n+vec3(0.,.0,0.))),sunD),0.),big>.5?160.:420.);c+=vec3(1.,.82,.55)*g*1.6*sv;
   c=mix(c,vec3(.9,.95,1.)*sv,smoothstep(.70,.80,h)*big*.35);gl_FragColor=vec4(fogg(c,vW),1.);}`})}
// ---------------- lava: bright melt, dark drifting plates, glowing cracks. cw: how far the cooled ring has spread from the tower
export const COOL={cw:{value:-50},cc:{value:new T.Vector3(0,0,0)}};
export function lava(o={}){return new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...uni(),...COOL,sc:{value:o.scale??1},gr:{value:TX.snow},fix:{value:o.fix?1:0},br:{value:o.bright??1}},vertexShader:'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:COM+TONE+`varying vec3 vW;uniform float cw,sc,fix,br;uniform vec3 cc;uniform sampler2D gr;
  vec2 h2(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5453);}
  vec3 vor(vec2 x){vec2 n=floor(x),f=fract(x);float a=9.,b=9.;float id=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(float(i),float(j)),o=h2(n+g);float k=o.x;o=.5+.38*sin(tmw*.35+6.2831*o);float d=length(g+o-f);if(d<a){b=a;a=d;id=k;}else if(d<b)b=d;}return vec3(a,b-a,id);}
  void main(){float D=distance(vW,cameraPosition);vec2 p=vW.xz*.16*sc;vec2 fl=vec2(tmw*.035,tmw*.018);
   float n1=texture2D(nz,p*.045+fl*.3,3.).r,n2=texture2D(nz,p*.10-fl*.5,3.).r,n3=texture2D(nz,p*.32+fl*.6,2.5).g;
   vec2 wp=(vec2(n2,n3)-.5)*1.5;vec3 v=vor(p+fl+wp);float aw=fwidth(p.x)+fwidth(p.y);
   float open=smoothstep(.50,.54,n1*.62+v.z*.38),edge=smoothstep(.07+aw*.3,.12+aw*.6,v.y)*(1.-open);
   float st=.5+.5*sin((p.x+p.y*.6)*2.2+(n2*9.+n3*5.)+tmw*.5),heat=clamp(.30+.55*n2+.40*st*n3+.1*st,0.,1.3);vec3 hot=mix(vec3(.90,.13,.01),vec3(1.25,.42,.04),smoothstep(.40,.62,heat));hot=mix(hot,vec3(1.6,.95,.22),smoothstep(.72,.80,heat+.08*sin(tmw*1.3+n1*20.)));
   float rim=smoothstep(.26,.10,v.y);float gr1=texture2D(nz,p*1.3).r;vec3 cr=mix(vec3(.10,.035,.06),vec3(.25,.11,.12),gr1*.6+v.z*.5)*(.8+au*.9);cr=mix(cr,vec3(.75,.13,.03),rim*.75);cr+=vec3(1.,.25,.03)*smoothstep(.60,.64,n3)*.5;
   float am=smoothstep(.35,1.6,aw);vec3 c=mix(hot*1.15,cr,edge*(1.-am*.45))*br;
   if(fix<.5&&cw>-20.){vec2 q=vW.xz-cc.xz;float r=length(q)+ (n2-.5)*16.,k=smoothstep(cw,cw-9.,r);vec3 t=texture2D(gr,vW.xz*.11).rgb*(.55+.9*texture2D(gr,vW.xz*.7).r);vec2 g=abs(fract(vW.xz/(sc>2.?4.4:26.)+.5)-.5);float ln=smoothstep(.030,.022,abs(max(g.x,g.y)-.40)),dm=smoothstep(.15,.14,g.x+g.y);vec3 ca=mix(mix(vec3(.05,.42,.34),vec3(1.,.72,.26),ln),vec3(.98,.34,.26),dm);ca=mix(ca,vec3(.06,.44,.38),smoothstep(260.,520.,D)*.5);ca*=t*(au*1.25+vec3(1.,.93,.8)*max(sunD.y,.1)*1.5);c=mix(c,ca,k);c+=vec3(1.3,1.1,.6)*smoothstep(11.,0.,abs(r-cw))*1.3*step(r,cw+12.);}
   gl_FragColor=vec4(tone(c),1.);gl_FragColor.rgb=fix>.5?gl_FragColor.rgb:fogg(gl_FragColor.rgb,vW);}`})}
// ---------------- ray-traced paint, chrome and glass. Each pixel fires a ray that is tested against the ground, boxes, people and lamps, then the sky
export const RT={bN:{value:0},ba:{value:[...Array(10)].map(()=>new T.Vector3())},bb:{value:[...Array(10)].map(()=>new T.Vector3())},bc:{value:[...Array(10)].map(()=>new T.Vector4())},sN:{value:0},sp:{value:[...Array(6)].map(()=>new T.Vector4())},sc:{value:[...Array(6)].map(()=>new T.Vector4())},gy:{value:0},gc:{value:new T.Vector3(.3,.25,.2)},gw:{value:0}};
export function rayMat(col,o={}){const base=new T.Color(col);return new T.ShaderMaterial({uniforms:{...uni(),...RT,base:{value:base},metal:{value:o.metal??0},rough:{value:o.rough??.05},coat:{value:o.coat??1},f0:{value:o.f0??.05},flake:{value:o.flake??0},em:{value:o.em??0}},side:o.two?T.DoubleSide:T.FrontSide,
  vertexShader:'varying vec3 vW,vN,vO;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vO=position;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}',
  fragmentShader:'precision highp float;\n'+COM+LOC+SKY+TONE+`varying vec3 vW,vN,vO;uniform vec3 base,gc;uniform float metal,rough,coat,f0,flake,em,gy,gw;uniform int bN,sN;uniform vec3 ba[10],bb[10];uniform vec4 bc[10],sp[6],sc[6];
  float h1(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
  vec3 trace(vec3 ro,vec3 rd,int dep){float tm=1e5;vec3 c=skyC(vec3(rd.x,max(rd.y,.01),rd.z))*1.08,n=vec3(0.,1.,0.);int hit=0;
    if(rd.y<-.001){float t=(gy-ro.y)/rd.y;if(t>0.&&t<400.){tm=t;vec3 p=ro+rd*t;float nn=texture2D(nz,p.xz*.21).r*.5+texture2D(nz,p.xz*1.3).r*.5;c=gc*(.6+.8*nn)*(au+vec3(1.,.9,.75)*max(sunD.y,.05)*1.5+locL(p,vec3(0.,1.,0.)));c=mix(tone(c),skyC(vec3(rd.x,-rd.y,rd.z)),gw*.6);c=mix(c,skyC(vec3(rd.x,.02,rd.z)),smoothstep(20.,200.,t));}}
    for(int i=0;i<10;i++){if(i>=bN)break;vec3 iv=1./rd,a=(ba[i]-ro)*iv,b=(bb[i]-ro)*iv,mn=min(a,b),mx=max(a,b);float t0=max(max(mn.x,mn.y),mn.z),t1=min(min(mx.x,mx.y),mx.z);if(t1>max(t0,0.)&&t0>.01&&t0<tm){tm=t0;vec3 p=ro+rd*t0;vec3 nn=-sign(rd)*step(mn.yzx,mn.xyz)*step(mn.zxy,mn.xyz);vec2 g=abs(nn.x)>.5?p.zy:abs(nn.y)>.5?p.xz:p.xy;float w=0.;if(bc[i].w>0.){vec2 q=fract(g*vec2(.55,.42));w=step(.25,q.x)*step(q.x,.75)*step(.25,q.y)*step(q.y,.8)*step(.45,h1(floor(vec3(g*vec2(.55,.42),float(i)))))*step(abs(nn.y),.5);}
      c=tone(bc[i].rgb*(mix(ad,au,nn.y*.5+.5)+vec3(1.,.88,.7)*max(dot(nn,sunD),0.)*2.+locL(p,nn)));c=mix(c,vec3(1.,.78,.42)*1.1,w*bc[i].w);}}
    for(int i=0;i<6;i++){if(i>=sN)break;vec3 oc=ro-sp[i].xyz;oc.y*=.62;vec3 d2=vec3(rd.x,rd.y*.62,rd.z);float A=dot(d2,d2),B=dot(oc,d2),C=dot(oc,oc)-sp[i].w*sp[i].w,q=B*B-A*C;if(q>0.){float t=(-B-sqrt(q))/A;if(t>.01&&t<tm){tm=t;c=sc[i].rgb*(sc[i].w>0.?sc[i].w:.8);}}}
    return c;}
  void main(){vec3 V=normalize(cameraPosition-vW),n=normalize(vN);if(dot(n,V)<0.)n=-n;
    vec3 fl=(vec3(h1(floor(vO*170.)),h1(floor(vO*170.)+9.),h1(floor(vO*170.)+17.))-.5)*flake;vec3 nf=normalize(n+fl);
    float ndv=max(dot(n,V),0.),F=f0+(1.-f0)*pow(1.-ndv,5.);vec3 rd=reflect(-V,n);vec3 ro=vW+n*.02;
    vec3 r=trace(ro,rd,0);if(rough>.12){vec3 a=normalize(cross(rd,vec3(.3,1.,.2))),b=cross(rd,a);r=(r+trace(ro,normalize(rd+a*rough*.5),0)+trace(ro,normalize(rd-a*rough*.3+b*rough*.45),0)+trace(ro,normalize(rd-a*rough*.3-b*rough*.45),0))*.25;}
    float nl=max(dot(nf,sunD),0.);vec3 am=mix(ad,au,n.y*.5+.5);vec3 dif=tone(base*(am+vec3(1.,.88,.7)*nl*2.4+locL(vW,n))*(1.-metal*.85));
    float ao=mix(.35,1.,smoothstep(-.1,.45,vW.y-gy));vec3 c=dif*ao+mix(vec3(F),base*(.85+.15*F)*1.1,metal)*r*mix(ao,1.,.4)*(metal>.5?1.:coat*.80);
    float sp1=pow(max(dot(reflect(-V,n),sunD),0.),mix(900.,40.,rough*2.));c+=vec3(1.,.9,.7)*sp1*2.2*sv*coat;for(int i=0;i<4;i++){vec3 d=lp[i].xyz-vW;float q=length(d);c+=lc[i]*pow(max(dot(reflect(-V,n),d/q),0.),260.)*1.6*max(0.,1.-q/lp[i].w);}
    c=mix(c,base*1.4,em);gl_FragColor=vec4(fogg(c,vW),1.);}`})}
// ---------------- sky dome that melts from one time of day to the next
export function dome(){const m=new T.Mesh(new T.SphereGeometry(1300,40,24),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:uni(),vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}',fragmentShader:COM+SKY+'varying vec3 d;void main(){vec3 q=normalize(d);vec3 c=skyC(vec3(q.x,abs(q.y),q.z));gl_FragColor=vec4(mix(c,mix(fa,fb,pow(max(dot(q,sunD),0.),5.)),smoothstep(.06,-.03,q.y)*.75),1.);}'}));m.renderOrder=9;m.frustumCulled=false;return m}
// ---------------- weather and dust hang in a box that travels with the lens
export function weather(){const n=5200,g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const r=rnd(12),a=new Float32Array(n*4);for(let i=0;i<n*4;i++)a[i]=r();g.setAttribute('sd',new T.InstancedBufferAttribute(a,4));g.instanceCount=n;
  const mk=(kind,box,cnt)=>{const q=g.clone();q.instanceCount=cnt;const m=new T.Mesh(q,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:kind==='dust'?T.AdditiveBlending:T.NormalBlending,side:T.DoubleSide,uniforms:{...uni(),c0:{value:new T.Vector3()},bx:{value:new T.Vector3(...box)},a:{value:0},gd:{value:0},col:{value:new T.Color('#fff')}},
    vertexShader:`attribute vec4 sd;uniform vec3 c0,bx;uniform float tmw,a,gd;varying vec2 vu;varying float va;varying vec3 vW;void main(){vu=position.xy;vec3 p=sd.xyz*bx;
    ${kind==='rain'?'p.y-=tmw*(17.+sd.w*7.);p.x+=tmw*2.4;':kind==='snow'?'p.y-=tmw*(.75+sd.w*.8);p.x+=tmw*.7+sin(tmw*(.8+sd.w)+sd.x*40.)*.45;p.z+=cos(tmw*(.6+sd.w)+sd.y*50.)*.4;':'p+=vec3(tmw*.16+sin(tmw*.5+sd.x*60.)*.4,sin(tmw*.4+sd.y*70.)*.35+tmw*.03,cos(tmw*.45+sd.z*50.)*.4);'}
    p=c0+mod(p-c0,bx)-bx*.5;vW=p;float D=distance(p,cameraPosition);va=a*smoothstep(${kind==='rain'?'.9,2.5':'.25,.9'},D)*step(gd,p.y);
    ${kind==='rain'?'vec3 ax=normalize(vec3(-.13,1.,0.)),sdv=normalize(cross(ax,cameraPosition-p));p+=ax*position.y*(.28+sd.w*.2)+sdv*position.x*(.0045+D*.0007);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);':`vec4 e=viewMatrix*vec4(p,1.);e.xy+=position.xy*${kind==='snow'?'(.018+sd.w*sd.w*.04)':'(.007+sd.w*sd.w*.017)'};gl_Position=projectionMatrix*e;`}}`,
    fragmentShader:COM+LOC+`uniform vec3 col;varying vec2 vu;varying float va;varying vec3 vW;void main(){float f=${kind==='rain'?'(1.-abs(vu.x))*(1.-vu.y*vu.y)*.42':'smoothstep(1.,.25,length(vu))'};vec3 V=normalize(vW-cameraPosition);float g=pow(max(dot(V,sunD),0.),4.);vec3 l=locL(vW,vec3(0.,1.,0.));vec3 c=col*(${kind==='dust'?'.35+g*2.2':'.75+au*.4+g*.5'})+l*${kind==='rain'?'1.':'.5'};gl_FragColor=vec4(c,clamp(f*va,0.,1.));}`}));m.frustumCulled=false;m.renderOrder=40;return m};
  return{rain:mk('rain',[24,15,24],5200),snow:mk('snow',[20,12,20],5200),dust:mk('dust',[11,7,11],650)}}
// billboards with a rule per copy
export class Sprites{constructor(n,map,f,add){this.g=new T.Group();this.f=f;const G=new T.PlaneGeometry(1,1);this.L=[...Array(n)].map(()=>{const m=new T.Mesh(G,new T.MeshBasicMaterial({map,transparent:true,alphaTest:.01,depthWrite:false,side:T.DoubleSide,blending:add?T.AdditiveBlending:T.NormalBlending}));m.renderOrder=35;this.g.add(m);return m})}
  up(t,cam){this.L.forEach((m,i)=>{const s=this.f(i,t);m.visible=!!s&&s.s>0;if(!m.visible)return;m.position.set(s.x,s.y,s.z);m.scale.set(s.s,s.s*(s.k||1),1);m.quaternion.copy(cam.quaternion);if(s.r)m.rotateZ(s.r);m.material.opacity=s.a??1;if(s.c)m.material.color.set(s.c)})}}
// ---------------- picture: main pass, ray-marched light, then lens
const SW=IW,SH=IH;const rt=new T.WebGLRenderTarget(SW,SH,{type:T.HalfFloatType});rt.depthTexture=new T.DepthTexture(SW,SH);
const VW=216,VH=384,vt=new T.WebGLRenderTarget(VW,VH,{type:T.HalfFloatType}),vt2=vt.clone();const VS='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}';
export const CONE={cp:{value:[...Array(5)].map(()=>new T.Vector4(0,-999,0,1))},cd:{value:[...Array(5)].map(()=>new T.Vector4(0,-1,0,.9))},cc:{value:[...Array(5)].map(()=>new T.Vector3())}};
const vol=new T.ShaderMaterial({uniforms:{...uni(),...CONE,d:{value:rt.depthTexture},ip:{value:new T.Matrix4()},sm:{value:null},sx:{value:new T.Matrix4()},den:{value:1},sc:{value:new T.Vector3(1,.8,.5)},far:{value:60},y0:{value:0},has:{value:1}},vertexShader:VS,fragmentShader:`precision highp sampler2DShadow;varying vec2 vU;uniform sampler2D d;uniform sampler2DShadow sm;uniform mat4 ip,sx;uniform float den,far,y0;uniform vec3 sc;uniform vec4 cp[5],cd[5];uniform vec3 cc[5];`+COM+`
  void main(){float z=texture2D(d,vU).x;vec4 w=ip*vec4(vU*2.-1.,z*2.-1.,1.);vec3 P=w.xyz/w.w,ro=cameraPosition,rd=P-ro;float D=length(rd);rd/=D;D=min(D,far);float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));const int N=22;float st=D/float(N);vec3 a=vec3(0.);float mu=max(dot(rd,sunD),0.),ph=.16+.9*pow(mu,5.)+.35*pow(mu,2.);
   for(int i=0;i<N;i++){vec3 p=ro+rd*st*(float(i)+j);vec4 q=sx*vec4(p,1.);vec3 s=q.xyz/q.w;float l=(s.x>0.&&s.x<1.&&s.y>0.&&s.y<1.&&s.z<1.)?texture(sm,vec3(s.xy,s.z-.002)):1.;
     float n=texture2D(nz,p.xz*.035+vec2(tmw*.012,p.y*.05)).r*.7+texture2D(nz,p.xy*.11-vec2(tmw*.02,0.)).r*.5;float dn=den*(.35+1.3*smoothstep(.3,.85,n))*exp(-max(p.y-y0,0.)*.10);a+=sc*l*ph*dn*st;
     for(int k=0;k<5;k++){vec3 e=p-cp[k].xyz;float r=length(e);float c=dot(e/r,cd[k].xyz);float b=smoothstep(cd[k].w,mix(cd[k].w,1.,.6),c)*pow(max(0.,1.-r/cp[k].w),1.4)/(1.+r*.25);a+=cc[k]*b*st*(.45+n)*.75;}}
   gl_FragColor=vec4(a*.0085,D);}`});
const vb=new T.ShaderMaterial({uniforms:{v:{value:null},dr:{value:new T.Vector2()}},vertexShader:VS,fragmentShader:`varying vec2 vU;uniform sampler2D v;uniform vec2 dr;void main(){vec4 c=texture2D(v,vU);vec3 s=c.rgb;float w=1.;for(int i=-4;i<=4;i++){if(i==0)continue;vec4 q=texture2D(v,vU+dr*float(i));float k=exp(-float(i*i)*.09)*exp(-abs(q.a-c.a)*.5/(1.+c.a*.1));s+=q.rgb*k;w+=k;}gl_FragColor=vec4(s/w,c.a);}`});
const post=new T.ShaderMaterial({uniforms:{c:{value:rt.texture},d:{value:rt.depthTexture},v:{value:vt.texture},n:{value:.1},f:{value:400},foc:{value:5},amt:{value:1},lift:{value:new T.Vector3()},gain:{value:new T.Vector3(1,1,1)},sa:{value:1.1},ct:{value:.2},vig:{value:.3},tm:{value:0},ip:{value:new T.Matrix4()},pv:{value:new T.Matrix4()},mb:{value:0},drops:{value:0}},vertexShader:VS,fragmentShader:`varying vec2 vU;uniform sampler2D c,d,v;uniform float n,f,foc,amt,vig,tm,sa,ct,mb,drops;uniform vec3 lift,gain;uniform mat4 ip,pv;
float z(vec2 p){float q=texture2D(d,p).x*2.-1.;return 2.*n*f/(f+n-q*(f-n));}
float coc(float x){return clamp(abs(x-foc)/x*1.05-.24,0.,1.)*amt;}
vec3 aa(vec2 p){vec2 o=vec2(1./${IW}.,1./${IH}.);vec3 L=vec3(.3,.6,.1);vec3 m=texture2D(c,p).rgb;float nw=dot(min(texture2D(c,p+o*vec2(-1,1)).rgb,1.),L),ne=dot(min(texture2D(c,p+o).rgb,1.),L),sw=dot(min(texture2D(c,p-o).rgb,1.),L),se=dot(min(texture2D(c,p+o*vec2(1,-1)).rgb,1.),L),mm=dot(min(m,1.),L);float lo=min(mm,min(min(nw,ne),min(sw,se))),hi=max(mm,max(max(nw,ne),max(sw,se)));if(hi-lo<.035)return m;vec2 e=vec2(-((sw+se)-(nw+ne)),((nw+sw)-(ne+se)));float rd=max((nw+ne+sw+se)*.03,.008),rm=1./(min(abs(e.x),abs(e.y))+rd);e=clamp(e*rm,-6.,6.)*o;vec3 A=.5*(texture2D(c,p+e*(-.1667)).rgb+texture2D(c,p+e*.1667).rgb),B=A*.5+.25*(texture2D(c,p-e*.5).rgb+texture2D(c,p+e*.5).rgb);float lb=dot(min(B,1.),L);return(lb<lo||lb>hi)?A:B;}
void main(){vec2 u=vU;float zc=z(u);vec3 a;float jt=fract(sin(dot(vU,vec2(12.9,78.2)))*43758.5);
 vec4 w4=ip*vec4(u*2.-1.,texture2D(d,u).x*2.-1.,1.);vec4 pq=pv*vec4(w4.xyz/w4.w,1.);vec2 ve=(u-(pq.xy/pq.w*.5+.5))*mb;ve=clamp(ve,-.12,.12);
 if(length(ve)>.003){a=vec3(0.);for(int i=0;i<9;i++)a+=texture2D(c,u-ve*((float(i)+jt)/9.-.5)).rgb;a/=9.;}
 else{float r=coc(zc)*.0085;a=aa(u);float w=1.;if(r>.0006){for(int i=0;i<16;i++){float k=float(i)+.5,q=sqrt(k/16.),an=k*2.39996;vec2 o=vec2(cos(an),sin(an)*.5625)*q*r;float zs=z(u+o);float ok=zs>zc-.4?1.:coc(zs);vec3 s=texture2D(c,u+o).rgb;ok*=1.+2.*smoothstep(.8,1.3,dot(s,vec3(.33)));a+=s*ok;w+=ok;}}a/=w;}
 vec3 vv=texture2D(v,u).rgb;a=a+vv*(1.-a*.35);
 vec3 gl=vec3(0.);for(int i=0;i<10;i++){float an=float(i)*2.4+jt,q=.006+.0042*float(i);vec3 b=texture2D(c,u+vec2(cos(an),sin(an)*.5625)*q).rgb;gl+=max(b-.86,0.);}a+=gl*.06;
 a=clamp(a,0.,4.);a=a*(gain-lift)+lift;float l=dot(a,vec3(.3,.6,.1));a=mix(vec3(l),a,sa);vec3 s=clamp(a,0.,1.);a=mix(a,s*s*(3.-2.*s),ct);a=mix(a,1.-exp(-a*1.9),smoothstep(.75,1.6,l)*.6);
 vec2 p=u-.5;a*=1.-vig*smoothstep(.28,.85,length(p*vec2(.95,1.)));a+=(jt-.5)*.012;gl_FragColor=vec4(a,1.);
#include <colorspace_fragment>
}`});
const ps=new T.Scene(),pc=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2),post);ps.add(quad);const full=(m,t)=>{quad.material=m;R.setRenderTarget(t);R.render(ps,pc)};
const vc=new T.PerspectiveCamera(),pv=new T.Matrix4();let hasPv=false;
// mirror pass: render the whole scene again from the other side of the mirror
function mirror(scene,cam,P,hide){const n=new T.Vector3(P.x,P.y,P.z),dist=n.dot(cam.position)+P.w;if(dist<=0.02)return false;const rfl=v=>v.addScaledVector(n,-2*(n.dot(v)));const pos=cam.position.clone().addScaledVector(n,-2*dist),f=rfl(cam.getWorldDirection(new T.Vector3())),up=rfl(new T.Vector3(0,1,0).applyQuaternion(cam.quaternion));
  vc.position.copy(pos);vc.up.copy(up);vc.lookAt(pos.clone().add(f));vc.near=cam.near;vc.far=cam.far;vc.projectionMatrix.copy(cam.projectionMatrix);vc.updateMatrixWorld();
  Q.rm.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);
  const pl=new T.Plane(n.clone(),P.w-.02).applyMatrix4(vc.matrixWorldInverse),cp=new T.Vector4(pl.normal.x,pl.normal.y,pl.normal.z,pl.constant),M=vc.projectionMatrix,e=M.elements,q=new T.Vector4((Math.sign(cp.x)+e[8])/e[0],(Math.sign(cp.y)+e[9])/e[5],-1,(1+e[10])/e[14]);cp.multiplyScalar(2/cp.dot(q));e[2]=cp.x;e[6]=cp.y;e[10]=cp.z+1;e[14]=cp.w;vc.projectionMatrixInverse.copy(M).invert();
  hide.forEach(m=>m.visible=false);const a=Q.ra.value;Q.ra.value=0;Q.rf.value=null;scene.userData.face?.(vc);R.setRenderTarget(rfT);R.clear();R.render(scene,vc);Q.rf.value=rfT.texture;Q.ra.value=a;hide.forEach(m=>m.visible=true);scene.userData.face?.(cam);return true}
export function shoot(scene,cam,o){const ip=new T.Matrix4().multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);R.shadowMap.autoUpdate=false;R.shadowMap.needsUpdate=true;
  if(o.mir&&o.ra>.01){Q.rp.value.copy(o.mir);Q.ra.value=o.ra;if(!mirror(scene,cam,o.mir,o.hide||[]))Q.ra.value=0}else Q.ra.value=0;
  R.setRenderTarget(rt);R.render(scene,cam);
  const L=scene.userData.sun,u=vol.uniforms;u.ip.value.copy(ip);u.sm.value=L.shadow.map.depthTexture;u.sx.value.copy(L.shadow.matrix);u.den.value=o.den;u.sc.value.set(...o.ray);u.far.value=o.vfar||55;u.y0.value=o.y0||0;full(vol,vt);vb.uniforms.v.value=vt.texture;vb.uniforms.dr.value.set(1.3/VW,0);full(vb,vt2);vb.uniforms.v.value=vt2.texture;vb.uniforms.dr.value.set(0,1.3/VH);full(vb,vt);
  const p=post.uniforms;p.n.value=cam.near;p.f.value=cam.far;p.foc.value=o.focus;p.amt.value=o.blur;p.lift.value.set(...o.lift);p.gain.value.set(...o.gain);p.sa.value=o.sa;p.ct.value=o.ct;p.ip.value.copy(ip);p.pv.value.copy(o.prev||pv);p.mb.value=o.mb??.55;p.tm.value=o.t;full(post,null)}
export {loadSkies,sky,dotT,dustT};
