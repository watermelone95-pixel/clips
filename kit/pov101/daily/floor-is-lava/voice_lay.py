# Runs in the Higgsfield sandbox next to a.mp3 (Knox, whole script) and a.json (faster-whisper small.en words: [[word,start,end],...]).
# Cuts Knox into phrases, lays them out with the pauses below, writes voice.wav + timing.json. Then transcribe voice.wav to check every word end.
import json,re,difflib,subprocess,numpy as np,wave
SR=24000;TEMPO=1.18   # Knox reads slowly: 1.18 still sounds natural
# [id, words, silence before, silence after]. Level titles get 1.82 s before them for the flight.
L=[("h1","This morning, the floor turned into lava.",.05,.22),("l1","Level one. The Couch.",1.15,.12),("l2","Level two. The Kitchen.",1.82,.06)]  # ... the full script goes here
NUM=dict(zip("one two three four five six seven thirty".split(),"1 2 3 4 5 6 7 30".split()))
nm=lambda w:(lambda q:NUM.get(q,q))(re.sub(r"[^a-z0-9]","",w.lower()))
A={};S=[(l[0],j) for l in L for j in range(len(l[1].split()))];sw=[nm(w) for l in L for w in l[1].split()]
W=json.load(open('a.json'));ww=[nm(w[0]) for w in W];T=[None]*len(sw)
for a,b,n in difflib.SequenceMatcher(None,sw,ww,autojunk=False).get_matching_blocks():
    for q in range(n):T[a+q]=[W[b+q][1],W[b+q][2]]
i=0
while i<len(T):
    if T[i] is None:
        j=i
        while j<len(T) and T[j] is None:j+=1
        a=T[i-1][1] if i else 0;b=T[j][0] if j<len(T) else W[-1][2]
        for q in range(i,j):T[q]=[a+(b-a)*(q-i)/(j-i),a+(b-a)*(q-i+1)/(j-i)]
        i=j
    else:i+=1
for s,t in zip(S,T):A[s]=[v/TEMPO for v in t]   # fix any word whisper timed badly by hand here
X=np.frombuffer(subprocess.run(f'ffmpeg -v error -i a.mp3 -af atempo={TEMPO} -ac 1 -ar {SR} -f f32le -',shell=True,capture_output=True).stdout,np.float32)
rms=lambda x,h=240:np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));R=rms(X)
def quiet(t0,t1):a,b=int(t0*100),max(int(t0*100)+1,int(t1*100));e=np.convolve(R,np.ones(5)/5,'same')[a:b];return(a+int(e.argmin()))/100
out=[];t=0;TM=[]
def sil(s):
    global t;n=int(round(s*SR));out.append(np.zeros(n,np.float32));t+=n/SR
for id,tx,pre,gap in L:
    s0=t;sil(pre);ws=tx.split();P=[];c=[];WW=[]
    for j,w in enumerate(ws):
        c.append(j)
        if re.search(r'[.,?!]$',w):P.append(c);c=[]
    for pi,c in enumerate(P):
        a=A[(id,c[0])][0];b=A[(id,c[-1])][1];g0=S.index((id,c[0]));g1=S.index((id,c[-1]));pe=A[S[g0-1]][1] if g0 else 0;ne=A[S[g1+1]][0] if g1+1<len(S) else len(X)/SR
        lo=quiet(max(0,pe-.12),a+.06);hi=quiet(b+.05,min(b+.34,max(ne+.05,b+.10)))   # look for the end AFTER the word, or "market" becomes "mark"
        x=X[int(lo*SR):int(hi*SR)].copy();r=rms(x);i0=max(0,np.where(r>.028)[0][0]*240-500);i1=min(len(x),np.where(r>.009)[0][-1]*240+1300);x=x[i0:i1];n=min(200,len(x)//4);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);base=lo+i0/SR;d=len(x)/SR
        for q in c:u,v=A[(id,q)];WW.append([ws[q],round(t+min(d,max(0,u-base)),3),round(t+min(d,max(.05,v-base)),3)])
        WW[-len(c)][1]=round(t,3);WW[-1][2]=round(t+d,3);out.append(x);t+=d;lw=ws[c[-1]];sil(gap if pi==len(P)-1 else .32 if lw.endswith('...') else .08 if lw.endswith(',') else .07)
    TM.append(dict(id=id,t0=round(s0,3),t1=round(t,3),words=WW))
x=np.concatenate(out);x=x/np.abs(x).max()*.9;json.dump(TM,open('timing.json','w'));w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close();print('TOTAL',t)
