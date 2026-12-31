# usage: voice.py <Knox new story.mp3>  -> voice.wav + cap.json (words with their times)
import json,sys,subprocess as S,numpy as np,soundfile as sf
SR=48000;S.check_call(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-ar',str(SR),'-ac','1','new.wav']);X,_=sf.read('new.wav',dtype='float32');O,sr=sf.read('/home/claude/nb/voice.wav',dtype='float32')
if sr!=SR:
  from scipy.signal import resample_poly;O=resample_poly(O,SR//24000 if sr==24000 else 1,1)
D=[88.047347,68.847347,60.357551,67.306122,60.749388,64.746122,43.090612,57.484082,49.960816,54.688980,31.962449,68.925714,22.349388];off=np.concatenate([[0],np.cumsum(D)])
T=json.load(open('/home/claude/nb/timing.json'));ph=json.load(open('ph.json'));new={q['id'] for q in ph}
N=int(883.119*SR);V=np.zeros(N+SR*4,'f4');C=[];rms=lambda x:float(np.sqrt((x[np.abs(x)>.01]**2).mean()+1e-9));REF=np.median([rms(O[int(s['t0']*SR):int(s['t1']*SR)]) for s in T if s['id'][-1]!='H'])
def quiet(t,a,b): # quietest spot near t
  i,j=int(max(0,a)*SR),int(b*SR);x=np.abs(X[i:j]);k=960
  if len(x)<k*2:return t
  e=np.convolve(x,np.ones(k)/k,'valid');return (i+int(e.argmin())+k//2)/SR
def tempo(x,r):
  if r<1.012:return x
  sf.write('a.wav',x,SR);S.check_call(['ffmpeg','-v','error','-y','-i','a.wav','-af',f'atempo={r:.4f}','-ar',str(SR),'b.wav']);return sf.read('b.wav',dtype='float32')[0]
ST=np.array(sorted({t[0]+off[q['part']-1] for q in ph for t in q['w'] if t}))
F=480;EN=np.sqrt((X[:len(X)//F*F].reshape(-1,F)**2).mean(1))
def tail(b): # the clock stops early on long words: follow the sound until he is really quiet
  n=ST[ST>b-.01];lim=min(b+1.3,(n[0] if len(n) else 1e9)+.03);i=int(b*SR/F)-1;m=int(lim*SR/F);q=0
  while i<min(m,len(EN)):
    q=q+1 if EN[i]<REF*.05 else 0
    if q>=11:return max(b+.02,(i-7)*F/SR)
    i+=1
  return lim
seq=[]
for s in T:
  if s['id'] in new:seq+=[('n',q) for q in ph if q['id']==s['id']]
  else:seq.append(('o',s))
end=0;fast=[]
for n,(k,q) in enumerate(seq):
  if k=='o':
    if q['id'][-1]=='H':C.append(q['words']);end=max(end,q['words'][-1][2]);continue
    a=q['words'][0][1]-.05;b=q['words'][-1][2]+.12;x=O[int(a*SR):int(b*SR)].copy();x[:240]*=np.linspace(0,1,240);x[-1200:]*=np.linspace(1,0,1200);i=int(a*SR);V[i:i+len(x)]+=x;end=b
    if q['id'][0] not in 'LZ' or q['id']=='Z2':C.append(q['words'])
    continue
  o=off[q['part']-1];w=[(a+o,b+o) if (z:=(a,b)) else 0 for a,b in [t or (None,None) for t in q['w']] if a is not None] if all(q['w']) else None
  W=[];last=None
  for t in q['w']:
    if t is None:t=(last[1],last[1]) if last else (q['s'],q['s'])
    W.append((t[0]+o,t[1]+o));last=t
  # sentences: split wherever he really pauses
  G=[[0]]
  for i in range(1,len(W)):
    if W[i][0]-W[i-1][1]>.22:G.append([i])
    else:G[-1].append(i)
  seg=[]
  for g in G:
    a,b=W[g[0]][0],W[g[-1]][1];a2=quiet(a,a-.22,a+.02);b2=tail(b)
    # numbers that share one time get spread out
    i=0
    while i<len(g):
      j=i
      while j+1<len(g) and W[g[j+1]][0]-W[g[i]][0]<.02:j+=1
      if j>i:
        e=W[g[j+1]][0] if j+1<len(g) else b2;z=W[g[i]][0];L=[len(q['words'][g[k]])+1 for k in range(i,j+1)];c=np.cumsum([0]+L)/sum(L)
        for k in range(i,j+1):W[g[k]]=(z+(e-z)*c[k-i],z+(e-z)*c[k-i+1])
      i=j+1
    W[g[-1]]=(W[g[-1]][0],max(W[g[-1]][1],b2-.03));seg.append((a2,b2,g))
  start=max(q['at']+.05,end+.10);nxt=seq[n+1] if n+1<len(seq) else None;lim=(nxt[1]['at'] if nxt[0]=='n' else nxt[1]['words'][0][1]-.12) if nxt else 883
  tot=sum(b-a for a,b,_ in seg);room=lim-start-.05;gp=min(.42,max(.05,(room-tot)/max(1,len(seg)-1))) if len(seg)>1 else 0;r=max(1,(tot+gp*(len(seg)-1))/max(.3,room));r=min(r,1.2 if r>1.2 else 1.14)
  if r>1.05:fast.append((q['id'],round(r,2)))
  t=start;ws=[]
  for a,b,g in seg:
    x=tempo(X[int(a*SR):int(b*SR)].copy(),r);f=min(360,len(x)//4);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(t*SR);V[i:i+len(x)]+=x*min(1.6,max(.6,REF/rms(x)))
    for j in g:ws.append([q['words'][j],round(t+(W[j][0]-a)/r,3),round(t+(W[j][1]-a)/r,3)])
    t+=len(x)/SR+gp/r
  end=t-gp/r
  if end>lim+.05:print('late',q['id'],round(end-lim,2))
  C.append(ws)
print('faster:',fast);sf.write('voice.wav',V[:N],SR,subtype='PCM_16');json.dump(C,open('cap.json','w'))
