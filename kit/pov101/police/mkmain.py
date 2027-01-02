M=open('main_src.js').read().split('\n');l=lambda a,b=None:M[a-1:(b or a)]
o=[]
o.append("import {T,W,H,R,INK,cv,tex,U,Q,RT,CONE,L4,C4,RIM,shoot,weather,Sprites,sky,dustT,dotT} from './core.js';")
o.append("import {nU,scene,sun,G,big,HIDE,UP,O,A,ACT,crowd,clouds,skyM,h,NL} from './build.js';")
o+=[q.replace("l==='H'?1:+l","l==='H'?2:+l") for q in l(3,7)]
o.append("const AR=[0],DP=[we('h3')+.35],XD={};for(let k=1;k<=NL;k++){const q=IDS(k);AR[k]=w(q[0])-.15;DP[k]=we(q.at(-1))+.30+(XD[k]||0)}DP[NL]=1e3;")
o+=l(9,17)
o.append(r"""const LK={map:V('neon',{dens:.0015,den:.3,si:2.0,au:[.34,.34,.78],ad:[.40,.16,.42],exp:1.4}),
 1:V('day',{dir:[7,9,9],si:3.9,au:[.50,.56,.80],fa:c3('#9cc4f6'),fb:c3('#ffe0c0')}),
 2:V('neon',{dir:[-5,7,10],si:2.6,sun:c3('#b8c0ff'),au:[.40,.38,.80],ad:[.44,.20,.50],exp:1.42,den:.3}),
 3:V('inn',{dir:[6,8,10],si:2.7,sun:c3('#ffe4c0'),au:[.40,.44,.66],ad:[.34,.26,.34],rim:[1,.5,.6],exp:1.12}),
 4:V('gold',{dir:[5,7,10],si:4.2,exp:1.04,au:[.46,.44,.74]}),
 5:V('gold',{k:'dusk',dir:[7,6,10],si:4.0,sun:c3('#ffc8a0'),fa:c3('#8a5ac0'),fb:c3('#ff9a8a'),au:[.50,.40,.78],ad:[.44,.26,.36],exp:1.08,cs:.2,dens:.0016}),
 6:V('inn',{dir:[5,9,11],si:3.2,exp:1.12})};
const TRK=[[0,2],[DP[0]-.05,2],[DP[0]+.25,'map']];for(let k=1;k<=NL;k++){TRK.push([AR[k]-.95,'map'],[AR[k]-.35,k]);if(k<NL)TRK.push([DP[k]+.15,k],[DP[k]+.8,'map'])}TRK.push([DUR+1,6]);""")
o+=l(30,36)
o.append(r"""// trips between levels: pull far out, a different way each time, then dive in
K0.push([DP[0],2,0,1.5,.9,-5,3,3.4,44,0],map(DP[0]+.85,-15,5,330,90),map(AR[1]-.95,6,7,320,90));
const TR=[[17,6,318,92],[-20,8,312,92],[15,-2,312,98],[-16,9,306,104],[12,4,300,112]];
for(let k=1;k<NL;k++){const[az,el,d,y]=TR[k-1];K0.push(map(DP[k]+.85,az,el,d,y),map(AR[k+1]-.9,az*.5,el*.9,d*.92,y*.7+O[k+1][1]*.3))}
for(const k of[1,2,3,4,5]){const last=K0.filter(q=>q[0]<DP[k]&&q[0]>AR[k]-.5).sort((a,b)=>a[0]-b[0]).at(-1).slice();last[0]=DP[k];last[7]*=.96;last.c=0;last.hold=1;K0.push(last)}
{const q=K0.slice().sort((a,b)=>a[0]-b[0]).at(-1);K0.push([DUR+.1,...q.slice(1)])}""")
o+=l(44,52)
o.append("const FY=[0,.08,.08,.08,.08,.08,.1],ST={push:0,one:0,seat:0};")
p=M[53].replace("const POSE={","const POSE={salute:{armR:[428,262],bendR:.85,armL:[190,650],bendL:.2,squash:-.25,...ST},");o.append(p)
o.append(M[54].replace("'hatCol'","'hatCol','hold'"))
o.append(M[55].replace("t=tk(id,q[0]),","t=tk(id,q[0])-(q[0]==='0'?.11:0),").replace("k==='y'||k==='at'","k==='y'||k==='at'||k==='ride'"))
o.append(M[56].replace("isYou?1.6:1.25","1.35").replace("pp={...","pp={badge:0,jaw:0,stub:0,string:0,sack:0,ticket:0,shades:0,hold:'0',...").replace("a.name=name;","a.name=name;a.sz=s;"))
o+=l(58,60)
o.append(M[60].replace("lv==='H'?DP[0]+1.1","lv==='H'?DP[0]+.9").replace("AR[n]-3.2","AR[n]-2.2").replace("DP[n]+1.6","DP[n]+1.2"))
o+=l(62)
pl=M[63].replace("at=a.k,air=0","at=a.k,air=0,ride=0").replace("else if(k==='z')","else if(k==='ride')ride=q[2];else if(k==='z')")
o.append(r"""// ---------------- cars, cones, helicopter: where each thing is at any moment
const mvk=(t,K)=>{let i=0;while(i<K.length-1&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1];if(!b||b[5])return a.slice(1,5);const u=ss(a[0],b[0],t);return[1,2,3,4].map(j=>lerp(a[j],b[j],u))};
const TA=w('1a',5,-.02),TG=w('6g',2,-.02),RUN=1.25;   // he drives through the cones twice
const cop1=t=>{const g=t>=w('6g')-.3,a=g?TG:TA,s=t-a;if(s<0)return[-6,0,1.3,0];const u=cl(s/RUN),x=lerp(-6,8.4,u*u*(1.6-.6*u));if(g&&t>w('6g',5,.05))return[-6,0,1.3,0];return[x,Math.abs(sin(x*1.9))*.13*(u<1),1.3+sin(x*.8)*.18,sin(x*1.1)*.05*(u<1)]};
const car2=t=>mvk(t,[[AR[2]-3,-16,0,1.5,0],[w('2a'),-16,0,1.5,0],[w('2a',2),1,0,1.5,0]]),cop2=t=>mvk(t,[[-5,30,0,1.4,0],[w('2a',0,.05),-22,0,1.5,0,1],[w('2a',2,.25),-5.3,0,1.5,0],[w('2c',2,.05),-5.3,0,1.5,0],[w('2c',2,.1),-7,0,4.9,0,1],[w('2c',5,-.05),1.6,0,4.7,0],[w('2c',6,.3),17,0,4.7,0]]);
const heli=t=>{const a=w('5a',5,-.05),b=w('5b',6);if(t<a)return[-4.4,.45,-2,0];if(t<w('5b')-.05){const s=t-a,q=t>w('5a',8)-.01?.3:1;return[sin(s*2.4)*2.6*q,6.0+sin(s*3.7)*1.1*q,-1.2,sin(s*3.1)*.75]}if(t<b)return[-3.2+sin(t*2)*.3,5.6,-1.2,sin(t*2.6)*.16];return[lerp(-3.2,-15,ss(b+.2,b+3,t)),lerp(5.6,9,ss(b+.2,b+3,t)),lerp(-1.2,-8,ss(b,b+3,t)),.25*sin(t*5)]};
const RIDE=(a,at,n,t)=>{const[x,y,z,r]=at===1?cop1(t):at===5?heli(t):n===2?cop2(t):car2(t);if(at===5)return[x+.95*cos(r)-1.4*sin(r),y+.95*sin(r)+1.4*cos(r)-1.06,z+1.3];return a.p.goose?[x-.30,y+.98,z]:[x-.12,y+.66,z]};""")
o.append(pl.replace("const mvk","const mvk"))
o.append(" y=y??FY[at];if(ride){const q=RIDE(a,at,ride,t);x=q[0];y=q[1];z=q[2];vx=0;air=1}return{x,y,z,vx,at,air,ride}}")
o.append(r"""// crowds
const ring=(n,x0,x1,z0,z1,s=.95)=>[...Array(n)].map((_,i)=>[lerp(x0,x1,(i+.5)/n)+(h(i)-.5)*.7,lerp(z0,z1,h(i+7)),s*(.92+h(i+2)*.16)]);
const mkC=(k,L,a,b,md)=>{const c=crowd(k,L);c.a=a;c.b=b;c.md=md;return c};
const tW=w('4c'),ms=L=>(off=0)=>0,CRD=[
 mkC(2,[...ring(5,-12,-6.2,-6.4,-4.6),...ring(5,6.2,12,-6.4,-4.8)],-1,DP[0]+1,t=>t>w('h1',3)?[2,w('h1',3),0]:[0,-9,0]),
 mkC(2,[...ring(5,-11,-3,-6.2,-4.4),...ring(6,3,12,-6.4,-4.4)],AR[2]-2,DP[2]+1,t=>t>w('2c',4)?[3,w('2c',4),0]:t>w('2a',7)?[2,w('2a',7),0]:[0,-9,0]),
 mkC(4,[...ring(6,-7.4,-2.6,-9.4,-7.2),...ring(5,3.8,7.6,-9.4,-7.4),...ring(4,-2,2.4,-9.8,-8.4)],w('4b',3),DP[4]+1,t=>t>w('4c',2)?[1,w('4c',2),2]:t>tW-.1?[2,tW-.1,0]:[0,-9,0]),
 mkC(1,[...ring(4,-9,-4.2,-7.8,-6.4),...ring(4,3.4,9,-7.8,-6.4)],AR[1]-2,1e9,t=>{const a=t>w('6g')-.5?TG:TA;return t>a+2.2?[3,a+2.2,2]:t>a+.3?[2,a+.3,0]:[0,-9,0]})];""")
o+=l(74,80)
o.append(r"""const fl=(k,T0,p,n=18,s=.6)=>burst(k,T0,p,n,{t:dustT(),d:.8,v:2.6,w:1,up:1.1,s,grow:1.6,a:.6});
const cash=tex(128,64,c=>{c.fillStyle='#6fd07a';c.strokeStyle=INK;c.lineWidth=7;c.fillRect(4,4,120,56);c.strokeRect(4,4,120,56);c.fillStyle='#1a6a2a';c.font='48px Bangers';c.textAlign='center';c.textBaseline='middle';c.fillText('$',64,35)});
const bills=(k,T0,p,n,v=4,up=4)=>burst(k,T0,p,n,{t:cash,d:1.9,v,w:1,up,g:.72,s:.5,k:.55});
bills(2,w('h1',0,.5),[0,1.2,-7.4],26);bills(2,w('h1',3),[0,1.4,-5.4],60,6,5.5);bills(6,w('6b',0,.3),[-1.9,1.2,-3.6],40,4,4);
for(const a of[TA,TG])for(let i=0;i<3;i++)fl(1,a+.25+i*.3,[-3+i*4,.3,1.6],12,.8);burst(1,TA+1.3,[8.2,1.2,1.3],14,{t:puff,d:1.6,v:1.4,w:1,up:2.6,g:.3,s:1,grow:1.5,a:.6,c:['#8a84a0','#5a5670']});
burst(2,w('2c',2,.15),[-4,.4,4.8],20,{t:dustT(),d:1,v:3,w:1,up:.9,s:.9,grow:1.5,a:.6});fl(2,w('h2',8,.15),[0,.2,.4],26,.8);
const TD=w('4b',2,.02);fl(4,TD+.16,[0,.2,-3.4],34,1.0);burst(4,TD,[0,1.8,-2.8],26,{t:cft,d:1.1,v:5,w:1,up:3,s:.16,c:['#e8402f','#ff6a4f','#fff']});
sprL(4,conf(130,17,-10,-3,7),w('4c',2),DP[4]+1);sprL(6,conf(120,15,-7,1,8),w('6e',3),w('6f')-.05);
const TL=w('5b',6,.84);fl(5,TL,[1.9,.2,-.9],26,.9);bills(5,w('5c',0,.1),[6.2,1.2,-3],24,3,3.4);
burst(6,w('6x',6,.04),[1.2,.2,-1.0],18,{t:spk,d:.5,v:4,w:1,up:1.6,s:.4,c:['#ffe04a','#fff']});burst(3,w('3c',4),[2.5,1.7,-2],26,{t:cft,d:1.5,v:1.6,w:1,up:1.2,g:.9,s:.08,c:['#8fd0e8','#fff','#ffe08a']});
// little stars round a dizzy head, steam, and the long Z's of the sleepers
const zT=tex(128,128,c=>{c.font='120px Bangers';c.textAlign='center';c.textBaseline='middle';c.lineWidth=18;c.lineJoin='round';c.strokeStyle=INK;c.strokeText('Z',64,70);c.fillStyle='#8af0ff';c.fillText('Z',64,70)});
for(const[x,z]of[[-2.1,1.6],[-.1,1.2]])sprL(4,new Sprites(3,zT,(i,t)=>{const u=(t*.55+i/3)%1;return{x:x+.35+u*.5+sin(t*3+i)*.1,y:2.1+u*1.2,z:z+.1,s:.2+u*.3,a:1-u*u}}),AR[4]-1,w('4b'));
const starT=tex(64,64,c=>{c.fillStyle='#ffe04a';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();for(let i=0;i<10;i++){const a=i*PI/5-PI/2,r=i%2?12:28;c.lineTo(32+cos(a)*r,33+sin(a)*r)}c.closePath();c.fill();c.stroke()});
const dizzy=(k,a,b,p)=>sprL(k,new Sprites(5,starT,(i,t)=>{const q=t*4+i*1.257;return{x:p[0]+cos(q)*.55,y:p[1]+sin(q*2)*.07,z:p[2]+sin(q)*.3,s:.2}}),a,b);dizzy(1,w('1a',8,.1),w('1b'),[-1.4,2.35,-1.8]);""")
o.append(M[107])
o.append(r"""const sir=t=>Math.floor(t*7)%2,LTS={1:t=>({p:[[-5.9,2.6,2.6,5,'#ffe8d0',.5]],c:[]}),
 2:t=>{const q=cop2(t),f=sir(t);return{p:[[0,3,-5.6,8,'#ffc860',1.5],[-9,3.4,-6.4,8,'#ff5fb0',1.3],[9,3.4,-6.4,8,'#35c8ff',1.3],t<w('2a')?[f?-4:4,3,2,9,f?'#ff2a4a':'#2a7aff',1.0]:[q[0],3.4,q[2]+1,8,f?'#ff2a4a':'#2a7aff',Math.abs(q[0])<14?1.6:0]],c:[[[-5.6,5.2,-3.9],[0,-1,.1],34,6,'#ffc873',.9],[[5.6,5.2,-3.9],[0,-1,.1],34,6,'#ffc873',.9]]}},
 3:t=>({p:[[5.5,2.5,-5.6,6,'#ffd27a',1.6],[-7.2,4,-7.4,6,'#8a6bff',1.3],[.3,5.4,-6.4,7,'#ffb0a0',.9],[.4,3.6,2.4,7,'#ffe0c0',.45]],c:[[[.3,7.4,-4.6],[0,-.8,-.9],30,8,'#ffe0b0',.9]]}),
 4:t=>t>w('4b',4)?{p:[[0,2.9,-5.4,5,'#ffc040',1.3],[-5,4.6,-7,9,'#ffd0e0',1.2],[5,4.6,-7,9,'#ffe0c0',1.2],[0,4,-2,8,'#fff0e0',.8]],c:[]}:{p:[[1.9,3.2,-2.3,4,'#ffd27a',1.2],[-4.4,3.5,-2.2,4,'#ffd88a',.8],[4.4,3.5,-2.2,4,'#ffd88a',.8]],c:[]},
 5:t=>({p:[[1.6,3,-9.8,8,'#ff2f8e',1.4],[6.2,1.6,-2.6,4,'#7dff8a',.5],[...heli(t).slice(0,1),heli(t)[1]+2.4,0,7,sir(t)?'#ff2a4a':'#2a7aff',.7]],c:[]}),
 6:t=>({p:[[4.5,2.8,-2.9,4,'#ffd27a',1.0],[-5.4,3,-7.6,6,'#ffe9b0',t>w('6a',3)?1.8:.1],[0,6,-3,10,'#ffe0c0',.8],[3.2,4.6,-7.6,6,'#b88aff',.8]],c:[[[-5.4,5.2,-9.4],[.1,-.5,1],26,9,'#ffe9b0',t>w('6a',3)?1.3:0]]})};""")
o.append("const RTS={};const yM=(k,y)=>[0,1,0,-(O[k][1]+y)];const MIR={2:yM(2,.04),6:yM(6,.05)};")
o+=l(118,120)
o.append("const NAMES=['','THE CADET','PATROL OFFICER','THE DETECTIVE','THE SERGEANT','THE CAPTAIN','THE CHIEF'],PC=['','#6fd0ff','#ff86c8','#c79bff','#ffb52e','#ff6a5a','#ffe04a'],pv3=new V3();")
o.append("const at=t=>{for(let k=NL;k>0;k--)if(t>=(k===1?w('L1')-.45:DP[k-1]+.55))return k;return 0};")
s='\n'.join(l(123,125))
s=s.replace("||t>tSTOP)return;if(t<w('h4')-.6||/^[2-6]/.test(TM.find(s=>t<s.t1)?.id||'')&&KK[segAt(t)].j)return;",")return;").replace("sy=seaY(t),dr=[1,2,3,4,5].filter(k=>O[k][1]<sy-2).length","dr=0").replace("O[k][1]+9","O[k][1]+10").replace("h5=w('h4',4)","h5=w('L1')-.45").replace("ss(c0+.8,c0+2.0,t)","ss(c0+.45,c0+1.25,t)").replace("i*.13","i*.06")
o.append(s)
o.append(M[125].replace("NAMES[k].length>11?136:160","NAMES[k].length>12?150:170"))
o.append("""function titles(t){for(let k=1;k<=NL;k++)title(t,'L'+k,k,AR[k]+.12);const a=DP[0]+.28,b=w('L1')-.05;if(t>a&&t<b){const e=1-ss(b-.2,b,t),L=[['YOUR LIFE AS',0,165,'#fff',215],['EVERY',.16,190,'#ffe04a',385],['POLICE RANK',.3,225,'#6fd0ff',575]];for(const[s,d,z,c,y]of L){if(t-a<d)continue;const k=back((t-a-d)/.25)*e;if(k<.15)continue;C.save();C.translate(W/2,y);C.scale(k,k);C.rotate(-.03);stroke(C,s,0,0,z,c,.19);C.restore()}}}""")
o.append(M[127].replace('.length<19','.length<21'))
o.append(r"""// hits: every big sound shakes the picture and punches in, the biggest ones throw speed lines
const BIG={'HONK!':1.3,'CRUNCH!':1.9,'BONK!':1.5,'SMACK!':1.7,'SLAM!':2,'THUD!':1.9,'CLUNK!':1.9,'HIRED!':1.2,'SURPRISE!':1.3,'AAAAH!':1.1,'11 BANKS!':1.2,'$$$':.8,'YOU.':.8};
const HIT=POPS.map(([l,i,s])=>[w(l,i)-.02,BIG[s]??.3,BIG[s]>1.2]).sort((a,b)=>a[0]-b[0]);
const hits=t=>{let sh=0,zm=0;for(const[a,s]of HIT){if(a>t)break;const d=t-a;if(d>2.2)continue;sh+=s*Math.exp(-d*6.5);zm=Math.max(zm,s*(d<.1?d/.1:Math.exp(-(d-.1)*1.5)))}return[Math.min(2.2,sh),Math.min(1.7,zm)]};
function ink2(t){for(const[a,s,b]of HIT){if(a>t)break;const d=t-a;if(!b||d>.42)continue;const q=d/.42;C.save();C.translate(W/2,H*.46);for(let i=0;i<34;i++){const A=i/34*6.283+h(i+Math.floor(t*12))*.16,wd=.010+.022*h(i*3+Math.floor(t*12)),r0=(680+h(i*7)*260)*(1+q*.5),r1=1500;C.fillStyle=i%3?'rgba(255,255,255,'+.85*(1-q)+')':'rgba(12,7,16,'+.75*(1-q)+')';C.beginPath();C.moveTo(cos(A)*r0,sin(A)*r0);C.lineTo(cos(A-wd)*r1,sin(A-wd)*r1);C.lineTo(cos(A+wd)*r1,sin(A+wd)*r1);C.fill()}C.restore()}}""")
o.append(M[128])
o.append("const setCam=t=>{const r=rig(t),[sh,zm]=r.d<40?hits(t):[0,0],q=sh*.0042*Math.min(9,r.d);cam.position.set(r.pos[0]+sin(t*83)*q,r.pos[1]+sin(t*97+1)*q,r.pos[2]);cam.up.set(0,1,0);cam.fov=r.fov*(1-zm*.085);cam.near=r.d>100?4:r.d>35?1:.12;cam.far=r.d>100?3400:2600;cam.updateProjectionMatrix();cam.lookAt(...r.p);cam.rotateZ(r.roll+sin(t*71)*sh*.006);cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();return r};")
o.append(M[130])
o.append(r"""// moving parts of the sets
const cg=(g,q)=>{g.position.set(q[0],q[1],q[2]);g.rotation.z=q[3]};
function props(t){{const u=G[1].userData,q=cop1(t),g6=t>=w('6g')-.3,a=g6?TG:TA,rst=g6&&t>w('6g',5,.05);cg(u.cop,q);u.cop.visible=t<w('1b')+9||g6;u.cop.userData.roll(q[0]);u.cop.userData.sir(t,t>a||g6);u.cones.forEach((c,i)=>{const x=-2.9+i*1.25,z=1.3+(i%2?.25:-.25);let th=a;{for(let s=0;s<RUN;s+=.02)if(cop1(a+s)[0]+2.4>x){th=a+s;break}}const s=t-th;if(s<0||rst){c.position.set(x,.07,z);c.rotation.set(0,0,0);return}const v=[5+h(i)*6,7+h(i+3)*5,(h(i+6)-.45)*7],T1=v[1]/9,u2=Math.min(s,T1*1.0),X=x+v[0]*Math.min(s,T1)*.6,Z=z+v[2]*Math.min(s,T1)*.6,Y=Math.max(.3,.07+v[1]*s-9*s*s*.5*1);c.position.set(X,s<T1*2?Y:.3,Math.min(5,Z));const r=s<T1*2?s*9:T1*18;c.rotation.set(r*(h(i+1)-.3),r*.3,s<T1*2?-r:1.57)})}
 {const u=G[2].userData,a=car2(t),b=cop2(t);cg(u.car,a);cg(u.cop,b);u.car.visible=t>AR[2]-1;u.cop.visible=t>AR[2]-1;u.car.userData.roll(a[0]);u.cop.userData.roll(b[0]);u.cop.userData.sir(t);const W_=u.car.userData.win,q=ss(w('2a',5,.05),w('2a',6,.15),t);W_.visible=q<.98;W_.position.y=2.2-.62*q;W_.scale.y=Math.max(.02,1-q);const D_=u.car.position;if(t>w('2c',1)&&0)D_.x=99}
 {const u=G[4].userData,s=t-TD,F=u.front.visible=t<tW-.06;u.door.visible=t<tW-.06;u.door.rotation.x=s<0?0:-Math.min(1.5,s*s*40)-(s>.2?.1*Math.abs(sin((s-.2)*16))*Math.exp(-(s-.2)*6):0);u.mop.visible=t<tW;u.mop.position.set(2.0,.08,1.7);u.mop.rotation.z=.04*sin(t*1.7);u.mop.scale.setScalar(1.05)}
 {const u=G[5].userData,q=heli(t);cg(u.heli,q);u.heli.userData.spin(t>AR[5]+.2?t:0);u.loot.visible=t>w('5b')-.1}
 {const u=G[6].userData,a=w('6a',3),q=t<a?0:back((t-a)/.5);u.doors.forEach((d,i)=>d.rotation.y=(i?-1:1)*-1.75*q);u.loot.visible=t>w('6b')&&t<w('6f');[1,2,3,5].forEach((i,n)=>{const s=cl((t-w('6b',i===1?0:i-1,.1))/.28),c=u.loot.children[n];c.scale.setScalar(Math.max(.001,back(s)*[.95,.85,.8,.8][n]))});u.app.visible=t>w('6c')-.2&&t<w('6d');u.app.position.set(0,20,0);u.photo.visible=t>w('6d',4)&&t<w('6d',11);u.photo.position.set(6,20,0);u.pq[0].visible=t<w('6f')-.05;u.pq[1].visible=!u.pq[0].visible}}""")
f='\n'.join(l(138,161))
import re
f=f.replace("L=JL==='map'&&t>tWAVE-.1?look(t):JL&&t<tWAVE?{...LK[JL],ka:LK[JL].k,kb:LK[JL].k,f:0}:look(t)","L=JL?{...LK[JL],ka:LK[JL].k,kb:LK[JL].k,f:0}:look(t)")
f=f.replace("Q.rain.value=k===5?near*.8:0","Q.rain.value=0").replace("&&!(i<4&&t>DP[4]+1&&t<tWAVE+.2)","")
i=f.index("  // the sea, the couch");j=f.index("  // people");f=f[:i]+"  nU.k.value=lerp(1,.6,near);props(t);\n"+f[j:]
f=f.replace("||a.lv==='H'&&(t>=AR[1]-2.6||a.name!=='you'&&t<w('h3')-.15)||a.lv==='1'&&t<AR[1]-2.6)",")")
f=f.replace("a.p.face=p.vx<0?-1:1;a.p.turn=a.p.walk?(p.vx<0?-.5:.5):0;","if(a.p.goose){const lk=a.q?.look?.[0]||0;a.flip=p.vx?(p.vx<0?-1:1):lk<-.15?-1:1}else{a.p.face=p.vx<0?-1:1;a.p.turn=a.p.walk?(p.vx<0?-.5:.5):0}a.g.scale.setScalar(a.sz*(p.ride?(p.at===5?.78:.94):1));")
f=re.sub(r"if\(c\.on\)\{const calm=.*?;c\.up\(t,cam,ti,calm\);","if(c.on){c.up(t,cam,ti,off=>c.md(t));",f)
f=f.replace("['rain',k===5?near*.55:0],['snow',k===1||k===4?near*.22:0],['dust',(k===5?.1:.6)*near]","['rain',0],['snow',0],['dust',.5*near]")
f=f.replace("pins(cam,t,r.d);titles(t)","pins(cam,t,r.d);ink2(t);titles(t)")
o.append(f);o.append(M[161]);o.append(M[163]);o.append(M[164])
o.append("window.DUR=DUR;window.EV={AR,DP:DP.slice(0,6),TA,TG,TD,TL,tW,DUR,CUTS:KK.filter(q=>q.c).map(q=>+q.t.toFixed(3))};window.CUTS=KK.filter(q=>q.c).map(q=>+q.t.toFixed(3));window.READY=1;")
open('main.js','w').write('\n'.join(o))
