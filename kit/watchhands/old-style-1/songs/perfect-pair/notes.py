import numpy as np,json
from scipy.signal import find_peaks
z=np.load('rows.npz');rows,med=z['rows'].astype(int),z['med']
n=len(med); X=np.zeros(n);Wd=np.zeros(n)
x4,w=348-388,388.   # placeholder, fixed below from frame 480 (C4 line 318, C5 line 695)
def track(i0,i1,x4,w):
    st=1 if i1>i0 else -1
    for i in range(i0,i1,st):
        pk,_=find_peaks(med[i],prominence=15); pk=[p for p in pk if 40<med[i][p]<75]; K=[];P=[]
        for p in pk:
            k=round((p-x4)/w)
            if abs(p-x4-k*w)<9: K.append(k);P.append(p)
        if len(K)>=2 and len(set(K))>=2: b,a=np.polyfit(K,P,1); w=b; x4=a
        elif K: x4+=(P[0]-(x4+K[0]*w))
        X[i],Wd[i]=x4,w
track(480,n,318,376.5); track(480,-1,318,376.5)
print('octave px',Wd.min(),Wd.max(),'C4 x',X.min(),X.max(),'max jump',np.abs(np.diff(X)).max(),np.abs(np.diff(Wd)).max())
WI=[.5,1,1.5,2,2.5,3.5,4,4.5,5,5.5,6,6.5]; BL={1,3,6,8,10}
ev=[]; FR=[(560,0),(700,1),(840,2)]
for yi,(y,r) in enumerate(FR):
    A=np.zeros((n,109),bool)
    for i in range(n):
        u=Wd[i]/7; L=rows[i,r]
        for p in range(36,97):
            c=X[i]+((p//12-5)*7+WI[p%12])*u; h=(.43 if p%12 in BL else .53)*u; a,b=c-h,c+h
            if a<5 or b>1074: continue
            q=lambda v:L[int(v)-4:int(v)+6]
            if q(a).max()>190 and q(b).max()>190:
                inner=L[int(a)+9:int(b)-8]; lab=(inner>150).mean()
                A[i,p]=True
    for p in range(36,97):
        d=np.diff(np.r_[0,A[:,p].astype(int),0]); s=np.where(d==1)[0];e=np.where(d==-1)[0]
        for a,b in zip(s,e):
            if b-a>=5: ev.append((yi,p,a,b))
D={k:[e[1:] for e in ev if e[0]==k] for k in range(3)}
print({k:len(v) for k,v in D.items()})
# vote: the same tile must be seen on at least two of the three rows, 16 frames apart
out=[]
allc=[(p,a-16*k,b-16*k,k) for k in D for p,a,b in D[k]]; allc.sort()
used=set()
for i,(p,a,b,k) in enumerate(allc):
    if i in used: continue
    g=[(a,b,k)]; used.add(i)
    for j in range(i+1,len(allc)):
        q=allc[j]
        if q[0]!=p or q[1]>a+5: break
        if j not in used and abs(q[2]-b)<=5: g.append(q[1:]);used.add(j)
    out.append((p,float(np.median([x[0] for x in g])),float(np.median([x[1] for x in g])),len({x[2] for x in g})))
from collections import Counter; print('rows agreeing',Counter(o[3] for o in out))
N=sorted([(a,b,p) for p,a,b,c in out if c>=2]); print(len(N),Counter(p for _,_,p in N))
print([o for o in out if o[3]==1][:30])
json.dump(N,open('n0.json','w'))
