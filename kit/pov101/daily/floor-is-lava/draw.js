// 2D drawn cast: ink outlines, round heads, bean bodies, stick limbs
export const INK='#0c0710';
export const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const lerp=(a,b,t)=>a+(b-a)*t;
export const rnd=s=>{let a=s*9301+49297;return()=>{a=(a*1103515245+12345)&0x7fffffff;return a/0x7fffffff}};
const shade=(h,k)=>{const n=parseInt(h.slice(1),16),f=v=>Math.max(0,Math.min(255,v*k|0));return`rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
const W=18;
function limb(c,x0,y0,x1,y1,bend,col,w=17){ // two-part curve with ink border
  const dx=x1-x0,dy=y1-y0,mx=(x0+x1)/2-dy*bend,my=(y0+y1)/2+dx*bend;
  for(const[s,l]of[[INK,w+10],[col,w-2]]){c.strokeStyle=s;c.lineWidth=l;c.lineCap='round';c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(mx,my,x1,y1);c.stroke()}
}
function stick(c,x0,y0,x1,y1,bend,col,w){const dx=x1-x0,dy=y1-y0;for(const[s,l]of[[INK,w+5],[col,w-5]]){c.strokeStyle=s;c.lineWidth=l;c.lineCap='round';c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo((x0+x1)/2-dy*bend*1.25,(y0+y1)/2+dx*bend*1.25,x1,y1);c.stroke()}}
// canvas space 640x900, feet at 880, head centre (320,255)
// the bodybuilder: k 0..1 swells the chest, shoulders and arms
const seg=(c,a,b,w0,w1,col)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l,ny=dx/l;const path=e=>{c.beginPath();c.moveTo(a[0]+nx*(w0+e),a[1]+ny*(w0+e));c.quadraticCurveTo((a[0]+b[0])/2+nx*(Math.max(w0,w1)*1.12+e),(a[1]+b[1])/2+ny*(Math.max(w0,w1)*1.12+e),b[0]+nx*(w1+e),b[1]+ny*(w1+e));c.arc(b[0],b[1],w1+e,Math.atan2(ny,nx),Math.atan2(-ny,-nx),true);c.lineTo(b[0]-nx*(w1+e),b[1]-ny*(w1+e));c.quadraticCurveTo((a[0]+b[0])/2-nx*(Math.max(w0,w1)*1.12+e),(a[1]+b[1])/2-ny*(Math.max(w0,w1)*1.12+e),a[0]-nx*(w0+e),a[1]-ny*(w0+e));c.arc(a[0],a[1],w0+e,Math.atan2(-ny,-nx),Math.atan2(ny,nx),true);c.closePath()};path(6);c.fillStyle=INK;c.fill();path(-5);c.fillStyle=col;c.fill()};
const orb=(c,x,y,r,col,hi)=>{c.beginPath();c.arc(x,y,r+6,0,7);c.fillStyle=INK;c.fill();c.beginPath();c.arc(x,y,r-5,0,7);c.fillStyle=col;c.fill();if(hi){c.fillStyle='rgba(255,240,210,.35)';c.beginPath();c.ellipse(x-r*.25,y-r*.38,r*.42,r*.24,-.4,0,7);c.fill()}};
function buffBody(c,p,k,skin,coat){const W=132+k*92,hy=700,L=(a,b)=>a+(b-a)*k;c.lineJoin='round';
  // neck and traps
  c.beginPath();c.moveTo(320-W*.92,430);c.quadraticCurveTo(320-90,350,320-60,330);c.lineTo(380,330);c.quadraticCurveTo(410,350,320+W*.92,430);c.closePath();c.fillStyle=skin;c.strokeStyle=INK;c.lineWidth=11;c.fill();c.stroke();
  // V-shaped trunk
  const T=()=>{c.beginPath();c.moveTo(320-W,430);c.bezierCurveTo(320-W-14,530,320-L(118,104),590,320-L(112,96),hy);c.quadraticCurveTo(320,hy+30,320+L(112,96),hy);c.bezierCurveTo(320+L(118,104),590,320+W+14,530,320+W,430);c.quadraticCurveTo(320,392,320-W,430);c.closePath()};T();c.fillStyle=skin;c.fill();c.save();c.clip();
  const g=c.createLinearGradient(200,420,460,700);g.addColorStop(0,shade(coat,1.2));g.addColorStop(.6,coat);g.addColorStop(1,shade(coat,.6));c.fillStyle=g;c.beginPath();c.moveTo(320-W*.62,400);c.quadraticCurveTo(320-W*.56,520,320-W*.98,560);c.lineTo(150,760);c.lineTo(490,760);c.lineTo(320+W*.98,560);c.quadraticCurveTo(320+W*.56,520,320+W*.62,400);c.lineTo(320+W*.40,400);c.quadraticCurveTo(320,560,320-W*.40,400);c.closePath();c.fill();c.strokeStyle=INK;c.lineWidth=7;c.stroke();
  c.fillStyle='#22304e';c.fillRect(120,650,400,120);c.fillStyle=INK;c.fillRect(120,646,400,7);
  c.strokeStyle='rgba(20,8,24,.75)';c.lineWidth=9;c.lineCap='round';for(const q of[-1,1]){c.beginPath();c.moveTo(320+q*5,508);c.bezierCurveTo(320+q*50,560,320+q*W*.72,545,320+q*W*.86,470);c.stroke()}c.beginPath();c.moveTo(320,470);c.lineTo(320,520);c.stroke();
  c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=10;c.font='56px Bangers';c.textAlign='center';c.textBaseline='middle';c.strokeText(p.logo||'BEAST',320,606);c.fillText(p.logo||'BEAST',320,606);c.restore();T();c.strokeStyle=INK;c.lineWidth=12;c.stroke();return W}
function buffArms(c,k,W,AL,AR,skin,t){for(const[q,A]of[[-1,AL],[1,AR]]){const sx=320+q*(W+4),sy=446,up=A[1]<430,out=Math.abs(A[0]-320);let e,f;if(up){e=[320+q*(W+92+k*22),506+Math.sin(t*3+q)*5];f=[320+q*(W+44+k*20),Math.min(330,A[1]-10)+Math.sin(t*3+q)*4]}else if(A[1]>560){e=[320+q*(W+88),572];f=[320+q*126,652]}else{e=[320+q*(W+82),548];f=[320+q*Math.min(W+70,Math.max(40,out)),A[1]]}
  seg(c,[sx,sy],e,58+k*12,46+k*6,skin);if(up){orb(c,(sx*.44+e[0]*.56),(sy+e[1])/2-34-k*14,44+k*20,skin,1);seg(c,[sx+q*10,sy+12],[e[0]-q*6,e[1]+4],44,40,skin)}seg(c,e,f,47+k*8,31+k*4,skin);orb(c,sx-q*4,sy-6,60+k*15,skin,1);orb(c,f[0],f[1],36+k*6,skin);c.strokeStyle=INK;c.lineWidth=6;c.lineCap='round';for(const o of[-12,2,16]){c.beginPath();c.moveTo(f[0]+o,f[1]-16);c.lineTo(f[0]+o,f[1]+2);c.stroke()}
  if(up&&k>.7){c.strokeStyle='rgba(150,70,40,.55)';c.lineWidth=5;c.beginPath();c.moveTo(e[0]+q*4,e[1]-22);c.quadraticCurveTo(e[0]+q*14,e[1]-60,f[0]+q*4,f[1]+66);c.stroke()}}}
export function person(c,p,t){
  const S=c.canvas.width/900;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,c.canvas.width,c.canvas.height);c.setTransform(S,0,0,S,130*S,100*S);const tn=p.turn||0,ink2=shade(p.coat||'#4a6b3a',.3);
  c.translate(320,880);c.rotate(Math.sin(t*1.7+(p.seed||0))*.014*(p.still?0:1));c.translate(-320,-880);
  const skin=p.skin||(p.bag&&p.buff>.05?'#d79c5c':'#fff6e2'),coat=p.coat||'#4a6b3a',bob=Math.sin(t*(p.bobRate||5)+(p.seed||0))*(p.bob??4);
  const walk=p.walk||0,ph=t*10*walk+(p.seed||0);
  c.lineJoin='round';c.lineCap='round';
  if(p.box>.5){c.fillStyle='#d8a870';c.strokeStyle=INK;c.lineWidth=13;c.beginPath();c.roundRect(122,404,56,236,8);c.fill();c.stroke();c.fillStyle='#e0203a';c.save();c.translate(150,522);c.rotate(-Math.PI/2);c.font='44px Bangers';c.textAlign='center';c.textBaseline='middle';c.fillText('PIZZA',0,2);c.restore()}
  // legs
  if(p.seat>.5){for(const s of[-1,1]){stick(c,320+s*34,700+bob,320+s*62,768,.1*s,ink2,17);c.strokeStyle=INK;c.lineWidth=20;c.beginPath();c.moveTo(320+s*62,768);c.lineTo(320+s*84,762);c.stroke()}}else if(!(p.noLegs>.5))for(const s of[-1,1]){const sw=walk?Math.sin(ph+(s>0?Math.PI:0))*48:0,li=walk?Math.max(0,Math.cos(ph+(s>0?Math.PI:0)))*34:0;
    const pu=p.push||0,fx=320+s*42*(1-pu*.6)+sw+pu*150,fy=872-li;stick(c,320+s*30,690+bob,fx,fy,walk?-.16*Math.cos(ph+(s>0?Math.PI:0)):-.03*s*(1-pu),ink2,17);
    c.strokeStyle=INK;c.lineWidth=20;c.beginPath();c.moveTo(fx-3,fy);if(pu>.5)c.lineTo(fx,fy+22);else c.lineTo(fx+(walk?(p.face||1):s)*25,fy);c.stroke()}
  c.save();c.translate(320,690);c.rotate((p.lean||0)+Math.sin(ph)*.03*walk);c.translate(-320,-690+bob+(walk?Math.abs(Math.sin(ph))*-14:0));
  const sq=p.squash||0;
  c.save();c.translate(320,722);const br=Math.sin(t*3.1+(p.seed||0))*.013,bw=1+(p.belly||0)*.42+(p.buff||0)*.22;c.scale(.87*bw*(1-br)*(1+sq*.10),.95*(1+br)*(1-sq*.13));c.translate(-320,-722);
  if(p.cape){const w1=Math.sin(t*5)*18+(walk?40:0);c.fillStyle=p.cape;c.strokeStyle=INK;c.lineWidth=13;c.beginPath();c.moveTo(232,388);c.quadraticCurveTo(150+w1*.3,560,120-w1,762);c.quadraticCurveTo(220,728+w1*.5,320,770);c.quadraticCurveTo(420,728-w1*.5,520-w1,762);c.quadraticCurveTo(490,560,408,388);c.closePath();c.fill();c.stroke()}
  // body bean
  c.beginPath();c.moveTo(320,365);c.bezierCurveTo(440,365,462,520,452,620);c.bezierCurveTo(446,712,390,722,320,722);c.bezierCurveTo(250,722,194,712,188,620);c.bezierCurveTo(178,520,200,365,320,365);c.closePath();
  let g=c.createLinearGradient(190,400,460,700);g.addColorStop(0,shade(coat,1.22));g.addColorStop(.5,coat);g.addColorStop(1,shade(coat,.55));
  c.fillStyle=g;c.fill();c.save();c.clip();
  if(p.kind==='soldier'){ // belt, strap, pockets, buttons
    c.strokeStyle='#4b3018';c.lineWidth=30;c.beginPath();c.moveTo(180,640);c.lineTo(460,640);c.stroke();
    c.lineWidth=18;c.beginPath();c.moveTo(225,390);c.lineTo(440,640);c.stroke();
    c.fillStyle='#e8c04a';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.rect(298,622,44,36);c.fill();c.stroke();
    c.strokeStyle='rgba(20,10,20,.6)';c.strokeRect(345,470,62,58);c.strokeRect(228,480,62,58);
    if(p.medals)for(let i=0;i<3;i++){c.fillStyle=['#d8293a','#2b6fd0','#f0b92e'][i];c.fillRect(350+i*20,440,16,24);c.beginPath();c.arc(358+i*20,474,10,0,7);c.fillStyle='#f4cf57';c.fill();c.lineWidth=4;c.stroke()}
  }else if(p.kind==='farmer'){c.fillStyle='#3e67a8';c.fillRect(180,540,290,190);c.fillRect(240,440,160,120);c.strokeStyle='#3e67a8';c.lineWidth=26;c.beginPath();c.moveTo(255,450);c.lineTo(238,350);c.moveTo(385,450);c.lineTo(402,350);c.stroke();
    c.strokeStyle=INK;c.lineWidth=5;c.strokeRect(275,490,90,70);c.fillStyle='#f0c546';for(const x of[255,385]){c.beginPath();c.arc(x,452,11,0,7);c.fill();c.stroke()}
  }else if(p.kind==='hoodie'){c.fillStyle='rgba(0,0,0,.20)';c.beginPath();c.ellipse(320,372,96,44,0,0,7);c.fill();c.strokeStyle='#fffaf0';c.lineWidth=9;c.lineCap='round';for(const s of[-1,1]){c.beginPath();c.moveTo(320+s*30,392);c.quadraticCurveTo(320+s*36,430+Math.sin(t*3+s)*3,320+s*(28+Math.sin(t*3)*4),482);c.stroke()}c.strokeStyle=INK;c.lineWidth=8;c.fillStyle='rgba(0,0,0,.14)';c.beginPath();c.moveTo(256,560);c.lineTo(384,560);c.lineTo(410,648);c.lineTo(230,648);c.closePath();c.fill();c.stroke()
  }else if(p.kind==='tank'){c.fillStyle=skin;c.fillRect(170,350,300,70);c.fillStyle=coat;for(const x of[238,366]){c.fillRect(x,350,36,90)}c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(238,352);c.lineTo(236,420);c.moveTo(402,352);c.lineTo(404,420);c.moveTo(274,352);c.quadraticCurveTo(320,470,366,352);c.stroke();c.fillStyle=p.trunk||'#22304e';c.fillRect(170,632,300,100);c.fillRect(170,632,300,6);if((p.buff||0)>1.2){c.strokeStyle='rgba(20,8,24,.62)';c.lineWidth=8;for(const s of[-1,1]){c.beginPath();c.moveTo(320+s*6,452);c.quadraticCurveTo(320+s*58,505,320+s*112,440);c.stroke();for(const y of[584,622]){c.beginPath();c.moveTo(320+s*8,y);c.quadraticCurveTo(320+s*34,y+12,320+s*58,y-4);c.stroke()}}c.beginPath();c.moveTo(320,410);c.lineTo(320,630);c.stroke()}if(p.logo){c.fillStyle='#fff';c.font=(p.logo.length>3?'50':'64')+'px Bangers';c.textAlign='center';c.lineWidth=9;c.strokeStyle=INK;if(p.logo.length>3)c.strokeText(p.logo,320,560);c.fillText(p.logo,320,560)}
  }else if(p.kind==='pj'){c.fillStyle='rgba(255,255,255,.92)';for(let x=196;x<460;x+=44){c.fillRect(x,350,15,390)}c.fillStyle='#fff8ea';c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(248,352);c.lineTo(320,452);c.lineTo(392,352);c.lineTo(372,344);c.lineTo(320,410);c.lineTo(268,344);c.closePath();c.fill();c.stroke();c.lineWidth=6;c.beginPath();c.moveTo(320,452);c.lineTo(320,722);c.stroke();c.fillStyle='#ffd23e';for(const y of[490,550,610,668]){c.beginPath();c.arc(320,y,10,0,7);c.fill();c.stroke()}c.fillStyle=coat;c.beginPath();c.roundRect(356,500,62,58,8);c.fill();c.stroke()
  }else if(p.kind==='kid'){c.fillStyle='#fff';c.fillRect(170,486,300,26);c.fillRect(170,536,300,26);c.fillStyle=p.trunk||'#3a5ac8';c.fillRect(170,630,300,100);c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(170,630);c.lineTo(470,630);c.stroke()
  }else if(p.kind==='waitress'){c.fillStyle='#fff8ef';c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(262,420);c.lineTo(378,420);c.lineTo(410,720);c.lineTo(230,720);c.closePath();c.fill();c.stroke();c.strokeRect(272,560,96,64);c.fillStyle='#ffd23e';c.beginPath();c.roundRect(268,380,70,26,6);c.fill();c.stroke()
  }else if(p.kind==='sweater'){c.fillStyle='#fff6e2';for(let i=0;i<9;i++){const y=470+(i%3)*70,x=215+(i*67)%230;c.beginPath();c.moveTo(x,y);c.lineTo(x+20,y+20);c.lineTo(x,y+40);c.lineTo(x-20,y+20);c.fill()}c.strokeStyle='#fff6e2';c.lineWidth=9;for(const y of[440,650]){c.beginPath();for(let x=180;x<470;x+=22)c.lineTo(x,y+((x/22|0)%2?9:-9));c.stroke()}
  }else if(p.kind==='doctor'){c.fillStyle='#e9f1f7';c.fillRect(170,350,300,390);c.fillStyle='#8fc6de';c.beginPath();c.moveTo(270,350);c.lineTo(370,350);c.lineTo(320,500);c.fill();c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(262,360);c.lineTo(320,505);c.lineTo(378,360);c.moveTo(320,505);c.lineTo(320,725);c.stroke();c.strokeStyle='#3a4454';c.lineWidth=10;c.beginPath();c.moveTo(272,372);c.quadraticCurveTo(270,560,350,560);c.stroke();c.fillStyle='#c8d2dc';c.beginPath();c.arc(356,560,16,0,7);c.fill();c.lineWidth=5;c.strokeStyle=INK;c.stroke()
  }else if(p.kind==='granny'){c.fillStyle='#fff';for(let i=0;i<22;i++){c.globalAlpha=.6;c.beginPath();c.arc(200+(i*67)%250,420+(i*97)%290,9,0,7);c.fill()}c.globalAlpha=1;c.fillStyle='#fff6ea';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(250,360);c.quadraticCurveTo(320,440,390,360);c.quadraticCurveTo(320,400,250,360);c.fill();c.stroke()
  }else if(p.kind==='suit'){c.fillStyle='#fffaf0';c.beginPath();c.moveTo(268,350);c.lineTo(372,350);c.lineTo(320,560);c.fill();c.fillStyle=p.tie||'#c3202f';c.beginPath();c.moveTo(304,385);c.lineTo(336,385);c.lineTo(342,500);c.lineTo(320,530);c.lineTo(298,500);c.fill();
    c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(262,370);c.lineTo(320,565);c.lineTo(378,370);c.moveTo(320,565);c.lineTo(320,720);c.stroke();c.fillStyle='#f0c546';for(const y of[600,650]){c.beginPath();c.arc(334,y,8,0,7);c.fill()}}
  c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.ellipse(238,500,24,100,.1,0,7);c.fill();c.restore();
  c.strokeStyle=INK;c.lineWidth=W;c.stroke(new Path2D('M320 365C440 365 462 520 452 620C446 712 390 722 320 722C250 722 194 712 188 620C178 520 200 365 320 365Z'));
  c.restore();
  if(p.scarf){c.fillStyle='#e8324a';c.strokeStyle=INK;c.lineWidth=11;c.beginPath();c.roundRect(236,366+sq*22,168,46,22);c.fill();c.stroke();c.beginPath();c.roundRect(352,392+sq*22,40,120,10);c.fill();c.stroke()}
  const mk=p.bag?Math.max(0,Math.min(1,((p.buff||0)-1)/1.6)):0,mW=mk>.02?buffBody(c,p,mk,skin,p.coat):0;
  // head
  c.save();c.translate(320+tn*6,392+sq*26);c.rotate((p.tilt||0)-(p.push||0)*1.12+Math.sin(t*2.3+(p.seed||0))*.03);c.scale(1+sq*.12,1-sq*.12);c.translate(0,-125);
  const R=148;if(p.bag)bagHead(c,p,t,W);else{c.beginPath();c.arc(0,0,R,0,7);g=c.createRadialGradient(-45,-55,20,0,0,R*1.12);g.addColorStop(0,'#ffffff');g.addColorStop(.45,skin);g.addColorStop(1,shade(skin,.74));c.fillStyle=g;c.fill();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(-72,-58,15,30,.65,0,7);c.fill();
  if(p.hair){c.save();c.beginPath();c.arc(0,0,R,0,7);c.clip();c.fillStyle=p.hair;c.beginPath();c.moveTo(-150,-160);c.lineTo(150,-160);c.lineTo(155,18);c.quadraticCurveTo(116+tn*34,22,108+tn*38,-46);c.lineTo(-108+tn*38,-46);c.quadraticCurveTo(-116+tn*34,22,-155,18);c.fill();c.restore()}
  c.strokeStyle=INK;c.lineWidth=W+3;c.beginPath();c.arc(0,0,R,0,7);c.stroke();
  }if(p.pig)for(const s of[-1,1]){c.fillStyle=p.hair;c.strokeStyle=INK;c.lineWidth=W;c.beginPath();c.ellipse(s*178,-20+Math.sin(t*6+s)*5,38,66,s*-.35,0,7);c.fill();c.stroke();c.fillStyle='#ff4d8e';c.lineWidth=9;c.beginPath();c.arc(s*150,-52,17,0,7);c.fill();c.stroke()}if(p.bun){c.fillStyle=p.hair;c.strokeStyle=INK;c.lineWidth=W;c.beginPath();c.arc(0,-168,44,0,7);c.fill();c.stroke()}face(c,p,t);if(p.bag)bagTop(c,p,t);else if(p.shades>.5)bagTop(c,{shades:1,look:p.look,turn:p.turn},t);if(p.gog){const k=(p.turn||0)*24;c.strokeStyle=INK;c.lineWidth=40;c.beginPath();c.moveTo(-146,-76);c.quadraticCurveTo(0,-100,146,-76);c.stroke();c.strokeStyle='#e8324a';c.lineWidth=22;c.stroke();for(const s of[-1,1]){c.fillStyle='#bdf2ff';c.strokeStyle=INK;c.lineWidth=12;c.beginPath();c.ellipse(s*52+k,-92,44,34,0,0,7);c.fill();c.stroke();c.fillStyle='#fff';c.beginPath();c.ellipse(s*52-14+k,-104,13,8,-.5,0,7);c.fill()}}
  if(p.cap){c.fillStyle='#8fd8f2';c.strokeStyle=INK;c.lineWidth=W;c.beginPath();c.moveTo(-150,-52);c.bezierCurveTo(-176,-196,176,-196,150,-52);c.closePath();c.fill();c.stroke();c.fillStyle='#fff';for(const[x,y]of[[-80,-110],[-20,-140],[50,-118],[104,-90]]){c.beginPath();c.arc(x,y,10,0,7);c.fill()}c.lineWidth=12;c.fillStyle='#c9f0fc';c.beginPath();for(let i=0;i<8;i++){c.moveTo(-150+i*40+20,-52);c.arc(-130+i*37,-52,20,0,7)}c.fill();c.stroke()}
  if(p.mask>.5){const k=(p.turn||0)*10;c.fillStyle='#7a4bd8';c.strokeStyle=INK;c.lineWidth=11;c.beginPath();c.moveTo(-136+k,-112);c.lineTo(136+k,-112);c.lineTo(136+k,-94);c.lineTo(-136+k,-94);c.closePath();c.fill();c.stroke();c.beginPath();c.moveTo(-96+k,-136);c.quadraticCurveTo(0+k,-150,96+k,-136);c.quadraticCurveTo(112+k,-78,54+k,-74);c.quadraticCurveTo(16+k,-76,0+k,-96);c.quadraticCurveTo(-16+k,-76,-54+k,-74);c.quadraticCurveTo(-112+k,-78,-96+k,-136);c.closePath();c.fill();c.stroke();c.strokeStyle='#ffe9a0';c.lineWidth=8;for(const s of[-1,1]){c.beginPath();c.arc(s*50+k,-116,20,.35,2.8);c.stroke()}}
  if(p.soot>.5){c.fillStyle='rgba(30,18,18,.62)';for(const[x,y,r]of[[-88,-60,30],[94,-46,26],[92,64,30],[-70,92,26],[30,104,22]]){c.beginPath();c.ellipse(x,y,r,r*.6,x,0,7);c.fill()}for(const s of[-1,1]){c.strokeStyle='rgba(40,24,24,.8)';c.lineWidth=6;for(let i=0;i<4;i++){c.beginPath();c.moveTo(s*48-22+i*14,-50);c.lineTo(s*48-25+i*15,-58-(i%2)*6);c.stroke()}}}
  if(p.band>.5){const k=(p.turn||0)*10,W2=p.bag?136:142,y=p.bag?-112:-98;c.fillStyle=p.bandCol||'#e8324a';c.strokeStyle=INK;c.lineWidth=11;c.beginPath();c.moveTo(-W2+k,y);c.quadraticCurveTo(0,y-14,W2+k,y);c.lineTo(W2+k,y+44);c.quadraticCurveTo(0,y+30,-W2+k,y+44);c.closePath();c.fill();c.stroke();c.fillStyle='#fff';c.font='40px Bangers';c.textAlign='center';c.textBaseline='middle';c.fillText('BEAST',k,y+17);c.fillStyle=p.bandCol||'#e8324a';c.lineWidth=9;for(const q of[0,1]){c.beginPath();c.moveTo(W2+k-4,y+14);c.quadraticCurveTo(W2+40,y+q*26+Math.sin(t*6+q)*8,W2+66,y+30+q*30+Math.sin(t*5+q)*12);c.lineTo(W2+50,y+44+q*30);c.quadraticCurveTo(W2+30,y+30+q*20,W2+k-4,y+34);c.fill();c.stroke()}}c.save();c.translate(tn*5,-6);c.scale(1.07,1.07);hat(c,p);c.restore();c.restore();
  // arms on top
  const wob=Math.sin(t*4+(p.seed||0))*5,sw=walk?Math.sin(ph)*46:0;
  const AL=p.armL||[196+sw,650+wob],AR=p.armR||[446-sw,650-wob];
  if(p.prop&&!p.propFront)p.prop(c,t,AL,AR);
  const bf=p.buff||0,aw=bf>.05?19+33*Math.min(2.4,bf):19,ac=bf>.05?skin:ink2,bx=(p.belly||0)*30+(p.buff||0)*16;if(mk>.02)buffArms(c,mk,mW,AL,AR,skin,t);else if(bf>.05)for(const[x0,A,b]of[[226-bx,AL,p.bendL??.2],[414+bx,AR,p.bendR??-.2]]){limb(c,x0,470+sq*20,A[0],A[1],b,skin,aw-2);c.fillStyle=skin;const mx=x0*.62+A[0]*.38-(A[1]-470)*b*.42,my=470*.62+A[1]*.38+(A[0]-x0)*b*.42;c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.arc(mx,my,34*Math.max(1,bf*.72),-2.6,-.4);c.stroke()}
  else{stick(c,226-bx,468+sq*20,AL[0],AL[1],p.bendL??.2,ink2,aw);stick(c,414+bx,468+sq*20,AR[0],AR[1],p.bendR??-.2,ink2,aw)}
  if(!(mk>.02))for(const a of[AL,AR]){c.fillStyle=ac;c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.arc(a[0],a[1],bf>.05?16+14*Math.min(2.6,bf):18,0,7);c.fill();c.stroke()}
  if(p.prop&&p.propFront)p.prop(c,t,AL,AR);
  c.restore();
}
function face(c,p,t){
  const e=p.expr||'calm',lx=(p.look?.[0]||0)*22+(p.turn||0)*40,ly=(p.look?.[1]||0)*18;const bl=((t+(p.seed||0)*.7)%2.9)<.12;
  c.save();c.translate(lx,ly);c.strokeStyle=INK;c.fillStyle=INK;c.lineWidth=11;c.lineCap='round';
  const wide=e==='shock'||e==='scared';
  for(const s of[-1,1]){const x=s*48,y=-6;
    if(bl||e==='smug'||e==='bored'||e==='sleep'){c.beginPath();c.moveTo(x-24,y);c.lineTo(x+24,y);c.stroke();if(!bl&&e!=='sleep'){c.beginPath();c.arc(x+(p.look?.[0]||0)*8,y+5,13,0,Math.PI);c.fill()}}
    else if(e==='happy'){c.beginPath();c.arc(x,y+10,24,Math.PI*1.1,Math.PI*1.9);c.stroke()}
    else if(wide){c.fillStyle='#fff';c.lineWidth=8;c.beginPath();c.arc(x,y,34,0,7);c.fill();c.stroke();c.fillStyle=INK;c.beginPath();c.arc(x+(p.look?.[0]||0)*12,y+(p.look?.[1]||0)*12,10,0,7);c.fill();c.lineWidth=11}
    else{c.beginPath();c.ellipse(x,y,12,19,0,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x-4,y-7,5,0,7);c.fill();c.fillStyle=INK}
    // brows
    const bt={angry:[.42,-34],smug:[.2,-32],calm:[-.05,-44],happy:[-.2,-46],shock:[-.25,-62],scared:[-.42,-56],sad:[-.4,-40],bored:[0,-30],stern:[.24,-34]}[e]||[0,-44];
    if(!(p.noBrow>.5)){c.save();c.translate(x,y+bt[1]);c.rotate(-s*bt[0]);c.lineWidth=14;c.beginPath();c.moveTo(-27,0);c.lineTo(27,0);c.stroke();c.restore()}}
  if(e==='scared'||e==='sad'||p.blush){c.fillStyle='rgba(240,90,110,.45)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*78,34,24,14,0,0,7);c.fill()}}
  // mouth
  c.strokeStyle=INK;c.lineWidth=10;const my=p.moustache?72:54,talk=p.talk?Math.abs(Math.sin(t*17)*Math.sin(t*7.3+1)):0;
  if(talk>.08||e==='shock'||(e==='happy'&&!p.closed)){const h=e==='shock'?30:e==='happy'?Math.max(24,talk*42):talk*34,w=e==='shock'?22:e==='happy'?44:28;
    c.beginPath();if(e==='happy'){c.moveTo(-w,my-12);c.lineTo(w,my-12);c.quadraticCurveTo(w-4,my+h,0,my+h);c.quadraticCurveTo(-w+4,my+h,-w,my-12)}else c.ellipse(0,my,w,h,0,0,7);
    c.fillStyle='#6d1526';c.fill();c.save();c.clip();c.fillStyle='#e8606e';c.beginPath();c.ellipse(0,my+h*.95,w*.7,h*.5,0,0,7);c.fill();c.fillStyle='#fff';if(e!=='shock')c.fillRect(-w,my-14,2*w,12);c.restore();c.stroke()}
  else if(e==='angry'){c.fillStyle='#fff';c.beginPath();c.roundRect(-36,my-16,72,34,9);c.fill();c.stroke();c.lineWidth=5;c.beginPath();for(const x of[-18,0,18]){c.moveTo(x,my-16);c.lineTo(x,my+18)}c.moveTo(-36,my+1);c.lineTo(36,my+1);c.stroke()}
  else if(e==='scared'){c.beginPath();c.moveTo(-34,my);for(let i=1;i<7;i++)c.lineTo(-34+i*11,my+(i%2?9:-7));c.stroke()}
  else if(e==='smug'){c.beginPath();c.moveTo(-28,my);c.quadraticCurveTo(12,my+20,40,my-12);c.stroke()}
  else if(e==='sad'||e==='stern'){c.beginPath();c.arc(0,my+20,24,Math.PI*1.18,Math.PI*1.82);c.stroke()}
  else{c.beginPath();c.moveTo(-22,my);c.quadraticCurveTo(0,my+7,22,my);c.stroke()}
  if(p.moustache){c.fillStyle=p.moustache;c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(0,32);c.quadraticCurveTo(38,14,78,46+Math.sin(t*6)*3);c.quadraticCurveTo(36,62,0,48);c.quadraticCurveTo(-36,62,-78,46+Math.sin(t*6)*3);c.quadraticCurveTo(-38,14,0,32);c.fill();c.stroke()}
  if(p.glasses){c.lineWidth=7;for(const s of[-1,1]){c.beginPath();c.arc(s*48,-6,37,0,7);c.stroke()}c.beginPath();c.moveTo(-11,-6);c.lineTo(11,-6);c.stroke()}
  c.restore();
  if(p.tears){for(const s of[-1,1])for(let i=0;i<3;i++){const k=(t*1.5+i/3)%1;c.fillStyle='#69c8f5';c.strokeStyle=INK;c.lineWidth=4;c.globalAlpha=1-k;c.beginPath();c.arc(s*(58+k*52),16+k*90,12-k*4,0,7);c.fill();c.stroke()}c.globalAlpha=1}
  if(p.steam){for(const s of[-1,1])for(let i=0;i<3;i++){const k=(t*1.7+i/3)%1;c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=7;c.globalAlpha=1-k*k;c.beginPath();c.arc(s*(150+k*90),-20-k*60,16+k*20,0,7);c.fill();c.stroke()}c.globalAlpha=1}
  if(p.sweat){const k=(t*1.3)%1;c.fillStyle='#69c8f5';c.strokeStyle=INK;c.lineWidth=5;for(const[x,o]of[[108,0],[-112,.5]]){const kk=(k+o)%1,y=-50+kk*90;c.globalAlpha=1-kk*.8;c.beginPath();c.moveTo(x,y-20);c.quadraticCurveTo(x+18,y+8,x,y+13);c.quadraticCurveTo(x-18,y+8,x,y-20);c.fill();c.stroke()}c.globalAlpha=1}
}
function hat(c,p){const h=p.hat;if(!h)return;c.save();c.translate(0,-(p.hatUp||0));c.rotate(p.hatTilt??-.05);c.strokeStyle=INK;c.lineWidth=W;const col=p.hatCol||'#8a7448';const g=c.createLinearGradient(-110,0,120,0);g.addColorStop(0,shade(col,1.2));g.addColorStop(1,shade(col,.6));c.fillStyle=g;
  if(h==='slouch'){c.beginPath();c.moveTo(-96,-78);c.bezierCurveTo(-100,-190,-40,-196,0,-176);c.bezierCurveTo(40,-196,100,-190,96,-78);c.closePath();c.fill();c.stroke();c.fillStyle=shade(col,.45);c.fillRect(-94,-104,188,24);
    c.fillStyle=g;c.beginPath();c.moveTo(-186,-70);c.quadraticCurveTo(0,-104,120,-84);c.quadraticCurveTo(170,-120,166,-168);c.quadraticCurveTo(196,-110,150,-62);c.quadraticCurveTo(0,-36,-186,-70);c.closePath();c.fill();c.stroke();
    c.fillStyle='#f0c546';c.lineWidth=5;c.beginPath();c.arc(136,-108,13,0,7);c.fill();c.stroke()}
  else if(h==='officer'){c.beginPath();c.moveTo(-146,-120);c.bezierCurveTo(-120,-196,120,-196,146,-120);c.quadraticCurveTo(110,-92,100,-74);c.lineTo(-100,-74);c.quadraticCurveTo(-110,-92,-146,-120);c.fill();c.stroke();c.fillStyle='#b3202c';c.fillRect(-104,-104,208,28);c.strokeRect(-104,-104,208,28);c.fillStyle='#2a1c18';c.beginPath();c.moveTo(-110,-74);c.quadraticCurveTo(0,-104,110,-74);c.quadraticCurveTo(0,-34,-110,-74);c.fill();c.stroke();c.fillStyle='#f4cf57';c.lineWidth=6;c.beginPath();c.arc(0,-122,20,0,7);c.fill();c.stroke()}
  else if(h==='straw'){c.beginPath();c.moveTo(-88,-80);c.bezierCurveTo(-84,-186,84,-186,88,-80);c.fill();c.stroke();c.fillStyle='#b3202c';c.fillRect(-88,-108,176,24);c.fillStyle=g;c.beginPath();c.ellipse(0,-76,186,30,0,0,7);c.fill();c.stroke();c.strokeStyle='rgba(90,50,10,.5)';c.lineWidth=4;for(let i=-3;i<4;i++){c.beginPath();c.moveTo(i*24,-170+Math.abs(i)*9);c.lineTo(i*27,-112);c.stroke()}}
  else if(h==='party'){c.fillStyle=col;c.beginPath();c.moveTo(-70,-108);c.lineTo(0,-290);c.lineTo(70,-108);c.quadraticCurveTo(0,-90,-70,-108);c.closePath();c.fill();c.save();c.clip();c.strokeStyle='#ffe04a';c.lineWidth=16;for(let i=0;i<5;i++){c.beginPath();c.moveTo(-90,-120-i*42);c.lineTo(90,-170-i*42);c.stroke()}c.restore();c.strokeStyle=INK;c.lineWidth=13;c.stroke();c.fillStyle='#fff';c.lineWidth=9;c.beginPath();c.arc(0,-292,24,0,7);c.fill();c.stroke()}
  else if(h==='bowler'){c.beginPath();c.moveTo(-108,-70);c.bezierCurveTo(-112,-216,112,-216,108,-70);c.fill();c.stroke();c.beginPath();c.ellipse(0,-72,152,24,0,0,7);c.fill();c.stroke()}
  c.restore()}
// ---- emu, canvas 900x1000, feet at 980, faces right
export function emu(c,p,t){
  const S=c.canvas.height/1000;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,c.canvas.width,c.canvas.height);c.setTransform(S,0,0,S,(c.canvas.width-900*S)/2,0);
  const ph=p.phase??t*13,run=p.run||0,eat=p.eat||0,r=rnd(p.seed||3);
  const bob=run?Math.abs(Math.sin(ph))*-34:Math.sin(t*3+(p.seed||0))*5;
  c.lineJoin='round';c.lineCap='round';
  // two bird legs with backward knees
  const leg=(o,back)=>{const a=ph+o,sx=run?Math.sin(a)*190*run:back?-26:44,li=run?Math.max(0,Math.cos(a))*150*run:0;const hx=410+(back?-22:22),hy=600+bob,fx=430+sx,fy=966-li;const kx=(hx+fx)/2-70-li*.25,ky=(hy+fy)/2+18;
    for(const[s,w]of[[INK,38],[back?'#6f6054':'#8f7d6b',19]]){c.strokeStyle=s;c.lineWidth=w;c.beginPath();c.moveTo(hx,hy);c.lineTo(kx,ky);c.lineTo(fx,fy);c.stroke();for(const q of[-.1,.25,.55]){c.beginPath();c.moveTo(fx,fy);c.lineTo(fx+Math.cos(q)*62,fy+Math.sin(q)*20);c.stroke()}}};
  leg(Math.PI,true);
  leg(0,false);c.save();c.translate(410,600);c.rotate((p.lean||0)+(run?Math.sin(ph*2)*.03:Math.sin(t*1.9+(p.seed||0))*.012));c.translate(-410,-600);
  // neck path
  const pk=eat?Math.max(0,Math.sin(t*9+(p.seed||0)))*26:0,sway=Math.sin(run?ph*2:t*2.2)*12;
  const hx=lerp(706,790,eat)+sway*(1-eat)+(p.neck||0),hy=lerp(190,850,eat)+bob*.5+pk;const nx=600,ny=470+bob;
  const cp=[lerp(700,820,eat),lerp(430,500,eat)+bob];
  for(const[s,w]of[[INK,94],['#5b4637',70]]){c.strokeStyle=s;c.lineWidth=w;c.beginPath();c.moveTo(nx-30,ny+20);c.quadraticCurveTo(cp[0],cp[1],hx,hy);c.stroke()}
  c.strokeStyle='#7fa3bf';c.lineWidth=34;c.beginPath();const b=(k)=>[(1-k)**2*(nx-30)+2*k*(1-k)*cp[0]+k*k*hx,(1-k)**2*(ny+20)+2*k*(1-k)*cp[1]+k*k*hy];c.moveTo(...b(.62));c.lineTo(...b(.76));c.lineTo(...b(.92));c.stroke();
  // shaggy body
  const pts=[];const n=46;for(let i=0;i<n;i++){const a=i/n*Math.PI*2,sp=(i%2?1.0:1.12+r()*.07+Math.sin(t*(run?16:4)+i*1.3)*(run?.035:.014)),down=Math.sin(a)>0?1.08:1;pts.push([400+Math.cos(a)*248*sp-(Math.cos(a)<-.5?26:0),490+bob+Math.sin(a)*158*sp*down])}
  c.beginPath();pts.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();const g=c.createLinearGradient(300,330,460,680);g.addColorStop(0,'#a98360');g.addColorStop(.5,'#775843');g.addColorStop(1,'#432e2b');c.fillStyle=g;c.fill();c.strokeStyle=INK;c.lineWidth=21;c.stroke();
  c.lineWidth=8;for(let i=0;i<30;i++){const a=r()*6.28,q=Math.sqrt(r())*.82,x=400+Math.cos(a)*225*q,y=480+bob+Math.sin(a)*130*q;c.strokeStyle=i%3?'rgba(35,20,25,.55)':'rgba(225,185,140,.55)';c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x-24,y+14,x-46,y+34);c.stroke()}
  // head
  c.save();c.translate(hx,hy);c.rotate(eat?1.1:(p.headRot||0)+Math.sin(t*1.7)*.05);c.strokeStyle=INK;
  // beak
  const op=p.talk?Math.abs(Math.sin(t*14))*16:eat?Math.abs(Math.sin(t*12))*12:0;
  c.lineWidth=11;c.fillStyle='#4d4650';c.beginPath();c.moveTo(48,10);c.lineTo(150,26+op);c.lineTo(40,48);c.closePath();c.fill();c.stroke();c.fillStyle='#6b626c';c.beginPath();c.moveTo(40,-26);c.quadraticCurveTo(120,-22,164,18);c.lineTo(46,22);c.closePath();c.fill();c.stroke();
  c.lineWidth=14;c.fillStyle='#6d5443';c.beginPath();c.ellipse(0,0,76,68,0,0,7);c.fill();c.stroke();
  c.lineWidth=9;for(let i=0;i<7;i++){c.beginPath();c.moveTo(-40+i*11,-58);c.lineTo(-62+i*14-10,-96-(i%2)*20+Math.sin(t*8+i)*5);c.stroke()}
  // eyes
  const e=p.expr||'stare',bl=((t+(p.seed||0)*.37)%3.1)<.11;if(!p.glasses)for(const[x,rr]of[[44,25],[2,33]]){c.fillStyle='#ffb02e';c.lineWidth=9;c.beginPath();c.arc(x,-14,rr,0,7);c.fill();c.stroke();if(bl){c.fillStyle='#6d5443';c.fill();c.beginPath();c.moveTo(x-rr,-14);c.lineTo(x+rr,-14);c.stroke();continue}
    c.fillStyle=INK;c.beginPath();c.arc(x+(p.look??8),-13,e==='shock'?8:14,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x+(p.look??8)-5,-19,5,0,7);c.fill();
    if(e==='angry'||e==='smug'){c.save();c.beginPath();c.arc(x,-14,rr+4,0,7);c.clip();c.fillStyle='#6d5443';c.beginPath();c.moveTo(x-rr-7,-14-rr-7);c.lineTo(x+rr+7,-14-rr-7);c.lineTo(x+rr+5,-16+(e==='angry'?4:-3));c.lineTo(x-rr-5,-(e==='angry'?32:17));c.closePath();c.fill();c.restore();c.lineWidth=11;c.beginPath();c.moveTo(x-rr-5,-(e==='angry'?32:17));c.lineTo(x+rr+5,-16+(e==='angry'?4:-3));c.stroke()}}
  if(p.hat){c.scale(.62,.62);c.translate(-4,-10);hat(c,{hat:p.hat,hatCol:p.hatCol,hatTilt:p.hatTilt??-.12})}
  if(p.glasses){c.fillStyle='#17131c';c.lineWidth=9;for(const x of[52,-4]){c.beginPath();c.roundRect(x-32,-36,58,46,12);c.fill();c.stroke()}c.fillStyle='rgba(255,255,255,.5)';c.fillRect(-24,-28,10,22);c.fillRect(32,-28,10,22);c.beginPath();c.moveTo(-34,-22);c.lineTo(-72,-28);c.stroke()}
  c.restore();
  if(p.bib){c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=13;c.beginPath();c.moveTo(566,392+bob);c.lineTo(712,372+bob);c.quadraticCurveTo(724,520+bob,650,560+bob);c.quadraticCurveTo(570,520+bob,566,392+bob);c.fill();c.save();c.clip();c.fillStyle='#e0313d';for(let i=0;i<6;i++)for(let j=0;j<8;j++)if((i+j)%2)c.fillRect(560+i*29,366+j*27+bob,29,27);c.restore();c.stroke()}
  if(p.medal){c.strokeStyle='#c3202f';c.lineWidth=20;c.beginPath();c.moveTo(560,430+bob);c.lineTo(612,560+bob);c.lineTo(668,420+bob);c.stroke();c.fillStyle='#f7cc45';c.strokeStyle=INK;c.lineWidth=11;c.beginPath();c.arc(612,590+bob,44,0,7);c.fill();c.stroke();c.fillStyle=INK;c.font='900 52px "Arial Black",Arial';c.textAlign='center';c.fillText('1',612,609+bob)}c.restore();
}
export function rabbit(c,t){const S=c.canvas.width/400;c.setTransform(S,0,0,S,0,0);c.clearRect(0,0,400,400);const h=Math.abs(Math.sin(t*9))*70;c.translate(0,-h);c.strokeStyle=INK;c.lineWidth=11;c.lineJoin='round';c.fillStyle='#b99a7c';
  for(const x of[258,288]){c.save();c.translate(x,150);c.rotate(-.35+Math.sin(t*18)*.1);c.beginPath();c.ellipse(0,-52,15,56,0,0,7);c.fill();c.stroke();c.restore()}
  c.beginPath();c.ellipse(170,280,104,74,-.12,0,7);c.fill();c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(66,262,26,0,7);c.fill();c.stroke();c.fillStyle='#b99a7c';c.beginPath();c.arc(274,200,58,0,7);c.fill();c.stroke();c.fillStyle=INK;c.beginPath();c.arc(290,190,9,0,7);c.fill();c.fillStyle='#e8808c';c.beginPath();c.arc(328,204,8,0,7);c.fill();
  c.lineWidth=20;c.beginPath();c.moveTo(110,345);c.lineTo(156,350+Math.sin(t*9)*10);c.moveTo(226,342);c.lineTo(258,352);c.stroke()}

const ink=(c,w=11)=>{c.strokeStyle=INK;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.fill();c.stroke()};
export function drawSheep(c,i){const y=i?0:46;c.fillStyle='#4a3a3c';for(const x of[96,130,206,238]){c.beginPath();c.roundRect(x,178,17,82,6);ink(c,8)}c.fillStyle='#f4ead6';c.beginPath();for(let k=0;k<=22;k++){const a=k/22*6.283,q=k%2?1:1.1;c.lineTo(165+Math.cos(a)*100*q,135+Math.sin(a)*62*q)}c.closePath();ink(c,12);c.fillStyle='#4a3a3c';c.beginPath();c.ellipse(280,110+y*1.6,30,40,.35,0,7);ink(c);c.fillStyle='#fff';c.beginPath();c.arc(290,100+y*1.6,7,0,7);c.fill()}
export function drawRoo(c,i){c.save();c.translate(200,230);c.rotate([.18,-.12,.05][i]);c.translate(-200,-230);c.fillStyle='#b8683a';c.beginPath();c.moveTo(150,285);c.quadraticCurveTo(60,[330,250,290][i],16,[385,215,320][i]);c.quadraticCurveTo(70,[300,215,260][i],140,240);ink(c,12);c.beginPath();c.ellipse(190,240,64,82,-.45,0,7);ink(c,13);c.beginPath();const f=[[205,300,250,385],[170,300,92,352],[205,300,262,360]][i];c.moveTo(168,280);c.quadraticCurveTo(f[0]+50,f[1]-20,f[0],f[1]+20);c.lineTo(f[2],f[3]);c.lineTo(f[2]+46,f[3]+4);c.lineTo(f[2]+36,f[3]+20);c.lineTo(f[2]-26,f[3]+16);c.closePath();ink(c,11);c.beginPath();c.ellipse(238,150,36,54,.42,0,7);ink(c,12);for(const x of[262,288]){c.beginPath();c.ellipse(x,46,12,32,.12,0,7);ink(c,9)}c.beginPath();c.ellipse(284,96,42,28,.16,0,7);ink(c,12);c.fillStyle=INK;c.beginPath();c.arc(292,88,6,0,7);c.arc(324,102,7,0,7);c.fill();c.strokeStyle=INK;c.lineWidth=12;c.beginPath();c.moveTo(258,170);c.quadraticCurveTo(296,178,300,204);c.stroke();c.restore()}

// the faceless creator: a paper bag with a face drawn on it
function bagHead(c,p,t,W){const k=(p.turn||0)*10,w=132,y0=-168,y1=132;const P=()=>{c.beginPath();c.moveTo(-w+k,y0+12);for(let i=0;i<=8;i++)c.lineTo(-w+k+i*(2*w/8),y0+(i%2?-14:10));c.bezierCurveTo(w+14,-60,w-4,40,w+14,y1);c.quadraticCurveTo(0,y1+22,-w-14,y1);c.bezierCurveTo(-w+4,40,-w-14,-60,-w+k,y0+12);c.closePath()};
 P();const g=c.createLinearGradient(-w,-100,w,120);g.addColorStop(0,'#f0cf9a');g.addColorStop(.45,'#dcb074');g.addColorStop(1,'#a87843');c.fillStyle=g;c.fill();c.save();P();c.clip();c.strokeStyle='rgba(110,66,28,.42)';c.lineWidth=5;for(const[a,b,d,e]of[[-120,-120,-60,-90],[60,-130,118,-80],[-126,70,-70,96],[70,84,124,60],[-20,-140,10,-112],[96,-20,128,6],[-128,-10,-98,14]]){c.beginPath();c.moveTo(a,b);c.lineTo((a+d)/2+8,(b+e)/2-6);c.lineTo(d,e);c.stroke()}c.fillStyle='rgba(255,244,214,.28)';c.beginPath();c.moveTo(-w-10,-170);c.lineTo(-w+34,-170);c.lineTo(-w+26,150);c.lineTo(-w-20,150);c.fill();c.fillStyle='rgba(90,50,20,.22)';c.fillRect(w-26,-180,60,340);c.fillStyle='rgba(255,250,235,.55)';for(const s of[-1,1]){c.beginPath();c.ellipse(s*48+(p.look?.[0]||0)*22+(p.turn||0)*40,-6,46,42,0,0,7);c.fill()}c.restore();c.strokeStyle=INK;c.lineWidth=W+3;c.lineJoin='round';P();c.stroke()}
function bagTop(c,p,t){c.strokeStyle=INK;c.lineJoin='round';
 if(p.shades>.5){const x=(p.look?.[0]||0)*22+(p.turn||0)*40;c.fillStyle='#14101c';c.lineWidth=8;for(const s of[-1,1]){c.beginPath();c.roundRect(x+s*48-42,-38,84,58,16);c.fill();c.stroke();c.save();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.moveTo(x+s*48-24,-30);c.lineTo(x+s*48-6,-30);c.lineTo(x+s*48-26,8);c.lineTo(x+s*48-36,8);c.fill();c.restore()}c.lineWidth=12;c.beginPath();c.moveTo(x-10,-22);c.lineTo(x+10,-22);c.stroke()}
 if(p.snow>.06){const h=p.snow;c.fillStyle='#f6faff';c.lineWidth=12;c.beginPath();c.moveTo(-150,-140);c.bezierCurveTo(-140,-170-90*h,-50,-190-120*h,0,-186-110*h);c.bezierCurveTo(60,-190-120*h,140,-170-80*h,150,-140);c.bezierCurveTo(120,-118,104,-150,80,-128);c.bezierCurveTo(50,-106,30,-150,0,-130);c.bezierCurveTo(-40,-108,-60,-150,-90,-126);c.bezierCurveTo(-120,-110,-130,-140,-150,-140);c.fill();c.stroke()}
 if(p.crown>.5){c.save();c.translate((p.turn||0)*10,-150-(p.hatUp||0));c.rotate(p.hatTilt??-.05);const g=c.createLinearGradient(-90,0,90,0);g.addColorStop(0,'#ffe58a');g.addColorStop(.5,'#f5b92e');g.addColorStop(1,'#b87412');c.fillStyle=g;c.lineWidth=14;c.beginPath();c.moveTo(-100,20);c.lineTo(-116,-86);c.lineTo(-56,-36);c.lineTo(0,-112);c.lineTo(56,-36);c.lineTo(116,-86);c.lineTo(100,20);c.quadraticCurveTo(0,40,-100,20);c.closePath();c.fill();c.stroke();c.lineWidth=5;for(const[x,y,q]of[[-52,2,'#e0344a'],[0,6,'#2f8fe0'],[52,2,'#e0344a']]){c.fillStyle=q;c.beginPath();c.arc(x,y,12,0,7);c.fill();c.stroke()}c.restore()}}

// Gary. canvas 900x1000 like people, feet at y 980 (world height 2.2)
export function goose(c,p,t){const S=c.canvas.width/900;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,c.canvas.width,c.canvas.height);c.setTransform(S,0,0,S,130*S,100*S);const run=p.walk||0,ph=t*13*run+(p.seed||0),bob=run?Math.abs(Math.sin(ph))*-26:Math.sin(t*2.6)*4,hk=p.honk||0,fl=p.flap||0;
 c.lineJoin=c.lineCap='round';const sq=p.squash||0;c.translate(320,880);c.scale(1+sq*.08,1-sq*.1);c.translate(-320,-880);
 for(const s of[-1,1]){const a=ph+(s>0?Math.PI:0),x=300+s*34+(run?Math.sin(a)*64:0),y=866-(run?Math.max(0,Math.cos(a))*44:0);stick(c,300+s*30,720+bob,x,y,.04*s,'#ff9a2e',26);c.fillStyle='#ff9a2e';c.strokeStyle=INK;c.lineWidth=11;c.beginPath();c.moveTo(x-16,y-8);c.lineTo(x+64,y+4);c.lineTo(x+46,y+18);c.lineTo(x-20,y+16);c.closePath();c.fill();c.stroke()}
 c.save();c.translate(300,650+bob);c.rotate((p.lean||0)+(run?Math.sin(ph*2)*.05:0));c.translate(-300,-650);
 // tail and body
 let g=c.createLinearGradient(120,520,420,780);g.addColorStop(0,'#ffffff');g.addColorStop(.6,'#eef0f6');g.addColorStop(1,'#b4bccd');c.fillStyle=g;c.strokeStyle=INK;c.lineWidth=19;
 const N=[lerp(430,520,hk)+(p.neck||0),lerp(395,452,hk)+Math.sin(t*2)*5+(p.comb?130:0)];
 const neck=(w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(400,600);c.bezierCurveTo(500,560,lerp(372,430,hk),470,N[0],N[1]);c.stroke()};neck(88,INK);
 c.lineWidth=19;c.strokeStyle=INK;c.beginPath();c.moveTo(60,540);c.quadraticCurveTo(150,560,210,540);c.bezierCurveTo(330,500,470,540,470,640);c.bezierCurveTo(470,750,360,778,280,774);c.bezierCurveTo(170,770,110,690,60,540);c.closePath();c.fill();c.stroke();neck(54,'#f6f8fc');
 // wings
 const wf=fl?Math.sin(t*26)*fl:0;c.save();c.translate(330,600);c.rotate(-.12-wf*1.1-fl*.5);c.fillStyle='#dfe5f0';c.lineWidth=14;c.strokeStyle=INK;c.beginPath();c.moveTo(20,0);c.bezierCurveTo(-40,-70,-160,-50,-200,20-fl*40);c.lineTo(-150,34);c.lineTo(-170,66);c.lineTo(-112,64);c.lineTo(-122,94);c.bezierCurveTo(-40,104,30,70,20,0);c.closePath();c.fill();c.stroke();c.restore();
 // head
 c.save();c.translate(N[0],N[1]);c.rotate((p.tilt||0)-hk*.12);c.strokeStyle=INK;c.lineWidth=15;const op=Math.max(hk*46,p.talk?Math.abs(Math.sin(t*15))*20:0);
 c.fillStyle='#d9641a';c.beginPath();c.moveTo(40,18);c.quadraticCurveTo(90,28+op*.8,122,24+op);c.quadraticCurveTo(80,54+op*.7,30,40);c.closePath();c.fill();c.stroke();if(op>8){c.fillStyle='#8a1a2c';c.beginPath();c.moveTo(48,16);c.lineTo(112,12);c.lineTo(108,22+op*.8);c.lineTo(44,34);c.closePath();c.fill()}
 c.fillStyle='#ff9a2e';c.beginPath();c.moveTo(36,-20);c.quadraticCurveTo(104,-22-op*.25,142,14-op*.2);c.quadraticCurveTo(90,26,38,22);c.closePath();c.fill();c.stroke();
 c.fillStyle='#fbfcff';c.beginPath();c.ellipse(0,-6,62,56,0,0,7);c.fill();c.stroke();const bl=(t%3.3)<.1;c.fillStyle=INK;if(bl){c.lineWidth=9;c.beginPath();c.moveTo(4,-14);c.lineTo(32,-14);c.stroke()}else{c.beginPath();c.arc(18+(p.look?.[0]||0)*6,-14,12,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(14+(p.look?.[0]||0)*6,-19,4.5,0,7);c.fill()}
 c.lineWidth=12;c.beginPath();c.moveTo(-8,-44);c.lineTo(38,-30);c.stroke();if(p.comb){c.fillStyle='#e8324a';c.lineWidth=10;c.beginPath();c.moveTo(-34,-52);for(const x of[-22,0,22]){c.arc(x,-64,16,3.14,0)}c.lineTo(34,-48);c.closePath();c.fill();c.stroke()}
 if(p.hat==='party'){c.translate(-6,56);c.scale(.52,.52);hat(c,{hat:'party',hatCol:'#3fb6ff',hatTilt:-.12})}if(p.shades){c.fillStyle='#14101c';c.lineWidth=8;c.beginPath();c.roundRect(-8,-34,56,38,12);c.fill();c.stroke()}
 c.restore();
 if(p.sheet>.5){const wv=i=>Math.sin(t*3+i*1.7)*7;c.fillStyle='rgba(240,244,255,.97)';c.strokeStyle=INK;c.lineWidth=17;c.beginPath();c.moveTo(N[0]-78,N[1]+10);c.bezierCurveTo(N[0]-84,N[1]-96,N[0]+84,N[1]-96,N[0]+66,N[1]-4);c.bezierCurveTo(N[0]+58,560,520,640,520,800);for(let i=0;i<8;i++){const x=520-i*58;c.quadraticCurveTo(x-14,836+wv(i),x-29,800);c.quadraticCurveTo(x-44,770+wv(i),x-58,802)}c.bezierCurveTo(60,600,300,620,N[0]-78,N[1]+10);c.closePath();c.fill();c.stroke();c.fillStyle=INK;for(const x of[-14,34]){c.beginPath();c.ellipse(N[0]+x,N[1]-14,13,19,0,0,7);c.fill()}c.fillStyle='#ff9a2e';c.lineWidth=12;c.beginPath();c.moveTo(N[0]+58,N[1]+2-op*.3);c.lineTo(N[0]+146,N[1]+18-op*.3);c.lineTo(N[0]+56,N[1]+34);c.closePath();c.fill();c.stroke();if(op>8){c.fillStyle='#d9641a';c.beginPath();c.moveTo(N[0]+54,N[1]+36);c.lineTo(N[0]+128,N[1]+32+op);c.lineTo(N[0]+50,N[1]+58);c.closePath();c.fill();c.stroke()}}
 c.restore()}
