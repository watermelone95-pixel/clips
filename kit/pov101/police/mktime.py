# stand-in word times until Knox's recording exists: same words and ids, so the directions stay valid
import json,re
L=[l.split('|') for l in open('story.txt').read().strip().split('\n')];t=0;o=[]
for id,x in L:
    if id[0]=='L': t+=2.3 if id=='L1' else 1.3
    w=[]
    for q in x.split():
        d=.09+.043*len(re.sub(r'\W','',q));w.append([q,round(t,3),round(t+d,3)]);t+=d+.04+(.38 if q.endswith('...') else .27 if q[-1] in '.!?' else .15 if q[-1]==',' else 0)
    o.append({'id':id,'t0':w[0][1],'t1':round(t+.1,3),'words':w});t+=.10
    if id[0]=='L':t+=.35
o[-1]['t1']=round(t+.9,3);json.dump(o,open('timing.json','w'));print(o[-1]['t1'],[q['t1'] for q in o if q['id']=='6x'])
