"""plan.py -> hands/frames.json (one entry per video frame). Run from the kit folder: python3 hands/dump.py"""
import sys,json; sys.path.insert(0,'.'); import plan as p
r=lambda a,i:round(float(a[i]),4); F=[]
for f in range(int(p.DUR*30)):
    i=int(f/30*p.SR); F.append(dict(s=r(p.SPAN,i),m=r(p.MID,i),h=[dict(c=r(q['c'],i),a=r(q['act'],i),z=r(q['z'],i),roll=r(q['roll'],i),bob=r(q['bob'],i),f=[[r(g[k],i) for k in('x','press','black','lift')] for g in q['F']]) for q in p.H]))
json.dump(F,open('hands/frames.json','w')); print(len(F),'frames')
