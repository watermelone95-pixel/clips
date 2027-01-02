// ---- the city by the bay: streets, towers with real windows, and hard rock mountains behind
const isl=(x,z)=>{const r=Math.hypot(x*.92,z)*(1+.10*(Wd.fbm(x*.012+9,z*.012+4,3)-.5));return -3+ss(262,238,r)*5};
{const g=new T.PlaneGeometry(600,600,150,150).rotateX(-PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,isl(p.getX(i),p.getZ(i)));g.computeVertexNormals();M(g,tm('asphalt',{s:.05,b:2,tint:'#6a6a9a',spec:.8,gl:60,crisp:1}),[0,0,0],big,{cast:false})}
const facade=()=>new T.ShaderMaterial({uniforms:uni(),vertexShader:`attribute vec4 sd;varying vec4 vs;varying vec3 vl,vn,vW,vz;void main(){vs=sd;vec3 sc=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));vz=sc;vl=(position+vec3(.5,.5,.5))*sc;vn=normalize(mat3(instanceMatrix)*normal);vec4 w=modelMatrix*instanceMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:`varying vec4 vs;varying vec3 vl,vn,vW,vz;`+FOG+TONE+`
float hs(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*45758.5);}
float bar(float x,float w){float f=fwidth(x)*.75;return smoothstep(w-f,w+f,abs(fract(x)-.5))*step(f,.9)+.0;}
void main(){vec3 n=vn;float up=step(.5,n.y);float u=abs(n.x)>.5?vl.z:vl.x,W=abs(n.x)>.5?vz.z:vz.x,y=vl.y;
 float cw=W/floor(W/mix(1.7,2.9,vs.x)+.5),ch=mix(2.7,3.6,vs.y);vec2 g=vec2(u/cw,y/ch),id=floor(g);float ax=fwidth(g.x),ay=fwidth(g.y),aa=clamp(max(ax,ay)*1.1-.15,0.,1.);
 vec2 q=abs(fract(g)-.5);float style=step(.5,vs.z);vec2 w=mix(vec2(.36,.34),vec2(.46,.27),style);
 float win=smoothstep(w.x+ax*.5,w.x-ax*.5,q.x)*smoothstep(w.y+ay*.5,w.y-ay*.5,q.y);
 float mul=smoothstep(.03+ax,.03,abs(q.x))*(1.-style)*.5;
 float r=hs(id+vs.xy*91.),rl=hs(vec2(floor(id.x/3.),id.y)+vs.zw*37.);float lit=step(.60,r*.65+rl*.45);
 vec3 warm=mix(vec3(1.,.70,.34),vec3(1.,.90,.66),hs(id+3.)),cool=vec3(.45,.75,1.);vec3 lc=mix(warm,cool,step(.86,hs(id+7.)));if(hs(id+11.)>.965)lc=vec3(1.,.25,.75);
 float room=.45+.75*smoothstep(-.5,.5,fract(g.y)-.5)*hs(id+5.)+.35*step(.55,fract(g.x*2.+r));
 float ledge=smoothstep(.44-ay,.47,q.y),pier=smoothstep(.44-ax,.47,q.x);
 float grit=texture2D(nz,vec2(u,y)*.09).r*.6+texture2D(nz,vec2(u,y)*.41).g*.5;
 vec3 wall=mix(vec3(.13,.12,.22),mix(vec3(.30,.20,.26),vec3(.16,.22,.34),vs.w),vs.x)*mix(.55,1.35,grit);wall*=1.+ledge*.7*(1.-aa)-pier*.18;wall=mix(wall,wall*.45,smoothstep(.0,-.5,fract(g.y)-.5-.0)*.0);
 float df=max(dot(n,sunD),0.);vec3 li=mix(ad,au,n.y*.5+.5)*1.3+vec3(1.)*df*.7+vec3(.55,.15,.5)*exp(-y*.05)*.8;
 vec3 V=normalize(cameraPosition-vW),R=reflect(-V,n);vec3 sk=mix(vec3(.10,.06,.24),vec3(.30,.20,.62),smoothstep(-.2,.7,R.y))+vec3(.5,.2,.5)*pow(1.-abs(R.y),6.)*.5;
 float fr=.18+.7*pow(1.-max(dot(V,n),0.),3.);vec3 glass=vec3(.03,.035,.07)+sk*fr;vec3 wi=mix(glass,lc*room*1.7+glass*.3,lit);
 vec3 far=mix(wall*li,mix(sk*.4,warm*.75,.42),.5);vec3 c=mix(wall*li,wi,win*(1.-mul));c=mix(c,far,aa);
 if(up>.5){float e=min(min(vl.x,vz.x-vl.x),min(vl.z,vz.z-vl.z));c=vec3(.16,.15,.25)*mix(.6,1.3,grit)*(mix(ad,au,1.)*1.3+df);c=mix(c,vec3(.34,.3,.5)*li,smoothstep(1.0,.8,e));}
 float top=vz.y-y;vec3 nc=vs.w<.33?vec3(1.,.2,.6):vs.w<.66?vec3(.15,.75,1.):vec3(1.,.72,.2);if(up<.5&&vs.y>.45)c=mix(c,nc*2.4,smoothstep(.9,.6,abs(top-1.2)));
 c=fogg(c,vW);gl_FragColor=vec4(tone(c),1.);}`});
{const B=[],nr=rnd(41);const put=(x,y,z,w,hh,d,ry=0)=>B.push([x,y+hh/2,z,w,hh,d,ry]);
 const tower=(x,y,z,w,hh)=>{const k=nr();put(x,y,z,w,hh,w*(.8+nr()*.4));if(k>.35&&hh>22){put(x,y+hh,z,w*.72,hh*.22,w*.7);if(k>.6)put(x,y+hh*1.22,z,w*.42,hh*.16,w*.42)}if(k>.8)put(x,y+hh*(k>.6&&hh>22?1.38:1),z,.7,hh*.24,.7)};
 for(let i=-9;i<=9;i++)for(let j=-8;j<=8;j++){const x=i*25+(nr()-.5)*3,z=j*25-6+(nr()-.5)*3,r=Math.hypot(x*.92,z);if(r>222||Math.abs(x)<62&&z>-30&&z<150)continue;const back=ss(40,-120,z),side=ss(60,190,Math.abs(x));tower(x,1.6,z,14+nr()*4,8+nr()*10+back*(14+nr()*52)*(.35+side*.65)+side*(1-back)*nr()*16)}
 for(let i=0;i<84;i++){const a=-PI/2+(nr()-.5)*2.9,q=430+nr()*150;tower(cos(a)*q,-2,sin(a)*q,15+nr()*14,26+Math.pow(nr(),2.4)*150)}
 const G0=bx(1,1,1),I=new T.InstancedMesh(G0,facade(),B.length),o=new T.Object3D(),sd=new Float32Array(B.length*4);B.forEach((b,i)=>{o.position.set(b[0],b[1],b[2]);o.scale.set(b[3],b[4],b[5]);o.updateMatrix();I.setMatrixAt(i,o.matrix);sd.set([nr(),nr(),nr(),nr()],i*4)});G0.setAttribute('sd',new T.InstancedBufferAttribute(sd,4));I.frustumCulled=false;big.add(I)}
// far shore and mountains: knife-edged ridges, bare rock below, snow above
{const A=520,B=90,g=new T.PlaneGeometry(1,1,A,B),p=g.attributes.position;for(let j=0;j<=B;j++)for(let i=0;i<=A;i++){const a=PI*.94+(i/A)*PI*1.12,v=j/B,q=560+v*620,x=cos(a)*q,z=sin(a)*q;let s=0,m=.55,f=.0030,w=1;for(let o=0;o<7;o++){let n=1-Math.abs(Wd.fbm(x*f+31+o*7,z*f+17,1)*2-1);n=n*n*w;w=cl(n*1.9);s+=n*m;m*=.5;f*=2.07}const e=ss(0,.42,v)*(1-ss(.82,1,v)*.4);p.setXYZ(j*(A+1)+i,x,-6+e*(.25+1.1*Wd.fbm(a*2.2+40,q*.002,2))*Math.pow(s,1.35)*300,z)}g.computeVertexNormals();const m=tm('cliff',{s:.010,b:9,nofar:1,crisp:1,alp:1,spec:.18,two:1});M(g,m,null,big,{cast:false}).frustumCulled=false}
// ---- the giant clock
export const FAR=new T.Group();big.add(FAR);export const HANDS={};
const NC=['#ff2f8e','#ff2f8e','#c03cff','#5a5bff','#1fb6ff','#22ffd0','#ffc43a'],HUE12=['#ff2f8e','#ff5f4a','#ffa62e','#ffd93e','#9dff5a','#35ffb0','#22e8ff','#3f9cff','#6a6bff','#a64bff','#e23cff','#ffc43a'];
export const nU={tm:U.tm,k:{value:1}};
const neonM=halo=>new T.ShaderMaterial({transparent:true,depthWrite:!halo,blending:halo?T.AdditiveBlending:T.NormalBlending,side:halo?T.DoubleSide:T.FrontSide,uniforms:nU,vertexShader:`attribute vec4 nc;varying vec2 vu;varying vec4 vc;uniform float tm;void main(){vu=uv;vc=nc;gl_Position=projectionMatrix*viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.);}`,
 fragmentShader:`varying vec2 vu;varying vec4 vc;uniform float tm,k;void main(){float p=.60+.60*pow(.5+.5*sin(vc.a*6.2832-tm*3.),3.);${halo?'float g=1.-abs(vu.y*2.-1.);g*=g*g*smoothstep(0.,.06,vu.x)*smoothstep(1.,.94,vu.x);gl_FragColor=vec4(vc.rgb*g*p*.85*k,1.);':'gl_FragColor=vec4(mix(vc.rgb,vec3(1.),.36)*p*2.1*k,1.);'}}`});
{const L=[],H=[];   // bars: [x,y,z,len,thick,colour,phase,turn about z,halo]
 const bar=(x,y,z,l,t,c,ph,rz=0,hs=5)=>{L.push([x,y,z,l,t,c,ph,rz]);H.push([x,y,z+t*.7+.1,l+1.5,hs,c,ph,rz])};
 const dark=tm('concrete',{s:.11,b:1.1,tint:'#3a2a78',spec:.9,gl:50,crisp:1}),mar=tm('marble',{s:.09,b:.6,tint:'#7a5ad0',spec:.9,gl:80,crisp:1}),gold=rayMat('#f2ad2e',{metal:1,rough:.08,f0:.9});
 // face
 M(cy(66,66,5,96).rotateX(PI/2),dark,[0,CY,-4]);const ft=tex(2048,2048,(c,w)=>{const m=w/2,g=c.createRadialGradient(m,m,40,m,m,m);g.addColorStop(0,'#4a1f9a');g.addColorStop(.45,'#1a0f52');g.addColorStop(1,'#0a0626');c.fillStyle=g;c.fillRect(0,0,w,w);c.translate(m,m);for(let i=0;i<24;i++){c.rotate(PI/12);c.fillStyle=i%2?'rgba(160,90,255,.16)':'rgba(60,200,255,.10)';c.beginPath();c.moveTo(0,0);c.lineTo(-70,-m);c.lineTo(70,-m);c.fill()}c.shadowBlur=26;for(const[r,l,q]of[[.97,16,'#ff3da0'],[.70,8,'#35e0ff'],[.66,4,'#ffd23e'],[.30,10,'#c77bff']]){c.strokeStyle=c.shadowColor=q;c.lineWidth=l;c.beginPath();c.arc(0,0,m*r,0,7);c.stroke()}for(let i=0;i<60;i++){c.save();c.rotate(i*PI/30);c.fillStyle=c.shadowColor=i%5?'#7fe8ff':'#ffd93e';c.fillRect(i%5?-5:-15,-m*.945,i%5?10:30,i%5?46:110);c.restore()}c.font='210px Bangers';c.textAlign='center';c.textBaseline='middle';['12','1','2','3','4','5','6','7','8','9','10','11'].forEach((s,i)=>{const a=i*PI/6;c.fillStyle='#fff';c.shadowColor=['#ff2f8e','#35e0ff','#ffd23e'][i%3];c.shadowBlur=50;c.fillText(s,sin(a)*m*.79,-cos(a)*m*.79)});c.font='150px Bangers';c.fillStyle='#ffe9a0';c.shadowColor='#ffb52e';c.fillText('NEW YEAR',0,m*.46)});
 M(new T.CircleGeometry(65,96),new T.MeshBasicMaterial({map:ft,fog:false}),[0,CY,-1.4],big,{cast:false});
 // rims, with running lights
 for(const[r,t,z,mt]of[[67,1.5,-1,gold],[WR,1.6,8,mar],[WR,1.6,-10,mar]])M(new T.TorusGeometry(r,t,12,140),mt,[0,CY,z]);
 for(let i=0;i<132;i++){const a=i/132*2*PI;for(const[r,z,c]of[[WR,9.9,HUE12[Math.floor(i/11)%12]],[70,.6,'#ffd76a']]){const x=sin(a)*r,y=CY+cos(a)*r;bar(x,y,z,r*2*PI/132*.72,.62,c,i/22,-a,r>80?6:3)}}
 for(let i=0;i<12;i++){const a=i*PI/6,x=sin(a),y=cos(a);const m=M(bx(2.2,20,2.2),dark,[x*76,CY+y*76,-2]);m.rotation.z=-a;bar(x*76,CY+y*76,-.6,18,.4,HUE12[i],.3,PI/2-a,4);for(const z of[-9,7]){const q=M(bx(1.1,1.1,1),dark,[x*WR,CY+y*WR,z]);q.scale.setScalar(2.6)}M(cy(.9,.9,20,10).rotateX(PI/2),gold,[x*WR,CY+y*WR,-1])}
 // hands
 const hand=(l,w,z,c)=>{const g=new T.Group();g.position.set(0,CY,z);FAR.add(g);const s=new T.Shape();s.moveTo(-w,-9);s.lineTo(-w*1.5,l*.62);s.lineTo(0,l);s.lineTo(w*1.5,l*.62);s.lineTo(w,-9);M(new T.ExtrudeGeometry(s,{depth:1.2,bevelEnabled:true,bevelSize:.3,bevelThickness:.3}),gold,null,g);const i=new T.Shape();i.moveTo(-w*.45,-5);i.lineTo(-w*.9,l*.60);i.lineTo(0,l*.88);i.lineTo(w*.9,l*.60);i.lineTo(w*.45,-5);M(new T.ShapeGeometry(i),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(1.9),fog:false}),[0,0,1.62],g,{cast:false});return g};
 HANDS.h=hand(45,2.4,2,'#ff3da0');HANDS.m=hand(60,1.5,5,'#35e0ff');M(cy(5,5,9,40).rotateX(PI/2),gold,[0,CY,4]);M(new T.CircleGeometry(3.6,30),new T.MeshBasicMaterial({color:new T.Color('#ffd93e').multiplyScalar(1.6),fog:false}),[0,CY,8.6],big,{cast:false});
 // legs and the plaza it stands on
 for(const s of[-1,1])for(const z of[-16]){const x0=s*74,x1=s*10,y0=1,y1=CY-4,l=Math.hypot(x1-x0,y1-y0),a=Math.atan2(y1-y0,x1-x0);const m=M(bx(l,7,7),dark,[(x0+x1)/2,(y0+y1)/2,z]);m.rotation.z=a;for(const o of[-2.6,2.6])bar((x0+x1)/2-sin(a)*o,(y0+y1)/2+cos(a)*o,z+3.7,l*.97,.5,s<0?'#ff2f8e':'#35e0ff',.1,a,5);M(bx(26,9,24),mar,[x0,5,z]);bar(x0,9.2,z+12.2,26,.5,'#ffd23e',.4)}
 M(cy(54,60,3,72),mar,[0,3,28]);M(cy(46,48,2,72),dark,[0,5,28]);for(let i=0;i<40;i++){const a=i/40*PI,x=cos(a),z=sin(a);bar(x*57,4.4,28+z*57,3,.4,HUE12[i%12],i/10,0,3)}
 // streets of light
 for(let i=-9;i<=9;i++){const x=i*25+12.5;for(let j=-8;j<=8;j++){const z=j*25-6;if(Math.hypot(x*.92,z)>225||Math.abs(x)<60&&z>-40)continue;for(const o of[-6,3])bar(x,2.3,z+o,.5,.5,(i+j)%2?'#ffb060':'#ff4f7a',(j+i*.3)/4,0,2.2)}}
 // a stage for every hour
 const PW=[0,27,27,48,27,29,42,40,29,37,36,28,36];for(let k=1;k<=12;k++){const[x,y,z]=O[k],w=PW[k],dy=k===6||k===8?1.55:0,c=HUE12[k-1],d0=k===12?-17.4:-11.5,d1=k===12?17.4:10.4,dm=(d0+d1)/2,D=d1-d0,yy=y-dy;M(bx(w,2.2,D),mar,[x,yy-1.25,z+dm]);M(bx(w*.86,2.2,D*.8),dark,[x,yy-3.4,z+dm]);M(cy(D*.36,2.6,6,4).rotateY(PI/4),dark,[x,yy-7.4,z+dm],big,{sc:[w/D*.9,1,1]});M(new T.SphereGeometry(2.2,22,16),gold,[x,yy-10.6,z+dm]);
  bar(x,yy-.55,z+d1+.2,w+.8,.7,c,.0,0,11);bar(x,yy-2.0,z+d1+.2,w+.8,.32,HUE12[(k+4)%12],.4,0,6);bar(x,yy-3.6,z+dm+D*.4+.2,w*.84,.3,c,.7,0,5);
  if(k!==12){const hh=k===3||k===7||k===8||k===9||k===10?15.2:k===6?14.8:8.2;for(const s of[-1,1])bar(x+s*(w/2-.2),y+hh/2,z+d1-20.6,hh,.6,HUE12[(k+6)%12],.5,PI/2,6)}}
 const mk=(A,halo)=>{const G0=halo?new T.PlaneGeometry(1,1):bx(1,1,1),I=new T.InstancedMesh(G0,neonM(halo),A.length),nc=new Float32Array(A.length*4),o=new T.Object3D(),cc=new T.Color();A.forEach(([x,y,z,l,t,c,ph,rz],i)=>{o.position.set(x,y,z);o.rotation.set(0,0,rz);o.scale.set(l,t,halo?1:t);o.updateMatrix();I.setMatrixAt(i,o.matrix);cc.set(c);nc.set([cc.r,cc.g,cc.b,ph],i*4)});G0.setAttribute('nc',new T.InstancedBufferAttribute(nc,4));I.frustumCulled=false;I.renderOrder=halo?34:0;big.add(I);return I};mk(L,false);mk(H,true)}
