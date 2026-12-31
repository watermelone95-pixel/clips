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
export function person(c,p,t){
  const S=c.canvas.width/900;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,c.canvas.width,c.canvas.height);c.setTransform(S,0,0,S,130*S,100*S);const tn=p.turn||0,ink2=shade(p.coat||'#4a6b3a',.3);
  c.translate(320,880);c.rotate(Math.sin(t*1.7+(p.seed||0))*.014*(p.still?0:1));c.translate(-320,-880);
  const skin=p.skin||'#fff6e2',coat=p.coat||'#4a6b3a',bob=Math.sin(t*(p.bobRate||5)+(p.seed||0))*(p.bob??4);
  const wd=p.wide||1,arm=p.armCol||ink2,th=p.thick||1;const walk=p.walk||0,ph=t*10*walk+(p.seed||0);
  c.lineJoin='round';c.lineCap='round';
  // legs
  if(!p.noLegs)for(const s of[-1,1]){const sw=walk?Math.sin(ph+(s>0?Math.PI:0))*48:0,li=walk?Math.max(0,Math.cos(ph+(s>0?Math.PI:0)))*34:0;
    const fx=320+s*42*wd+sw,fy=872-li;stick(c,320+s*30*wd,(p.buff?760:690)+bob,fx,fy,walk?-.16*Math.cos(ph+(s>0?Math.PI:0)):-.03*s,p.legCol||ink2,17*th);
    c.strokeStyle=INK;c.lineWidth=20;c.beginPath();c.moveTo(fx-3,fy);c.lineTo(fx+(walk?(p.face||1):s)*25,fy);c.stroke()}
  c.save();if(p.buff)c.translate(0,84);c.translate(320,690);c.rotate((p.lean||0)+Math.sin(ph)*.03*walk);c.translate(-320,-690+bob+(walk?Math.abs(Math.sin(ph))*-14:0));
  const sq=p.squash||0;
  c.save();c.translate(320,722);const br=Math.sin(t*3.1+(p.seed||0))*.013;c.scale(.87*wd*(1-br)*(1+sq*.10),.95*(1+br)*(1-sq*.13));c.translate(-320,-722);
  let g;if(p.buff)buffBody(c,p,t);else{
  // body bean
  c.beginPath();c.moveTo(320,365);c.bezierCurveTo(440,365,462,520,452,620);c.bezierCurveTo(446,712,390,722,320,722);c.bezierCurveTo(250,722,194,712,188,620);c.bezierCurveTo(178,520,200,365,320,365);c.closePath();
  g=c.createLinearGradient(190,400,460,700);g.addColorStop(0,shade(coat,1.22));g.addColorStop(.5,coat);g.addColorStop(1,shade(coat,.55));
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
  }else if(p.kind==='gym'){c.fillStyle='#fffaf0';c.fillRect(170,596,300,26);c.fillStyle=p.shorts||'#2b3f8c';c.fillRect(170,618,300,120);c.fillStyle='#fff6e2';c.beginPath();c.ellipse(320,362,62,56,0,0,7);c.fill();c.strokeStyle=INK;c.lineWidth=7;c.stroke();c.fillStyle='#fffaf0';c.strokeStyle=INK;c.lineWidth=7;c.font='900 92px "Arial Black",Arial';c.textAlign='center';c.textBaseline='middle';c.strokeText(p.num||'0',320,515);c.fillText(p.num||'0',320,515)
  }else if(p.kind==='apron'){c.fillStyle='#fff';c.fillRect(170,340,300,400);c.fillStyle='#ff6f9c';for(let i=0;i<6;i++)c.fillRect(196+i*46,430,23,320);c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(180,430);c.lineTo(460,430);c.stroke();c.fillStyle=coat;c.fillRect(170,340,300,88);c.strokeStyle='#ff6f9c';c.lineWidth=20;c.beginPath();c.moveTo(262,432);c.lineTo(278,350);c.moveTo(378,432);c.lineTo(362,350);c.stroke();c.fillStyle='#ffd23e';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(290,560);c.lineTo(350,560);c.lineTo(320,640);c.closePath();c.fill();c.stroke();c.fillStyle='#fff3f6';c.beginPath();c.arc(320,545,34,0,7);c.fill();c.stroke()
  }else if(p.kind==='granny'){c.fillStyle='#fff';for(let i=0;i<22;i++){c.globalAlpha=.6;c.beginPath();c.arc(200+(i*67)%250,420+(i*97)%290,9,0,7);c.fill()}c.globalAlpha=1;c.fillStyle='#fff6ea';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(250,360);c.quadraticCurveTo(320,440,390,360);c.quadraticCurveTo(320,400,250,360);c.fill();c.stroke()
  }else if(p.kind==='suit'){c.fillStyle='#fffaf0';c.beginPath();c.moveTo(268,350);c.lineTo(372,350);c.lineTo(320,560);c.fill();c.fillStyle=p.tie||'#c3202f';c.beginPath();c.moveTo(304,385);c.lineTo(336,385);c.lineTo(342,500);c.lineTo(320,530);c.lineTo(298,500);c.fill();
    c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(262,370);c.lineTo(320,565);c.lineTo(378,370);c.moveTo(320,565);c.lineTo(320,720);c.stroke();c.fillStyle='#f0c546';for(const y of[600,650]){c.beginPath();c.arc(334,y,8,0,7);c.fill()}}
  c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.ellipse(238,500,24,100,.1,0,7);c.fill();c.restore();
  c.strokeStyle=INK;c.lineWidth=W;c.stroke(new Path2D('M320 365C440 365 462 520 452 620C446 712 390 722 320 722C250 722 194 712 188 620C178 520 200 365 320 365Z'));
  }c.restore();
  // head
  c.save();c.translate(320+tn*6,392+sq*26);c.rotate((p.tilt||0)+Math.sin(t*2.3+(p.seed||0))*.03);c.scale(1+sq*.12,1-sq*.12);c.translate(0,-125);if(p.buff){c.translate(0,52);c.scale(.80,.80)}
  const R=148;if(p.bag)bagHead(c,p,t,W);else{c.beginPath();c.arc(0,0,R,0,7);g=c.createRadialGradient(-45,-55,20,0,0,R*1.12);g.addColorStop(0,'#ffffff');g.addColorStop(.45,skin);g.addColorStop(1,shade(skin,.74));c.fillStyle=g;c.fill();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.ellipse(-72,-58,15,30,.65,0,7);c.fill();
  if(p.hair){c.save();c.beginPath();c.arc(0,0,R,0,7);c.clip();c.fillStyle=p.hair;c.beginPath();c.moveTo(-150,-160);c.lineTo(150,-160);c.lineTo(155,18);c.quadraticCurveTo(116+tn*34,22,108+tn*38,-46);c.lineTo(-108+tn*38,-46);c.quadraticCurveTo(-116+tn*34,22,-155,18);c.fill();c.restore()}
  c.strokeStyle=INK;c.lineWidth=W+3;c.beginPath();c.arc(0,0,R,0,7);c.stroke();
  }if(p.bun){c.fillStyle=p.hair;c.strokeStyle=INK;c.lineWidth=W;c.beginPath();c.arc(0,-168,44,0,7);c.fill();c.stroke()}face(c,p,t);if(p.bag)bagTop(c,p,t);if(p.paperHat){c.save();c.translate(0,-(p.hatUp||0));c.rotate(p.hatTilt??-.05);c.fillStyle='#fffaf0';c.strokeStyle=INK;c.lineWidth=15;c.lineJoin='round';c.beginPath();c.moveTo(-104,-100);c.lineTo(-84,-196);c.quadraticCurveTo(0,-168,84,-196);c.lineTo(104,-100);c.quadraticCurveTo(0,-136,-104,-100);c.fill();c.save();c.clip();c.fillStyle='#ff6f9c';for(const x of[-80,-30,20,70])c.fillRect(x,-210,22,120);c.restore();c.stroke();c.restore()}if(p.plaster>.5){c.save();c.translate(-86,-66);c.rotate(-.6);for(const a of[0,1.57]){c.rotate(a);c.fillStyle='#ffd9a8';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.roundRect(-42,-13,84,26,11);c.fill();c.stroke()}c.restore()}c.save();c.translate(tn*5,-6);c.scale(1.07,1.07);hat(c,p);c.restore();c.restore();
  // arms on top
  const wob=Math.sin(t*4+(p.seed||0))*5,sw=walk?Math.sin(ph)*46:0;
  const AL=p.armL||[196+sw,650+wob],AR=p.armR||[446-sw,650-wob];
  if(p.prop&&!p.propFront)p.prop(c,t,AL,AR);
  if(p.buff){const f=a=>[320+Math.max(-400,Math.min(400,(a[0]-320)*1.55)),a[1]];const a1=f(AL),a2=f(AR);buffArm(c,130,452+sq*20,a1[0],a1[1],p.bendL??.2,arm,-1);buffArm(c,510,452+sq*20,a2[0],a2[1],p.bendR??-.2,arm,1);if(p.prop&&p.propFront)p.prop(c,t,a1,a2);c.restore();if(p.ice>.02)iceBlock(c,p.ice);return}
  stick(c,320-94*wd,468+sq*20,AL[0],AL[1],p.bendL??.2,arm,19*th);stick(c,320+94*wd,468+sq*20,AR[0],AR[1],p.bendR??-.2,arm,19*th);
  for(const a of[AL,AR]){c.fillStyle=arm;c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.arc(a[0],a[1],18*(th>1?1.5:1),0,7);c.fill();c.stroke()}
  if(p.prop&&p.propFront)p.prop(c,t,AL,AR);
  c.restore();if(p.ice>.02)iceBlock(c,p.ice);
}
function face(c,p,t){
  const e=p.expr||'calm',lx=(p.look?.[0]||0)*22+(p.turn||0)*40,ly=(p.look?.[1]||0)*18;const bl=((t+(p.seed||0)*.7)%2.9)<.12;
  c.save();c.translate(lx,ly);c.strokeStyle=INK;c.fillStyle=INK;c.lineWidth=11;c.lineCap='round';
  const wide=e==='shock'||e==='scared';
  for(const s of[-1,1]){const x=s*48,y=-6;
    if(bl||e==='smug'||e==='bored'){c.beginPath();c.moveTo(x-24,y);c.lineTo(x+24,y);c.stroke();if(!bl){c.beginPath();c.arc(x+(p.look?.[0]||0)*8,y+5,13,0,Math.PI);c.fill()}}
    else if(e==='happy'){c.beginPath();c.arc(x,y+10,24,Math.PI*1.1,Math.PI*1.9);c.stroke()}
    else if(wide){c.fillStyle='#fff';c.lineWidth=8;c.beginPath();c.arc(x,y,34,0,7);c.fill();c.stroke();c.fillStyle=INK;c.beginPath();c.arc(x+(p.look?.[0]||0)*12,y+(p.look?.[1]||0)*12,10,0,7);c.fill();c.lineWidth=11}
    else{c.beginPath();c.ellipse(x,y,12,19,0,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x-4,y-7,5,0,7);c.fill();c.fillStyle=INK}
    // brows
    const bt={angry:[.42,-34],smug:[.2,-32],calm:[-.05,-44],happy:[-.2,-46],shock:[-.25,-62],scared:[-.42,-56],sad:[-.4,-40],bored:[0,-30],stern:[.24,-34]}[e]||[0,-44];
    c.save();c.translate(x,y+bt[1]);c.rotate(-s*bt[0]);c.lineWidth=14;c.beginPath();c.moveTo(-27,0);c.lineTo(27,0);c.stroke();c.restore()}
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
  if(p.curl){c.fillStyle=p.moustache;c.strokeStyle=INK;c.lineWidth=7;const m=Math.sin(t*6)*4;c.beginPath();c.moveTo(0,20);c.bezierCurveTo(46,2,86,40,112,18);c.bezierCurveTo(140,-8,112,-34,98,-14);c.bezierCurveTo(152,-46+m,166,40+m,104,54);c.bezierCurveTo(60,64,24,54,0,42);c.bezierCurveTo(-24,54,-60,64,-104,54);c.bezierCurveTo(-166,40+m,-152,-46+m,-98,-14);c.bezierCurveTo(-112,-34,-140,-8,-112,18);c.bezierCurveTo(-86,40,-46,2,0,20);c.closePath();c.fill();c.stroke()}
  else if(p.moustache){c.fillStyle=p.moustache;c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.moveTo(0,32);c.quadraticCurveTo(38,14,78,46+Math.sin(t*6)*3);c.quadraticCurveTo(36,62,0,48);c.quadraticCurveTo(-36,62,-78,46+Math.sin(t*6)*3);c.quadraticCurveTo(-38,14,0,32);c.fill();c.stroke()}
  if(p.soot>.5){c.fillStyle='rgba(22,14,18,.72)';for(const[x,y,r]of[[-70,-40,46],[70,-60,44],[84,50,34],[-60,76,30],[8,-20,34],[20,90,26],[-104,20,24]]){c.beginPath();c.ellipse(x,y,r,r*.7,x,0,7);c.fill()}c.fillStyle='#fff';for(const q of[-1,1]){c.beginPath();c.arc(q*48,-6,24,0,7);c.fill()}c.fillStyle=INK;for(const q of[-1,1]){c.beginPath();c.arc(q*48,-6,bl?2:9,0,7);c.fill()}}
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
function iceBlock(c,k){c.save();c.globalAlpha=Math.min(1,k);const P=()=>{c.beginPath();c.moveTo(60,120);c.lineTo(150,40);c.lineTo(330,64);c.lineTo(500,30);c.lineTo(590,130);c.lineTo(604,500);c.lineTo(620,884);c.lineTo(24,884);c.lineTo(44,520);c.closePath()};P();const g=c.createLinearGradient(40,40,600,880);g.addColorStop(0,'rgba(190,240,255,.72)');g.addColorStop(.5,'rgba(96,190,240,.50)');g.addColorStop(1,'rgba(60,140,220,.66)');c.fillStyle=g;c.fill();c.strokeStyle=INK;c.lineWidth=18;c.lineJoin='round';c.stroke();c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=12;c.beginPath();c.moveTo(110,170);c.lineTo(100,430);c.moveTo(136,160);c.lineTo(130,250);c.moveTo(520,640);c.lineTo(536,800);c.stroke();c.fillStyle='#f4fbff';c.strokeStyle=INK;c.lineWidth=9;for(const x of[90,170,250,420,540]){c.beginPath();c.moveTo(x-22,884);c.lineTo(x,884+4);c.lineTo(x+22,884);c.lineTo(x,840);c.closePath();c.fill()}c.restore()}
function bagTop(c,p,t){c.strokeStyle=INK;c.lineJoin='round';
 if(p.band){const k=(p.turn||0)*10;c.fillStyle=p.band;c.lineWidth=11;c.beginPath();c.moveTo(-136+k,-112);c.quadraticCurveTo(0,-92,136+k,-112);c.lineTo(134+k,-68);c.quadraticCurveTo(0,-48,-134+k,-68);c.closePath();c.fill();c.stroke();for(const d of[0,18]){c.beginPath();c.moveTo(130+k,-92);c.quadraticCurveTo(180+k,-100+d+Math.sin(t*7+d)*12,206+k,-60+d*1.6+Math.sin(t*7+d)*20);c.lineTo(190+k,-40+d*1.6+Math.sin(t*7+d)*20);c.quadraticCurveTo(166+k,-74+d,130+k,-74);c.closePath();c.fill();c.stroke()}}
 if(p.shades>.5){const x=(p.look?.[0]||0)*22+(p.turn||0)*40;c.fillStyle='#14101c';c.lineWidth=8;for(const s of[-1,1]){c.beginPath();c.roundRect(x+s*48-42,-38,84,58,16);c.fill();c.stroke();c.save();c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.moveTo(x+s*48-24,-30);c.lineTo(x+s*48-6,-30);c.lineTo(x+s*48-26,8);c.lineTo(x+s*48-36,8);c.fill();c.restore()}c.lineWidth=12;c.beginPath();c.moveTo(x-10,-22);c.lineTo(x+10,-22);c.stroke()}
 if(p.snow){const h=p.snow;c.fillStyle='#f6faff';c.lineWidth=12;c.beginPath();c.moveTo(-150,-140);c.bezierCurveTo(-140,-170-90*h,-50,-190-120*h,0,-186-110*h);c.bezierCurveTo(60,-190-120*h,140,-170-80*h,150,-140);c.bezierCurveTo(120,-118,104,-150,80,-128);c.bezierCurveTo(50,-106,30,-150,0,-130);c.bezierCurveTo(-40,-108,-60,-150,-90,-126);c.bezierCurveTo(-120,-110,-130,-140,-150,-140);c.fill();c.stroke()}
 if(p.crown>.5){c.save();c.translate((p.turn||0)*10,-150-(p.hatUp||0));c.rotate(p.hatTilt??-.05);const g=c.createLinearGradient(-90,0,90,0);g.addColorStop(0,'#ffe58a');g.addColorStop(.5,'#f5b92e');g.addColorStop(1,'#b87412');c.fillStyle=g;c.lineWidth=14;c.beginPath();c.moveTo(-100,20);c.lineTo(-116,-86);c.lineTo(-56,-36);c.lineTo(0,-112);c.lineTo(56,-36);c.lineTo(116,-86);c.lineTo(100,20);c.quadraticCurveTo(0,40,-100,20);c.closePath();c.fill();c.stroke();c.lineWidth=5;for(const[x,y,q]of[[-52,2,'#e0344a'],[0,6,'#2f8fe0'],[52,2,'#e0344a']]){c.fillStyle=q;c.beginPath();c.arc(x,y,12,0,7);c.fill();c.stroke()}c.restore()}}

// short and enormous: traps, pecs, lats, a tiny waist
function buffBody(c,p,t){const sk=p.skin,br=Math.sin(t*3.1)*4;const P=()=>{c.beginPath();c.moveTo(250,352);c.bezierCurveTo(200,372,150,372,112-br,420);c.bezierCurveTo(70,470,120,560,206,650);c.lineTo(214,722);c.lineTo(426,722);c.lineTo(434,650);c.bezierCurveTo(520,560,570,470,528+br,420);c.bezierCurveTo(490,372,440,372,390,352);c.closePath()};
 P();let g=c.createLinearGradient(100,360,520,700);g.addColorStop(0,shade(p.coat,1.3));g.addColorStop(.5,p.coat);g.addColorStop(1,shade(p.coat,.55));c.fillStyle=g;c.fill();c.save();P();c.clip();
 c.fillStyle=sk;c.beginPath();c.moveTo(60,340);c.lineTo(196,340);c.quadraticCurveTo(214,470,120,520);c.lineTo(40,520);c.fill();c.beginPath();c.moveTo(580,340);c.lineTo(444,340);c.quadraticCurveTo(426,470,520,520);c.lineTo(600,520);c.fill();c.beginPath();c.moveTo(232,330);c.quadraticCurveTo(320,470,408,330);c.fill();c.strokeStyle=INK;c.lineWidth=7;c.beginPath();c.moveTo(196,340);c.quadraticCurveTo(214,470,120,520);c.moveTo(444,340);c.quadraticCurveTo(426,470,520,520);c.moveTo(232,340);c.quadraticCurveTo(320,466,408,340);c.stroke();
 c.fillStyle='rgba(255,255,255,.16)';for(const q of[-1,1]){c.beginPath();c.ellipse(320+q*88,455+br*.5,74,44,q*.12,0,7);c.fill()}
 c.strokeStyle='rgba(12,7,16,.85)';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(320,430);c.lineTo(320,506);c.moveTo(320,506);c.quadraticCurveTo(236,548+br,150,492);c.moveTo(320,506);c.quadraticCurveTo(404,548+br,490,492);c.stroke();c.lineWidth=6;c.beginPath();c.moveTo(320,528);c.lineTo(320,612);for(const y of[560,592]){c.moveTo(268,y);c.quadraticCurveTo(294,y+9,312,y);c.moveTo(328,y);c.quadraticCurveTo(346,y+9,372,y)}c.stroke();
 c.fillStyle='#fff';c.fillRect(180,618,280,120);c.fillStyle='#ff6f9c';for(let i=0;i<7;i++)c.fillRect(204+i*36,618,18,120);c.strokeStyle=INK;c.lineWidth=8;c.beginPath();c.moveTo(180,618);c.lineTo(460,618);c.stroke();c.fillStyle='#ffd23e';c.lineWidth=5;c.beginPath();c.moveTo(302,672);c.lineTo(338,672);c.lineTo(320,714);c.closePath();c.fill();c.stroke();c.fillStyle='#fff3f6';c.beginPath();c.arc(320,662,21,0,7);c.fill();c.stroke();c.restore();
 P();c.strokeStyle=INK;c.lineWidth=W;c.lineJoin='round';c.stroke()}
function buffArm(c,x0,y0,x1,y1,bend,col,s){const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy)||1;let b=bend*1.1;if(Math.abs(b)<.16)b=.16*(b<0?-1:1);const ex=(x0+x1)/2-dy*b,ey=(y0+y1)/2+dx*b;const seg=(ax,ay,bx,by,w0,w1,wm,k)=>{const a=Math.atan2(by-ay,bx-ax),l=Math.hypot(bx-ax,by-ay);c.save();c.translate(ax,ay);c.rotate(a);c.beginPath();c.moveTo(0,-w0);c.bezierCurveTo(l*.3,-wm,l*.6,-wm,l,-w1);c.lineTo(l,w1);c.bezierCurveTo(l*.65,wm*k,l*.3,wm*k,0,w0);c.closePath();c.restore()};
 const parts=[()=>seg(x0,y0,ex,ey,50,34,84,.9),()=>seg(ex,ey,x1,y1,38,24,62,.9),()=>{c.beginPath();c.arc(x0,y0,66,0,7)},()=>{c.beginPath();c.arc(ex,ey,33,0,7)},()=>{c.beginPath();c.arc(x1,y1,37,0,7)}];
 c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=W*1.9;for(const f of parts){f();c.stroke()}const g=c.createLinearGradient(x0,y0-80,x0+40,y0+190);g.addColorStop(0,'#ffe0c2');g.addColorStop(.45,col);g.addColorStop(1,shade(col,.74));c.fillStyle=g;for(const f of parts){f();c.fill()}
 c.strokeStyle='rgba(12,7,16,.8)';c.lineCap='round';c.lineWidth=7;const ux=(ex-x0)/(Math.hypot(ex-x0,ey-y0)||1),uy=(ey-y0)/(Math.hypot(ex-x0,ey-y0)||1),l=Math.hypot(ex-x0,ey-y0);c.beginPath();c.moveTo(x0+ux*52-uy*34,y0+uy*52+ux*34);c.quadraticCurveTo(x0+ux*64,y0+uy*64,x0+ux*52+uy*34,y0+uy*52-ux*34);c.stroke();c.lineWidth=5;c.beginPath();c.moveTo(x0+ux*l*.5-uy*26,y0+uy*l*.5+ux*26);c.quadraticCurveTo(x0+ux*l*.72-uy*2,y0+uy*l*.72+ux*2,x0+ux*l*.9-uy*16,y0+uy*l*.9+ux*16);c.stroke();
 c.lineWidth=6;c.beginPath();for(const q of[-12,2,16]){c.moveTo(x1+q,y1+6);c.lineTo(x1+q,y1+24)}c.stroke()}
