L=open('main_old.js').read().split('\n');l=lambda n:L[n-1]
o=[]
o.append("import {T,W,H,R,INK,cv,tex,U,Q,RT,CONE,L4,C4,RIM,COOL,shoot,weather,Sprites,sky,dustT,dotT} from './core.js';")
o.append("import {scene,sun,G,big,HIDE,UP,O,A,ACT,crowd,clouds,skyM,h,NL,SEA,P3,KID5,PN,PILS,pillow} from './build.js';")
o.append("import {NZ} from './world.js';import {ACTORS,D,POPS} from './script.js';import {PR,CAST} from './props.js';")
o+=[l(4),l(5)]
o.append(l(6))
o.append("const lineLv=id=>/^h/.test(id)?'H':+id.match(/^\\d+/)?.[0],lvN=l=>l==='H'?1:+l,IDS=k=>TM.filter(s=>!/^[Lh]/.test(s.id)&&parseInt(s.id)===k).map(s=>s.id);")
o.append("const AR=[0],DP=[we('h3')+.12],XD={5:.3};for(let k=1;k<=NL;k++){const q=IDS(k);AR[k]=w(q[0])-.15;DP[k]=we(q.at(-1))+.42+(XD[k]||0)}DP[NL]=1e3;")
o+=[l(9),l(10)]+[l(i) for i in range(11,18)]
o.append("""const LAV={fa:c3('#6a4a8e'),fb:c3('#ffa25a')};
const LK={map:V('inn',{k:'dusk',dir:[7,6.5,9],sun:c3('#ffd8b0'),si:4.2,fa:c3('#7a5aa0'),fb:c3('#ff9a6a'),dens:.0017,au:[.46,.42,.74],ad:[.95,.36,.13],exp:1.08,rim:[1,.66,.3],den:.12,ray:[1,.7,.45],cs:.35,sat:1.2,sa:1.16}),
 1:V('inn',{k:'morning',dir:[6,8,9],si:3.5,sun:c3('#fff0d8'),au:[.56,.54,.74],ad:[.95,.40,.16],rim:[1,.66,.28],fa:c3('#8a78b8'),fb:c3('#ffb888'),exp:1.06}),
 2:V('day',{dir:[7,9,9],si:3.3,au:[.54,.56,.76],ad:[.95,.42,.18],rim:[1,.7,.32],cs:0,exp:1.04}),
 3:V('day',{au:[.50,.58,.80],ad:[.90,.42,.18],rim:[1,.72,.34],fa:c3('#a8b8e8'),fb:c3('#ffd8a8')}),
 4:V('gold',{dir:[10,5,9],au:[.50,.40,.66],ad:[.70,.32,.18],fa:c3('#a06a9a'),fb:c3('#ffb060'),si:4.6,exp:1.0}),
 5:V('night',{k:'night',dir:[-6,8,8],si:2.9,sun:c3('#c8d4ff'),au:[.46,.52,.86],ad:[.85,.34,.14],rim:[1,.6,.26],fa:c3('#2c2c6c'),fb:c3('#54509a'),dens:.0022,exp:1.3,den:.2,ray:[.7,.55,1]}),
 6:V('inn',{k:'morning',dir:[8,5.5,9],si:4.2,sun:c3('#ffdcc0'),au:[.58,.52,.78],ad:[.62,.38,.34],rim:[1,.8,.5],fa:c3('#b89ad0'),fb:c3('#ffc8a0'),dens:.0016,exp:1.08}),
 free:V('day',{dir:[7,10,9],si:4.4,au:[.56,.64,.80],ad:[.40,.46,.34],fa:c3('#a8d0f8'),fb:c3('#ffeec8'),dens:.0013,exp:1.06}),
 ceil:V('gold',{k:'dusk',dir:[3,11,6],si:3.4,sun:c3('#ff8a3a'),au:[1.15,.46,.16],ad:[.40,.24,.26],fa:c3('#8a3a4a'),fb:c3('#ff7a2a'),dens:.0022,exp:1.06,rim:[1,.5,.12]})};
const tSTOP=w('6e',4,.06),tWAVE=w('6e',4,.44),tCEIL=w('6g',4,-.12);
const TRK=[[0,1],[DP[0]-.1,'map']];for(let k=1;k<=NL;k++){TRK.push([AR[k]-1.5,'map'],[AR[k]-.5,k]);if(k<NL)TRK.push([DP[k]+.35,k],[DP[k]+1.3,'map'])}TRK.push([tWAVE-.02,6],[tWAVE,'map'],[tWAVE+1.3,'free'],[tCEIL-.01,'free'],[tCEIL+.15,'ceil'],[DUR+1,'ceil']);""")
o.append(l(20))
o+=[l(21),l(22)]
o.append("const map=(t,az,el=11,d=270,y=78)=>[t,0,0,y,10,az,el,d,48,0];const K0=[];")
o.append("""// every shot is written by hand in script.js; each one is a cut, except the first of a level, which the flight glides into
for(const id in D){const lv=lineLv(id),o0=lvN(lv),c=D[id].cam;if(!c)continue;const first=TM.find(s=>lineLv(s.id)===lv&&!/^L/.test(s.id))?.id===id;
 c.split('|').forEach((q,i)=>{const[tt,p,az,el,d,f=47,r=0]=q.trim().split(/\\s+/),[pp,jj]=p.split('@'),k=jj===undefined?o0:+jj;const q2=[tk(id,tt)-(i===0?.1:0),k,...pp.split(',').map(Number),+az,+el,+d,+f,+r];if(id==='h1'&&i===0)q2[0]=-1;q2.jump=jj!==undefined;if(i||!first)q2.c=1;K0.push(q2)})}
// trips between levels: pull far out, a different way each time, then dive in
K0.push([DP[0],3,1.9,1.35,-.3,7,2,3.5,45,0],map(DP[0]+1.1,-16,8,270,72),map(w('h4',8),7,10,288,70),map(AR[1]-1.25,3,9,275,62));
const TR=[[15,13,282,70],[-22,8,262,76],[20,26,272,80],[-16,15,235,112],[18,17,185,138]];
for(let k=1;k<NL;k++){const[az,el,d,y]=TR[k-1];K0.push(map(DP[k]+1.35,az,el,d,y),map(AR[k+1]-1.15,az*.45,el*.9,d*.86,y*.5+O[k+1][1]*.5+8))}
{const q=K0.filter(q=>q.c&&q[1]===0&&q[0]>tWAVE-.3&&q[0]<tWAVE+.3)[0];K0.push([w('6f',0,-.18),0,0,76,10,10,13,275,50,0])}
for(const k of[1,2,3,4,5]){const last=K0.filter(q=>q[0]<DP[k]&&q[0]>AR[k]-.5).sort((a,b)=>a[0]-b[0]).at(-1).slice();last[0]=DP[k];last[7]*=.96;last.c=0;last.hold=1;K0.push(last)}
K0.push([DUR+.1,...K0.filter(q=>q[0]>tCEIL).sort((a,b)=>a[0]-b[0]).at(-1).slice(1)]);""")
o.append("const K=[];for(const q of K0.sort((a,b)=>a[0]-b[0])){if(K.length&&q[0]-K.at(-1)[0]<.06){if(q.c)K.pop();else continue}K.push(q)}")
o.append("const KK=K.map(q=>{const[t,l,x,y,z,az,el,d,f,r]=q;return{t,l,c:q.c,j:q.jump,p:[x+(l?O[l][0]:0),y+(l?O[l][1]:0),z+(l?O[l][2]:0)],v:[az,el,Math.log(d),f,r],d}});")
o+=[l(46),l(47),l(48)]
o.append("const jumpAt=t=>{const q=KK[segAt(t)];return q.j?(q.l||'map'):0};")
o.append(l(50).replace("Math.min(.22,u*.035)","Math.min(.2,u*.055)").replace("s*u*1.5","s*u*2.2"))
o.append(l(51))
o.append(l(52))
o.append("const FY=[0,.13,1.29,.5,.12,.05,.14],ST={push:0,one:0,seat:0};")
o.append(l(54).replace("sit:{...ST,seat:1,up:.86","sit:{...ST,seat:1,up:.86"))
o.append(l(55))
p=l(56).replace("else if(k==='x'||k==='z'","else if(k==='hop'){const[x,z,d,hh,y]=v.split(',').map(Number);a.hp.push([t,x,z,d,hh,y])}else if(k==='x'||k==='z'")
assert "a.hp.push" in p;o.append(p)
o.append("""const PEOPLE={};for(const lv in ACTORS){const n=lvN(lv);PEOPLE[lv]={};for(const name in ACTORS[lv]){let[p,x,z,s=1]=ACTORS[lv][name];const isYou=name==='you';const pp={...(isYou?{bag:1,seed:2}:{}),expr:'calm',...p,...POSE.rest,vis:'1'};const a=A(n,pp,x,FY[n],z,s,isYou?1.6:1.25);a.name=name;a.lv=lv;a.x0=x;a.z0=z;a.mv=[];a.set=[];a.hp=[];const M=[];
  for(const id in D)if(String(lineLv(id))===lv&&D[id][name])M.push(...parse(id,D[id][name],a));M.sort((p,q)=>p[0]-q[0]);""")
o.append(l(59))
o.append(l(60).replace("base.goose?{tilt:(r-.5)*.22,squash:r>.6?.25:0}:",""))
o.append("""  {const T1=lv==='H'?.3:AR[n]+.2;for(const L of[F,a.set])for(const q of L)if(q[0]<T1)q[0]-=60}a.acts=F;a.ev=[...a.set.map(q=>[q[0],q[1],q]),...a.mv.map(q=>[q[0],'go',q]),...a.hp.map(q=>[q[0],'hop',q])].sort((p,q)=>p[0]-q[0]||(p[1]==='at'?-1:0)-(q[1]==='at'?-1:0));a.t0=lv==='H'?-9:AR[n]-3.2;a.t1=lv==='H'?DP[0]+1.1:n===NL?DUR+1:DP[n]+1.6;PEOPLE[lv][name]=a}}""")
o.append("""for(const a of ACT){for(const e of a.ev)if(e[1]==='at')for(const f of a.ev)if(f!==e&&f[1]!=='go'&&f[1]!=='hop'&&Math.abs(f[0]-e[0])<.002)f[3]=1;for(const e of a.ev)if(e[3]||e[1]==='at')e[0]-=.101;a.ev.sort((p,q)=>p[0]-q[0])}
const sink=t=>{const a=w('1c');return t<w('h1')?0:t<a?.05*sin(t*1.7)+.05:.1+.95*Math.pow(cl((t-a)/(DP[1]+1-a)),1.5)};
function place(a,t){let x=a.x0,z=a.z0,y=null,vx=0,at=a.k,air=0;for(const[t0,k,q]of a.ev){if(t<t0)break;if(k==='go'){const[,X,Z,d]=q,u=cl((t-t0)/d),e=u*u*(3-2*u)*.4+u*.6;if(u<1){vx=X-x;const zz=Z-z;vx=Math.abs(vx)<.15?Math.sign(zz)*.01:vx}else vx=0;x=lerp(x,X,e);z=lerp(z,Z,e)}else if(k==='hop'){const[,X,Z,d,hh,Y1]=q,u=cl((t-t0)/d),y0=y??FY[at];vx=0;air=u<1?1:0;x=lerp(x,X,u);z=lerp(z,Z,u);y=lerp(y0,Y1??y0,u)+hh*4*u*(1-u)}else if(k==='x')x=q[2],vx=0;else if(k==='at'){at=q[2]||a.k;y=null}else if(k==='z')z=q[2],vx=0;else y=q[2]}
 y=y??FY[at];if(at===1&&a.name==='you'&&x<1)y-=sink(t);return{x,y,z,vx,at,air}}""")
o.append(l(64));o.append(l(65))
o.append("""const mkC=(k,L,a,b,kids)=>{const c=crowd(k,L,kids);c.a=a;c.b=b;c.kids=kids;return c};
const CRD=[mkC(2,[[-4.6,-6.3,.95,1.58],[-3.2,-6.4,1.0,1.58],[-1.5,-6.3,.92,1.58],[1.9,-6.4,1,1.58],[5.3,-6.2,.95,4.44]],AR[2]-3,DP[2]+2),
 mkC(3,P3.slice(5).map(([x,z])=>[x,z,.64,.38]),AR[3]-3,DP[3]+2,1),mkC(3,P3.slice(5).map(([x,z])=>[x,z,.64,.38]),-1,DP[0]+2,1),
 mkC(4,[...ring(6,-2.6,-.2,-5.2,-3.9,.95),...ring(6,2.9,7.6,-2.6,-1.5,.95),...ring(5,-10.5,-7.5,-2.4,1.2,.95),...ring(7,-6,8,-7.2,-6.6,.98)],AR[4]-3,DP[4]+2),mkC(4,[...ring(5,-3.2,2.6,-5,-4.2,.62),...ring(4,2,5,-.2,1.0,.6)],AR[4]-3,DP[4]+2,1),
 mkC(5,KID5,AR[5]-3,DP[5]+2,1),mkC(5,ring(7,6.8,12.6,-5,-1.6,.64),AR[5]-3,DP[5]+2,1),
 mkC(3,[...ring(10,-9,9,-5.4,-3.4,.97),...ring(4,4.4,8,-2.2,.4,.97)],tWAVE,DUR+1),mkC(3,[...ring(9,-8.5,9,-3.6,-2.2,.63),...ring(4,-8,-4.6,-1,1.5,.63)],tWAVE,DUR+1,1)];""")
o.append(l(67))
o+=[l(68),l(69),l(70),l(71),l(75),l(78)]
o.append("""// sparks over the whole map and over every set that touches the fire
const ember=(n,X,Z0,Z1,Y1,s)=>new Sprites(n,spk,(i,t)=>{const k=(t*(.10+h(i)*.12)+h(i+3))%1;return{x:(h(i+1)-.5)*X+sin(t*1.3+i)*X*.03,y:k*Y1,z:Z0+h(i+7)*(Z1-Z0)+cos(t+i)*.4,s:s*(.5+h(i+9))*(1-k*.6),a:Math.min(1,k*9)*(1-k)*1.1,c:i%3?'#ff9a3a':'#ffd87a'}},true);
{const s=ember(90,190,-60,140,120,3.2);s.k=0;s.a=-1;s.b=tWAVE+.4;scene.add(s.g);SPR.push(s)}
for(const[k,b]of[[1,DP[1]+2],[2,DP[2]+2],[3,DP[3]+2]])sprL(k,ember(46,16,-6,4,6.5,.16),-1,b);sprL(5,ember(70,22,-6,4,12,.2),AR[5]-3,DP[5]+2);sprL(4,ember(40,24,-7,6,9,.16),w('4c'),DP[4]+2);
// fat lava bubbles that swell and pop
const bubT=tex(128,128,c=>{const g=c.createRadialGradient(48,44,4,64,64,54);g.addColorStop(0,'#fff6b0');g.addColorStop(.35,'#ffb52e');g.addColorStop(1,'#e8401a');c.fillStyle=g;c.strokeStyle=INK;c.lineWidth=9;c.beginPath();c.arc(64,64,52,0,7);c.fill();c.stroke();c.fillStyle='rgba(255,255,255,.8)';c.beginPath();c.ellipse(44,42,12,8,-.6,0,7);c.fill()});
const bub=(n,spots)=>new Sprites(n,bubT,(i,t)=>{const P=1.3+h(i)*1.2,q=t/P+h(i+2),m=Math.floor(q),u=q-m,[x,z]=spots(i,m);return u>.72?null:{x,y:.02+u*.14,z,s:(.14+h(i+m)*.3)*Math.sin(Math.min(1,u/.6)*1.57)*(u>.66?1.25:1),a:u>.68?.4:1}});
sprL(1,bub(16,(i,m)=>[(h(i*3+m)-.5)*12,-1.2+h(i*7+m)*4.4]),-1,DP[1]+2);sprL(2,bub(12,(i,m)=>[(h(i*3+m)-.5)*12,-1.9+h(i*7+m)*3.4]),AR[2]-2,DP[2]+2);sprL(3,bub(16,(i,m)=>[(h(i*3+m)-.5)*15,.9+h(i*7+m)*3]),-1,DP[3]+2);
// smoke: burning shoes, hot trousers, the volcano
const smoke=(n,x,y,z,s,up,c)=>new Sprites(n,puff,(i,t)=>{const k=(t*.34+i/n)%1;return{x:x+sin(t*.8+i*2)*s*.5*k+k*s*.7,y:y+k*up,z:z+h(i)*.2,s:s*(.4+k*1.5),a:.75*(1-k)*Math.min(1,k*6),c}});
sprL(1,smoke(14,-.95,.3,-.3,.5,2.2,'#4a3a48'),-1,DP[1]+2);sprL(1,smoke(10,-5.6,3.6,-4.8,1.1,3.6,'#5a4656'),-1,DP[1]+2);{const s=smoke(26,-150,190,-330,70,190,'#4a3650');s.k=0;s.a=-1;s.b=1e9;scene.add(s.g);SPR.push(s)}
const fl=(k,T0,p,n=26)=>{burst(k,T0,p,n,{t:spk,d:.8,v:2.2,w:1,up:2.6,g:.8,s:.5,c:['#ff7a1e','#ffd23e','#ff4a1a']});burst(k,T0,p,12,{t:puff,d:1.0,v:1.6,w:1,up:2.2,g:.4,s:.6,grow:1.6,a:.7,c:['#4a3a44','#6a5660']})};
fl(1,w('1c',5,.1),[0,.7,-1.4]);burst(1,w('1c',5,.72),[3,.6,.7],14,{t:dustT(),d:.7,v:2,w:1,up:.7,s:.5,grow:1.5,a:.5});
fl(3,w('3b',10),[.6,.3,2.0],34);for(const[i,d,x]of[[0,.3,-2.7],[2,.3,-.5],[3,.18,.6]])fl(3,w('3c',i,d),[x,.4,-.3],18);burst(3,w('3c',4,.3),[1.8,.5,-.2],30,{t:cft,d:1.3,v:2.6,w:1,up:2.6,s:.13,c:CC});
{const TR0=w('3b',10),s=new Sprites(18,spk,(i,t)=>{const a=PEOPLE[3].greg,p=place(a,t-i*.03),on=t-i*.03>TR0+.05&&t<w('3c')-.1;return on?{x:p.x+(h(i+Math.floor(t*20))-.5)*.4,y:p.y+.55+h(i+Math.floor(t*17))*.3,z:p.z+.05,s:.7*(1-i/22),c:i%2?'#ff7a1e':'#ffd23e',a:.8}:null},true);sprL(3,s,TR0,w('3c'))}
burst(4,w('4b',5),[-.5,1.3,-.5],26,{t:cft,d:1.3,v:2.4,w:1,up:2.4,s:.13,c:['#ffe04a','#fff','#7dff8a']});
const tTHR=w('5b',1),tLAND=w('5b',5,.15),tHEAP=w('5d',2,1.15),tFALL=w('5d',2,.1);
burst(5,tLAND+.1,[4.35,-2.3,1.1],20,{t:spk,d:.7,v:2.4,w:1,up:2,s:.5,c:['#ff7a1e','#ffd23e']});burst(5,tHEAP,[.1,-1.2,.4],70,{t:cft,d:1.7,v:5,w:1,up:4.2,g:.7,s:.17,c:['#fff','#fff2dc','#ffe0ea']});burst(5,tHEAP,[.1,-1.2,.4],20,{t:puff,d:1.0,v:4.5,w:1,up:1.4,s:.7,grow:1.6,a:.22});
sprL(5,conf(90,16,-4,4,11),w('5d',5,.8),DP[5]+2);
// the word that ends it: a ring of light
burst(6,tSTOP,[1.75,1.7,-1.9],26,{t:spk,d:.6,v:9,w:1,up:1.5,s:.35,c:['#fff','#ffe9a0']});
sprL(3,conf(170,20,-7,5,10),tWAVE,tCEIL);
const mw=(a,x,z)=>{for(const i of a)sprL(3,new Sprites(5,tex(64,64,c=>{c.fillStyle='#ff4d7a';c.strokeStyle=INK;c.lineWidth=5;c.translate(32,30);c.beginPath();c.moveTo(0,22);c.bezierCurveTo(-44,-6,-24,-36,0,-12);c.bezierCurveTo(24,-36,44,-6,0,22);c.fill();c.stroke()}),(j,t)=>{const u=(t-w('6f',i,j*.1))/1.1;return u<0||u>1?null:{x:x+(h(j+i)-.5)*.7,y:.4+u*1.9,z:z,s:.22+.2*Math.min(1,u*4),a:1-u*u}}),w('6f',i),w('6g'))};mw([4,6],-2.1,1.5);mw([5,7],1.1,2.9);mw([5],-1.5,3.5);
// it drips
const dripT=tex(64,128,c=>{const g=c.createLinearGradient(0,0,0,128);g.addColorStop(0,'#ff7a1e');g.addColorStop(1,'#ffe060');c.fillStyle=g;c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.moveTo(32,6);c.quadraticCurveTo(62,82,52,100);c.arc(32,100,20,.1,3.04);c.quadraticCurveTo(2,82,32,6);c.fill();c.stroke()});
sprL(3,new Sprites(34,dripT,(i,t)=>{const k=(t*.55+h(i))%1;return{x:(h(i+4)-.5)*20,y:14-k*k*14.5,z:-8+h(i+6)*9,s:.3+h(i+2)*.25,k:2}}),tCEIL,DUR+1);""")
o.append(l(87).replace('HUE','HUE'));o.append(l(88))
o.append("""const lv_=(a=1.2)=>[[-3.2,.4,.4,9,'#ff6a1e',a],[3.2,.4,.6,9,'#ff6a1e',a]];
const LTS={1:t=>({p:[...lv_(1.3+.15*sin(t*3)),[-3.0,3.1,-3.3,6,'#ffb860',1.1],[0,4.6,1.5,9,'#ffe8d8',.45]],c:[[[3.7,5.4,-6.6],[-.5,-.62,.9],16,11,'#ffd0a0',.9]]}),
 2:t=>({p:[...lv_(1.1+.15*sin(t*3)),[-2.2,4.6,-3.4,6,'#ffc070',1.0],[.9,4.6,-3.4,6,'#ffc070',1.0]],c:[-2.2,.9].map(x=>[[x,5.0,-3.6],[0,-1,.04],32,4.6,'#ffc070',1.3])}),
 3:t=>({p:lv_(1.0+.15*sin(t*3)),c:[]}),
 4:t=>({p:[[.9,2.7,-2.4,6,'#ffb060',1.0],[-5.6,2.0,-1.4,6,'#ffb060',.9],[4.6,3.6,-1,7,'#ff8a5a',.7],[0,-.4,6,12,'#ff6a1e',t>w('4c',4)?1.6:.4]],c:[]}),
 5:t=>({p:[[0,-1.6,1,12,'#ff6a1e',2.0+.3*sin(t*4)],[0,-1.4,-5,11,'#ff7a2a',1.6],[-6,3.6,2,7,'#a8b0ff',.5],[6,3.6,2,7,'#a8b0ff',.5]],c:[[[0,-3,-1],[0,1,0],34,14,'#ff7a2a',1.1]]}),
 6:t=>({p:[[-4.4,1.3,-4.0,6,'#ffb860',1.5],[0,3.6,-1.2,7,'#ffe8d0',.5]],c:[[[3.5,10,2],[-.34,-.86,-.44],15,17,'#ffe0b0',.55]]})};
const RTS={4:t=>({g:[.5,.3,.3],gw:0,b:[[-9,0,-7,-3.5,4,-3,'#e0c8b8',0],[2,0,-7,9,3,-4.4,'#c86a5a',0]],s:[]})};
const yM=(k,y)=>[0,1,0,-(O[k][1]+y)];const MIR={2:yM(2,1.28),5:yM(5,0)};""")
o+=[l(102),l(103),l(104).replace('ss(t1-.18,t1,t));C.save()','ss(t1-.18,t1,t));if(k<.15)return;C.save()')]
o.append("""const NAMES=['','THE COUCH','THE KITCHEN','JUMP SCHOOL','PILLOW MARKET','THE GAP','THE TOP'],PC=['','#c79bff','#6fd0ff','#7dff8a','#ffb52e','#ff6a5a','#ffe04a'],pv3=new V3();
const at=t=>{for(let k=NL;k>0;k--)if(t>=(k===1?w('L1')-.45:DP[k-1]+1.25))return k;return 0};""")
o.append("""function pins(cam,t,d){let a=ss(90,170,d);if(a<=0||t>tSTOP)return;if(t<w('h4')-.6||/^[2-6]/.test(TM.find(s=>t<s.t1)?.id||'')&&KK[segAt(t)].j)return;const cur=at(t),sy=seaY(t),dr=[1,2,3,4,5].filter(k=>O[k][1]<sy-2).length,P=[...Array(NL)].map((_,i)=>{const k=i+1;pv3.set(O[k][0],O[k][1]+9,O[k][2]).project(cam);return[(pv3.x+1)/2*W,(1-pv3.y)/2*H]});C.save();C.globalAlpha=a;C.lineCap=C.lineJoin='round';for(const[c,l]of[[INK,15],['#fff6d8',7]]){C.strokeStyle=c;C.lineWidth=l;C.setLineDash([2,20]);C.lineDashOffset=-t*30;C.beginPath();P.forEach(([x,y],i)=>i>dr?C.lineTo(x,y):C.moveTo(x,y));C.stroke()}C.setLineDash([]);
  const c0=cur>1?DP[cur-1]:0,f=cur<2?1:ss(c0+.8,c0+2.0,t),h5=w('h4',4);P.forEach(([x,y],i)=>{if(i<dr)return;const k=i+1,on=k<=cur,s=(k===cur?1.3+sin(t*6)*.06:.95)*(t<h5+3?back((t-h5+.1-i*.13)/.3):1);if(s<=0)return;C.save();C.translate(x,y);C.scale(s*.84,s*.84);C.fillStyle=INK;C.beginPath();C.arc(0,0,59,0,7);C.fill();C.fillStyle=t<w('L1')||on?PC[k]:'#5a5670';C.beginPath();C.arc(0,0,48,0,7);C.fill();C.fillStyle='rgba(255,255,255,.35)';C.beginPath();C.ellipse(-14,-20,20,11,-.5,0,7);C.fill();stroke(C,String(k),0,5,74,'#fff',.22);C.restore()});
  if(cur){const B_=P[cur-1],A_=P[Math.max(0,cur-2)],x=lerp(A_[0],B_[0],f),y=lerp(A_[1],B_[1],f)-84-Math.abs(sin(t*5))*12-sin(f*PI)*50;C.save();C.translate(x,y);C.scale(.95,.95);C.fillStyle='#ff3b4e';C.strokeStyle=INK;C.lineWidth=9;C.beginPath();C.moveTo(0,36);C.bezierCurveTo(-52,-20,-36,-70,0,-70);C.bezierCurveTo(36,-70,52,-20,0,36);C.fill();C.stroke();stroke(C,'YOU',0,-94,50,'#fff',.24);C.restore()}C.restore()}
function title(t,id,k,b){const a=w(id,0)-.05;if(t<a||t>b+.3)return;const q=t-a,e=1-ss(b-.1,b+.3,t),s=back(q/.28)*e;if(s<.15)return;C.save();C.translate(W/2,250);C.scale(s,s);C.rotate(-.03);stroke(C,'LEVEL '+k,0,0,230,PC[k],.17);C.restore();const n=t-w(id,2);if(n>0){const s2=back(n/.25)*e;C.save();C.translate(W/2,438);C.scale(s2,s2);C.rotate(-.03);stroke(C,NAMES[k],0,0,NAMES[k].length>11?136:160,'#fff',.2);C.restore()}}
function titles(t){for(let k=1;k<=NL;k++)title(t,'L'+k,k,AR[k]+.12);const a=w('h4')-.05,b=w('L1')-.5;if(t>a&&t<b){const e=1-ss(b-.3,b,t),L=[['YOUR LIFE IF',0,150,'#fff',200],['THE FLOOR WAS',w('h4',4)-a,170,'#fff',350],['REALLY LAVA',w('h4',7)-a,225,'#ff7a1e',535]];for(const[s,d,z,c,y]of L){if(t-a<d)continue;const k=back((t-a-d)/.3)*e;if(k<.15)continue;C.save();C.translate(W/2,y);C.scale(k,k);C.rotate(-.03);stroke(C,s,0,0,z,c,.19);C.restore()}}}""")
o.append(l(114).replace("/^(L\\d+|Z1)$/","/^L\\d+$/"))
o.append("const cam=new T.PerspectiveCamera(48,W/H,.1,3000),mP=new T.Vector4(0,1,0,0),vp=new T.Matrix4(),tc=new T.Color(),cx=new V3();")
o+=[l(116),l(117)]
o.append("""// pillows in the air: [start, flight time, from, to, size, turn]
const PF=[...Array(PN)].map((_,i)=>{const s=KID5[i%KID5.length]||[0,-7,.6,4],r=Math.sqrt(h(i+2))*3.6,a=h(i+5)*6.283,l=Math.floor((1-r/3.7)*3.2);return{t0:w('5d',1)+.1+h(i+7)*1.15,d:.7+h(i+3)*.25,a:[s[0]+(h(i)-.5),s[3]+1.4,-6.2],b:[cos(a)*r*1.0,-2.75+l*.42+h(i+1)*.15,.3+sin(a)*r*.62],s:.62+h(i+9)*.3,r:h(i)*6,k:h(i+4)*9}}),PO=new T.Object3D();
const PT=pillow(G[5],0,0,0,.55,2);PT.visible=false;
function storm(t){const c=Array(8).fill(0),on=t>w('5d')-.2&&t<DP[5]+3;PF.forEach((p,i)=>{const I=PILS[i%8],u=cl((t-p.t0)/p.d),q=Math.max(0,t-tHEAP),dip=.5*Math.exp(-q*5)*sin(q*16)*(t>tHEAP?1:0);if(t<p.t0){PO.position.set(0,-99,0)}else PO.position.set(lerp(p.a[0],p.b[0],u),lerp(p.a[1],p.b[1],u)+5*u*(1-u)+(u>=1?dip*(1.2-Math.abs(p.b[0])*.3)+.05*sin(t*2+i):0),lerp(p.a[2],p.b[2],u));PO.rotation.set((1-u)*p.k,p.r,(1-u)*p.k*.7+.15*sin(p.r));PO.scale.setScalar(p.s);PO.updateMatrix();I.setMatrixAt(c[i%8]++,PO.matrix)});PILS.forEach((I,k)=>{I.visible=on;I.count=c[k];I.instanceMatrix.needsUpdate=true});
 const u=(t-tTHR-.05)/(tLAND-tTHR);PT.visible=t>tTHR+.05&&t<DP[5]+2;if(PT.visible){const v=cl(u);PT.position.set(lerp(-5.4,4.35,v),lerp(1.5,-2.75,v)+3.6*v*(1-v)*1.6,lerp(.8,1.1,v));PT.rotation.set((1-v)*7,v*3,(1-v)*9)}}
const seaY=t=>{const a=w('4c',4);if(t<a)return 0;if(t<DP[4]+2.6)return lerp(0,O[4][1]-7,ss(a,DP[4]+.4,t))+(O[5][1]-3-O[4][1]+7)*ss(DP[4]+.5,DP[4]+2.2,t);if(t<DP[5]+.6)return O[5][1]-3;if(t<tSTOP+.1)return lerp(O[5][1]-3,O[6][1]-14,ss(DP[5]+.6,DP[5]+2.4,t));return lerp(O[6][1]-14,0,ss(tWAVE+.3,tWAVE+1.2,t))};""")
f=l(120).replace("1/24","1/30").replace("L=JL?","L=JL==='map'&&t>tWAVE-.1?look(t):JL&&t<tWAVE?").replace("{...LK[JL]","{...LK[JL]")
o.append(f)
o.append(l(121));
o.append(l(122).replace("k===3?near:0","k===5?near*.8:0"))
o.append(l(123));o.append(l(124));
o.append("  for(let i=1;i<=NL;i++)G[i].visible=(r.d>38||i===k||cx.set(...O[i]).distanceTo(cp)<52)&&!(i<4&&t>DP[4]+1&&t<tWAVE+.2);")
o.append(l(126));o.append(l(127));o.append(l(128))
o.append("""  // the sea, the couch, the shoes, the rug
  {const y=seaY(t);SEA.m.position.y=y;SEA.l.forEach((m,i)=>m.visible=r.d<62&&(y<.01&&t<tWAVE||t>w('6f',0,-.12)));COOL.cc.value.set(O[6][0],0,O[6][2]);COOL.cw.value=t<tWAVE?-50:Math.pow(cl((t-tWAVE)/1.55),1.5)*900;SEA.c.visible=t>tCEIL;
   const u=G[1].userData,s=sink(t);u.couch.position.y=-s;u.couch.rotation.z=.05*sin(t*1.3)-Math.max(0,s-.15)*.13;u.tab.position.y=.04*sin(t*1.9)-.3*Math.exp(-Math.pow((t-w('1c',5,.85))*5,2));u.tab.rotation.z=.03*sin(t*1.5);const q=ss(w('1b',2),w('1b',9,.3),t);u.shoes.position.y=.08-.6*q;u.shoes.rotation.z=-.3*q;
   const R_=G[3].userData.rug,z=w('3b',10)-.02;R_.visible=t<w('3c')||t>tWAVE&&false;R_.position.y=.14+.02*sin(t*2)-Math.max(0,t-z)*.5;R_.rotation.z=t>z?Math.min(.9,(t-z)*2.4):0;R_.scale.setScalar(t>z?Math.max(.4,1-(t-z)*.6):1);storm(t)}""")
o.append(l(139));o.append(l(140))
o.append("""  for(const a of ACT){const on=t>=a.t0&&t<a.t1,p=place(a,t);if(!on||p.at!==k&&bd>50||bd>70||a.lv==='H'&&(t>=AR[1]-2.6||a.name!=='you'&&t<w('h3')-.15)||a.lv==='1'&&t<AR[1]-2.6){a.g.visible=false;continue}
    a.p.walk=Math.abs(p.vx)>0?(Math.abs(p.vx)>.02?1.15:.9):0;a.p.face=p.vx<0?-1:1;a.p.turn=a.p.walk?(p.vx<0?-.5:.5):0;
    a.g.position.set(O[p.at][0]+p.x,O[p.at][1]+p.y,O[p.at][2]+p.z);a.g.visible=true;a.draw(t,cam,ti,t);const q=a.q;if(q.vis==='0'){a.g.visible=false;continue}if(a.blob&&p.air)a.blob.visible=false}
  for(const c of CRD){c.on=c.k===k&&bd<60&&t>=c.a&&t<c.b;for(const q of c.ms)q.m.visible=c.on;if(c.on){const calm=c.k===5?t<w('5d'):c.k===4?t>w('4c',3):c.k===2?true:t<DP[0]+2?true:c.k===3&&t<tWAVE?t<w('3c',4):false;c.up(t,cam,ti,calm);c.face(cam)}}""")
o.append(l(147).replace("s.k===0?r.d>90","s.k===0?r.d>55"))
o.append(l(148).replace("['rain',k===3?near:0]","['rain',k===5?near*.55:0]").replace("['snow',k===12?near*.30:0]","['snow',k===1||k===4?near*.22:0]").replace("(k===3?.1:.6)","(k===5?.1:.6)").replace("[.86,.92,1]","n==='snow'?[.55,.48,.5]:[.86,.92,1]"))
o.append("  const mk=near>.02&&MIR[k]&&r.l===k?k:0;if(mk)mP.set(...MIR[mk]);const ra=mk?ss(.02,.7,near):0;")
o.append(l(150))
o.append("  C.globalAlpha=1;C.drawImage(R.domElement,0,0,W,H);pins(cam,t,r.d);titles(t);for(const[l,i,s,d,x,y,z,c,ro]of POPS)pop(s,W*x,H*y,z,t-w(l,i)+.04,d,c,ro);")
c=l(152).replace("H*.895","H*.735").replace("800 66px","800 84px").replace("lineWidth=17","lineWidth=21")
o.append(c)
# flash at stop, quick fade at the very end
o.append("  {const f=Math.exp(-Math.max(0,t-tWAVE)*7)*(t>=tWAVE?.75:0);if(f>.01){C.fillStyle=`rgba(255,246,220,${f})`;C.fillRect(0,0,W,H)}}")
o.append("  if(t>DUR-.35){C.fillStyle='rgba(6,2,14,'+ss(DUR-.35,DUR-.03,t)+')';C.fillRect(0,0,W,H)}")
o.append(l(154))
o.append("window.DUR=DUR;window.EV={AR,DP:DP.slice(0,6),tSTOP,tWAVE,tCEIL,tTHR,tLAND,tHEAP,DUR};window.CUTS=KK.filter(q=>q.c).map(q=>+q.t.toFixed(3));window.READY=1;")
open('main.js','w').write('\n'.join(o))
