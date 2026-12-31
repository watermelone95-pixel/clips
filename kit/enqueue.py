# usage: python3 enqueue.py entry.json   adds one finished film to QUEUE.json (finished now, due 20 hours later). Refuses doubles.
import json,sys,os
from datetime import datetime,timedelta,timezone
os.chdir(os.path.dirname(os.path.abspath(__file__))); e=json.load(open(sys.argv[1])); q=json.load(open('QUEUE.json')); n=datetime.now(timezone.utc).replace(microsecond=0)
assert e['name'] not in [x['name'] for x in q],'already waiting'; assert e['connector'] in('youtube','tiktok_organic') and e['look'] in('dusk','torch') and (e['title'] is None or len(e['title'])<=70)
o={k:e[k] for k in('kind','name','file','channel','connector','account','title','caption','topic','look')}; z=lambda t:t.isoformat().replace('+00:00','Z'); o['finished_at']=z(n); o['post_after']=z(n+timedelta(hours=20))
q.append(o); open('QUEUE.json','w').write(json.dumps(q,indent=1,ensure_ascii=False)+'\n'); print(o['name'],o['post_after'])
