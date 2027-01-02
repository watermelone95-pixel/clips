{const L=[],H=[];
 const bar=(x,y,z,l,t,c,ph,rz=0,hs=5)=>{L.push([x,y,z,l,t,c,ph,rz]);H.push([x,y,z+t*.7+.1,l+1.5,hs,c,ph,rz])};
 const dark=tm('concrete',{s:.11,b:1.1,tint:'#2a3a8a',spec:.9,gl:50,crisp:1}),mar=tm('marble',{s:.09,b:.6,tint:'#5a7ae0',spec:.9,gl:80,crisp:1}),gold=rayMat('#f2ad2e',{metal:1,rough:.08,f0:.9});
 // faceted star: every point is two bright slopes meeting at a ridge
 const pts=[...Array(12)].map((_,i)=>{const a=PI/2-i*PI/6,r=i%2?40:72;return[cos(a)*r,CY+sin(a)*r]});
 {const star=(k,z0,zc,m)=>{const P=[];for(let i=0;i<12;i++){const A=pts[i],B=pts[(i+1)%12],q=p=>[p[0]*k,CY+(p[1]-CY)*k,z0];P.push(0,CY,zc,...q(B),...q(A))}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.computeVertexNormals();return M(g,m,null)};
  const s=new T.Shape();pts.forEach((p,i)=>i?s.lineTo(p[0]*1.07,CY+(p[1]-CY)*1.07):s.moveTo(p[0]*1.07,CY+(p[1]-CY)*1.07));M(new T.ExtrudeGeometry(s,{depth:9,bevelEnabled:true,bevelSize:1,bevelThickness:1,bevelSegments:2}),dark,[0,0,-12]);
  const gs=star(1,-1.5,13,new T.MeshBasicMaterial({vertexColors:true,fog:false,side:T.DoubleSide})),cc=new Float32Array(108),K=new T.Color();for(let i=0;i<12;i++)for(let j=0;j<3;j++){K.set(['#ffe27a','#f0a526'][i%2]).multiplyScalar(j?(i%2?.85:1.15):(i%2?.5:.75));cc.set([K.r,K.g,K.b],(i*3+j)*3)}gs.geometry.setAttribute('color',new T.Float32BufferAttribute(cc,3))}
 // enamel medal in the middle
 M(cy(34,35,4,72).rotateX(PI/2),gold,[0,CY,10]);
 const ft=tex(1400,1400,(c,w)=>{const m=w/2,g=c.createRadialGradient(m,m,40,m,m,m);g.addColorStop(0,'#3a62f0');g.addColorStop(.6,'#1a2a9a');g.addColorStop(1,'#0a1048');c.fillStyle=g;c.fillRect(0,0,w,w);c.translate(m,m);for(let i=0;i<24;i++){c.rotate(PI/12);c.fillStyle=i%2?'rgba(120,170,255,.16)':'rgba(255,90,120,.08)';c.beginPath();c.moveTo(0,0);c.lineTo(-60,-m);c.lineTo(60,-m);c.fill()}c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';for(const[r,l,q]of[[.95,18,'#ffd23e'],[.68,8,'#ffd23e']]){c.strokeStyle=q;c.lineWidth=l;c.beginPath();c.arc(0,0,m*r,0,7);c.stroke()}
  const arc=(s,r,a0,st,z,f)=>{c.font=z+'px Bangers';[...s].forEach((q,i)=>{c.save();c.rotate(a0+(i-(s.length-1)/2)*st);c.translate(0,-r);c.fillStyle=f;c.fillText(q,0,0);c.restore()})};arc('NEON CITY',m*.81,0,.20,150,'#fff');
  c.save();c.rotate(PI);arc('★ ★ ★',m*.81,0,.20,110,'#ffd23e');c.restore();c.font='330px Bangers';c.strokeStyle=INK;c.lineWidth=44;c.strokeText('POLICE',0,12);c.fillStyle='#ffe04a';c.fillText('POLICE',0,12)});
 M(new T.CircleGeometry(32.5,72),new T.MeshBasicMaterial({map:ft,fog:false}),[0,CY,12.2],big,{cast:false});
 for(let i=0;i<60;i++){const a=i/60*2*PI;bar(sin(a)*36,CY+cos(a)*36,11.6,36*2*PI/60*.7,.6,i%2?'#ffd76a':'#fff0c0',i/10,-a,3)}
 // red and blue running lights along every edge, like a siren
 for(let i=0;i<12;i++){const A=pts[i],B=pts[(i+1)%12],n=7,k=1.045;for(let j=0;j<n;j++){const u=(j+.5)/n,x=(A[0]+(B[0]-A[0])*u)*k,y=CY+(A[1]+(B[1]-A[1])*u-CY)*k,l=Math.hypot(B[0]-A[0],B[1]-A[1])/n;bar(x,y,-1.2,l*.8,.75,i%4<2?'#ff2f5e':'#2f8fff',(i%4<2?0:.5)+j/14,Math.atan2(B[1]-A[1],B[0]-A[0]),8)}}
 // what it stands on
 for(const s of[-1,1]){const x0=s*58,x1=s*26,y1=CY-34,l=Math.hypot(x1-x0,y1),a=Math.atan2(y1,x1-x0);const m=M(bx(l,7,7),dark,[(x0+x1)/2,y1/2,-16]);m.rotation.z=a;bar((x0+x1)/2,y1/2,-12.2,l*.96,.6,s<0?'#ff2f5e':'#2f8fff',.1,a,6);M(bx(24,8,22),mar,[x0,5,-16]);bar(x0,8.4,-4.8,24,.5,'#ffd23e',.4)}
 M(cy(40,46,5,72),mar,[0,3.4,36]);M(cy(33,36,4,72),dark,[0,7.5,36]);for(let i=0;i<40;i++){const a=i/40*PI;bar(cos(a)*43.5,4.6,36+sin(a)*43.5,2.8,.4,i%2?'#ff2f5e':'#2f8fff',i/10,0,3);bar(cos(a)*35,8.6,36+sin(a)*35,2.2,.35,'#ffd76a',i/8,0,2.4)}
 for(let i=-9;i<=9;i++){const x=i*25+12.5;for(let j=-8;j<=8;j++){const z=j*25-6;if(Math.hypot(x*.92,z)>225||Math.abs(x)<90&&z>-44)continue;for(const o of[-6,3])bar(x,2.3,z+o,.5,.5,(i+j)%2?'#ffb060':'#ff4f7a',(j+i*.3)/4,0,2.2)}}
 // a stage for every rank
 const HU=['','#35e0ff','#ff2f8e','#c03cff','#ffa62e','#ff5a4a','#ffd93e'],PW=[0,31,31,27,27,21,27];for(let k=1;k<=6;k++){const[x,y,z]=O[k],w=PW[k],c=HU[k],d0=-12,d1=10.4,dm=(d0+d1)/2,D=d1-d0;M(bx(w,2.2,D),mar,[x,y-1.25,z+dm]);M(bx(w*.86,2.2,D*.8),dark,[x,y-3.4,z+dm]);if(k>1){M(cy(D*.36,2.6,6,4).rotateY(PI/4),dark,[x,y-7.4,z+dm],big,{sc:[w/D*.9,1,1]});M(new T.SphereGeometry(2.2,22,16),gold,[x,y-10.6,z+dm])}
  bar(x,y-.55,z+d1+.2,w+.8,.7,c,.0,0,11);bar(x,y-2.0,z+d1+.2,w+.8,.32,HU[k%6+1],.4,0,6);bar(x,y-3.6,z+dm+D*.4+.2,w*.84,.3,c,.7,0,5)}
