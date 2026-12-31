# line up the new recording with the script, then place every phrase in its scene
import json,re,glob,sys,difflib
W=[[] for _ in range(13)]
for l in open('w.txt'):
  h,r=l.rstrip('\n').split(' ',1)
  for q in r.split('|'):a=q.rsplit(' ',2);W[int(h[1:])-1].append([a[0],float(a[1]),float(a[2])])
T=json.load(open('../nb/timing.json'));t0={s['id']:s['t0'] for s in T};nx={s['id']:(T[i+1]['t0'] if i+1<len(T) else 883.1) for i,s in enumerate(T)}
N={'1':'one','2':'two','3':'three','4':'four','6':'six','7':'seven','9':'nine','10':'ten','12':'twelve','20':'twenty','30':'thirty'}
nm=lambda w:N.get(re.sub(r'[^a-z0-9]','',w.lower()),re.sub(r'[^a-z0-9]','',w.lower()))
ph=[]
for l in open('story.txt'):
  i,x=l.rstrip('\n').split('|');off=0.
  for k,s in enumerate(re.split(r'(@[\d.]+) ',x)):
    if s.startswith('@'):off=float(s[1:]);continue
    if s.strip():ph.append(dict(id=i,at=t0[i]+off,anch=off>0,words=s.split()))
  # split point list
part=lambda i:13 if i in('h2','12o','12q') else 1 if i[0]=='h' else int(re.match(r'\d+',i)[0])
bad=0
for p in range(1,14):
  P=[q for q in ph if part(q['id'])==p];W[p-1]=[w for w in W[p-1] if not(p==1 and w[2]<=5.6)] if p==1 else W[p-1];S=[(q,k) for q in P for k in range(len(q['words']))];a=[nm(q['words'][k]) for q,k in S];b=[nm(w[0]) for w in W[p-1]]
  m={}
  for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if t=='equal':
      for d in range(i2-i1):m[i1+d]=j1+d
    elif t=='replace':
      print(p,'said',b[j1:j2],'for',a[i1:i2]);
      for d in range(i2-i1):m[i1+d]=j1+min(d*(j2-j1)//(i2-i1),j2-j1-1)
    else:print(p,t,a[i1:i2],b[j1:j2])
  for q in P:q['ix']=[m.get(n) for n,(r,k) in enumerate(S) if r is q];q['part']=p
json.dump(ph,open('ph.json','w'))
for n,q in enumerate(ph):
  w=W[q['part']-1];g=[i for i in q['ix'] if i is not None];q['s']=w[g[0]][1];q['e']=w[g[-1]][2]
  nxt=ph[n+1]['at'] if n+1<len(ph) and ph[n+1]['id']==q['id'] else nx[q['id']];q['room']=nxt-q['at'];q['w']=[w[i][1:] if i is not None else None for i in q['ix']];z=[w[i] for i in g];gp=[b[1]-a[2] for a,b in zip(z,z[1:])];q['gaps']=sum(x for x in gp if x>.25);q['need']=q['e']-q['s']-sum(x-.25 for x in gp if x>.25)
  r=(q['need']+.1)/q['room']
  if r>1.0:print(q['id'],' '.join(q['words'])[:40],'need %.1f room %.1f x%.2f'%(q['need'],q['room'],r))
json.dump(ph,open('ph.json','w'))
