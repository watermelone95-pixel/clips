# v2 films: python3 build3.py NAME   (after voice.py NAME). Same parts/NAME.js sections as build.py, drawn with v2/*.js (3D characters)
import sys,json,re,os,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=sys.argv[1]; d=f'f_{n}/'
film=open(f'parts/{n}.js').read(); sec=lambda k:(film.split('//@@'+k)[1].split('//@@')[0].split('\n',1)+[''])[1]
rd=lambda p:open(p).read()
open(d+'art.js','w').write('')
open(d+'film.js','w').write(rd('v2/stage.js')+rd('v2/people.js')+rd('v2/things.js')+sec('CAST')+'  const SETS = {\n'+sec('SETS')+'  };\n'+rd('v2/end.js').replace('  const buf =','  const CUTS = [\n'+sec('CUTS')+'  ];\n'+sec('TITLE')+'  const buf =',1))
L=json.load(open(d+'lines.json')); M=json.loads(re.search(r'//@@META(.*)',film)[1]); st=[];t=0
for (_,x),p in zip(L,M['pad']+[0]*99): st.append(round(t*30)/30); t+=x+p
D=round((st[-1]+L[-1][1]+1.3)*30)/30; ev={k:st[v[0]]+v[1] for k,v in M['ev'].items()}
env=[]
for i in range(len(L)):
    a,sr=sf.read(f'{d}n{i}.wav'); h=sr//30; r=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); r=np.clip(r/max(1e-6,np.percentile(r,95))*1.05-.08,0,1); r=np.convolve(r,[.25,.5,.25],'same') if len(r)>3 else r; env.append([round(float(x),2) for x in r])
s=rd('base/score.js'); i=s.index('  const lines ='); j=s.index('  const markers =')
s=s[:i]+f"  const lines = {json.dumps(L)}, LEAD = 0.15, starts = {json.dumps(st)}, DURATION = {D}, ev = {json.dumps(ev)}, mood = {json.dumps(M['mood'])}, env = {json.dumps(env)};\n"+s[j:]
open(d+'score.js','w').write(s.replace('starts, lines, ev,','starts, lines, ev, mood, env,')); open(d+'song.js','w').write(rd('parts/song.js')); print(n,D,ev)
