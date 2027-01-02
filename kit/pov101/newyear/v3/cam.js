// far views of the clock: a different trip every time. [turn, height angle, distance, look-at y] or a chase along the rim
const map=(t,az,el=13,d=292,y=112)=>[t,0,0,y,0,az,el,d,48,0];const K0=[];const CUTW=[];
const SHOT=[[0,3,1,0],[24,-1,.88,.03],[-7,1,.66,0],[-30,15,1.12,-.02],[10,30,1.22,0],[-17,-3,.92,-.045],[33,7,1.0,0],[4,2,.72,.03]];   // [turn, height, distance, roll]
const LIM={1:[-3,40],2:[2,36],3:[-3,40],4:[4,38],5:[4,38],6:[-3,40],7:[-3,40],8:[-2,40],9:[-3,40],10:[-3,38],11:[3,36],12:[-3,42]};
const KEEP=new Set(['3H','10H','7f','7g','11j','11l','12p','12H','12s','12t','12u','ZH','8i']),CUTALL=new Set(['12d','10g']);let shotN=0,lastS=0;const vary=(o,q,f)=>{if(o===2&&q[4]<-2.5&&q[2]<3&&q[3]>1.4&&q[7]<6){q=q.slice();q[3]+=.5}const S=SHOT[f??(shotN++%SHOT.length)],[lo,hi]=LIM[o];let az=q[5]*.5+S[0],el=q[6]*.6+S[1]+(S[1]>12?0:1),d=q[7]*S[2];if(q[7]>10){az=q[5]*.9+S[0]*.4;d=q[7]*Math.max(.9,S[2])}el=cl(el,q[6]<0?-9:lo,hi);d=Math.max(d,q[7]<3?q[7]*.95:2.3);const ty=q[3],mn=.42;if(ty+sin(el*rad)*d<mn)el=Math.asin((mn-ty)/d)/rad;return[q[0],q[1],q[2],q[3],q[4],cl(az,-40,40),el,d,q[8]-(S[2]<.8?4:0),q[9]+S[3]]};
for(const id in D){const lv=lineLv(id),o0=lv==='Z'?1:lv,c=D[id].cam;if(!c)continue;const S=c.split('|').map(q=>{const[tt,p,az,el,d,f=47,r=0]=q.trim().split(/\s+/),[pp,jj]=p.split('@'),o=+jj||o0;const q2=[tk(id,tt)-(id==='h0'&&tt==='0'?1:.12),o,...pp.split(',').map(Number),+az,+el,+d*(d<8?.84:1),+f,+r];q2.jump=!!jj;return q2});
  // cut on the line, and again inside it whenever a shot has run long enough
  const end=we(id),first=TM.find(s=>lineLv(s.id)===lv&&!/^[LhZ]/.test(s.id))?.id===id;let last=S[0][0];S.forEach((q,i)=>{const nx=S[i+1]?.[0]??end;const forced=CUTALL.has(id)||q.jump||(i&&S[i-1].jump);let cut=forced||(i===0?!first&&id!=='h0'&&id!=='Z2':q[0]-last>1.55&&nx-q[0]>.5);if(id==='h0')cut=false;if(cut){last=q[0];const fix=KEEP.has(id),n=fix?q.slice():vary(q[1],q);n.c=1;n.jump=q.jump;n.f=n.slice();S[i]=n;if(!fix)S[i].st=(shotN-1)%SHOT.length}else if(i&&S[i-1].st!==undefined){const n=vary(q[1],q,S[i-1].st);n.st=S[i-1].st;n.jump=q.jump;S[i]=n}else S[i]=q});
  // a long hold gets one more angle
  for(let i=0;i<S.length;i++){const nx=S[i+1]?.[0]??end+.2;if(nx-S[i][0]>4.4&&id!=='h0'&&!KEEP.has(id)){const m=S[i].slice();m[0]=S[i][0]+(nx-S[i][0])*.52;const base=c.split('|')[Math.min(i,c.split('|').length-1)].trim().split(/\s+/);m[5]=+base[2];m[6]=+base[3];m[7]=+base[4]*(base[4]<8?.84:1);m[8]=+(base[5]||47);m[9]=0;const n=vary(m[1],m);n.c=1;n.st=(shotN-1)%SHOT.length;S.splice(i+1,0,n);i++}}
  for(const q of S)K0.push(q)}
const cutK=q=>{q.c=1;return q};
K0.push([DP[0],12,.9,1.6,3.6,-4,6,6.5,48,0],map(DP[0]+1.9,-34,3,250,130),map(w('h4'),-16,9,296,120),map(w('h5'),8,14,290,120),map(AR[1]-2.0,20,9,280));
// trips between levels: whole clock, close chase along the rim, low hero from the streets, from above, side sweep
const TR=[(t,k,s)=>[map(t+2.0,s*24,12,285)],
 (t,k,s)=>{const a=O[k],b=O[k+1];return[[t+1.7,0,(a[0]+b[0])/2,(a[1]+b[1])/2+4,30,s*30,8,118,50,s*.05]]},
 (t,k,s)=>[[t+2.0,0,0,108,0,s*20,-15,270,52,-s*.03]],
 (t,k,s)=>[map(t+2.0,-s*12,34,285,98)],
 (t,k,s)=>{const a=O[k],b=O[k+1];return[[t+1.7,0,(a[0]+b[0])/2*.8,(a[1]+b[1])/2,30,-s*42,16,165,48,-s*.04]]}];
for(let k=1;k<NL;k++){const s=k%2?1:-1,Q=TR[(k-1)%5](DP[k],k,s);K0.push(...Q);const q=Q[0].slice();q[0]=AR[k+1]-1.7;q[5]*=.45;q[7]*=.86;q[9]*=-.4;if((k-1)%5===1||(k-1)%5===4){q[2]=O[k+1][0]*.9;q[3]=O[k+1][1]}K0.push(q)}
K0.push(map(DP[12]+2.1,-26,12,290),map(ZA-1.7,-6,8,275),[DUR+.1,1,.7,1.6,-1.4,12,9,8.4,50,.03]);
const K=[];for(const q of K0.sort((a,b)=>a[0]-b[0])){if(K.length&&q[0]-K.at(-1)[0]<.28){if(q[1]===0||q.c)K.pop();else continue}K.push(q)}
const KK=K.map(q=>{const[t,l,x,y,z,az,el,d,f,r]=q;return{t,l,c:q.c,p:[x+(l?O[l][0]:0),y+(l?O[l][1]:0),z+(l?O[l][2]:0)],v:[az,el,Math.log(d),f,r],d}});
const pch=(get)=>{const K=KK,n=K.length,m=[];for(let i=0;i<n;i++){if(i===0||i===n-1||K[i].c||K[i+1].c){m.push(0);continue}const a=(get(i)-get(i-1))/(K[i].t-K[i-1].t),b=(get(i+1)-get(i))/(K[i+1].t-K[i].t);m.push(a*b<=0?0:2*a*b/(a+b))}return(i,u)=>{const D=K[i+1].t-K[i].t,a=get(i),b=get(i+1),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a+(u3-2*u2+u)*D*m[i]+(3*u2-2*u3)*b+(u3-u2)*D*m[i+1]}};
const CV=[0,1,2,3,4].map(j=>pch(i=>KK[i].v[j])),CP=[0,1,2].map(j=>pch(i=>KK[i].p[j]));
const segAt=t=>{t=cl(t,0,DUR);let i=0;while(i<KK.length-2&&t>=KK[i+1].t)i++;return i},CUTAT=(a,b)=>KK.some(q=>q.c&&q.t>a&&q.t<=b);
const jumpAt=t=>{const q=KK[segAt(t)];if(!q.l)return 0;const s=TM.find(s=>t<s.t1);const lv=lineLv(s?.id||'Z2'),n=lv==='Z'?1:lv;return q.l!==n&&!/^L/.test(s?.id||'')?q.l:0};
function rig(t){t=cl(t,0,DUR);const i=segAt(t),a=KK[i],b=KK[i+1];let v,d,p;if(b.c){const u=t-a.t,s=i%2?1:-1;v=[a.v[0]+s*u*1.5,a.v[1]+(i%3===0?u*.5:0),a.v[2]-Math.min(.22,u*.035)*(i%4===3?-1:1),a.v[3],a.v[4]];d=Math.exp(v[2]);p=a.p}else{const u=cl((t-a.t)/(b.t-a.t));v=CV.map(f=>f(i,u));d=Math.exp(v[2]);if(Math.abs(Math.log(b.d/a.d))>1.6){const e=cl((d-a.d)/(b.d-a.d));p=a.p.map((q,j)=>lerp(q,b.p[j],e))}else p=CP.map(f=>f(i,u))}
