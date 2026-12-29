# v2 films: python3 build3.py NAME   (after voice.py NAME). Same parts/NAME.js sections as build.py, drawn with v2/*.js (3D characters)
import sys,json,re,os,numpy as np,soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=sys.argv[1]; d=f'f_{n}/'
film=open(f'parts/{n}.js').read(); sec=lambda k:re.sub(r'^@use (\S+)$',lambda m:open('parts/'+m[1]).read(),(film.split('//@@'+k)[1].split('//@@')[0].split('\n',1)+[''])[1],flags=re.M)  # a line '@use L9.kit.js' pastes parts/L9.kit.js
rd=lambda p:open(p).read()
open(d+'art.js','w').write('')
L=json.load(open(d+'lines.json')); M=json.loads(re.search(r'//@@META(.*)',film)[1]); st=[];t=0
FPS=M.get('fps',30)
for (_,x,*_),p in zip(L,M.get('pad',[])+[0]*99): st.append(round(t*30)/30); t+=x+p
if 'at' in M: st=M['at']; assert len(st)==len(L) and all(st[i]+L[i][1]<=st[i+1]+.02 for i in range(len(L)-1)),[(i,round(st[i]+L[i][1]-st[i+1],2)) for i in range(len(L)-1) if st[i]+L[i][1]>st[i+1]]
D=M.get('dur') or round((st[-1]+L[-1][1]+1.3)*30)/30; ev={k:(v if isinstance(v,(int,float)) else st[v[0]]+v[1]) for k,v in M['ev'].items()}
def wide(t):  # long 16:9 films: the 3D picture is drawn at 80 percent and scaled up, words stay full size (much faster)
    if M.get('format')!='16:9': return t
    q=M.get('q',0.8); i=t.index('  // ---------- renderer and finishing ----------'); j=t.index('  function shot(ctx, name'); b=re.sub(r'\bW\b','GW',re.sub(r'\bH\b','GH',t[i:j])).replace('0, 0, GW, GH); }','0, 0, W, H); }').replace('drawImage(gl.domElement, 0, 0, GW, GH)','drawImage(gl.domElement, 0, 0, W, H)')
    return t[:i].replace('h: { value: H }','h: { value: H * %s }'%q)+'  const GW = Math.round(W * %s), GH = Math.round(H * %s);\n'%(q,q)+b+t[j:]
open(d+'film.js','w').write(wide(rd('v2/stage.js')+rd('v2/people.js')+rd('v2/things.js')+(rd('v3/you.js') if M.get('look')=='toon' else '')+sec('CAST')+'  const SETS = {\n'+sec('SETS')+'  };\n'+rd('v2/end.js').replace('  const buf =','  const CUTS = [\n'+sec('CUTS')+'  ];\n'+sec('TITLE')+'  const buf =',1)))
env=[]
for i in range(len(L)):
    a,sr=sf.read(f'{d}n{i}.wav'); h=sr//30; r=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); r=np.clip(r/max(1e-6,np.percentile(r,95))*1.05-.08,0,1); r=np.convolve(r,[.25,.5,.25],'same') if len(r)>3 else r; env.append([round(float(x),2) for x in r])
s=rd('base/score.js').replace("pickFormat('9:16')","pickFormat('%s')"%M.get('format','9:16')); i=s.index('  const lines ='); j=s.index('  const markers =')
s=s[:i]+f"  const lines = {json.dumps(L)}, LEAD = 0.15, starts = {json.dumps(st)}, DURATION = {D}, ev = {json.dumps(ev)}, mood = {json.dumps(M.get('mood',[]))}, env = {json.dumps(env)};\n"+s[j:]
s=s.replace('FPS = 30','FPS = %d'%FPS)
if M.get('lead') is not None: s=s.replace('LEAD = 0.15','LEAD = %s'%M['lead'])
open(d+'score.js','w').write(s.replace('starts, lines, ev,',"starts, lines, ev, mood, env, look: '%s',"%M.get('look',''))); open(d+'song.js','w').write(rd('parts/song.js')); print(n,D,ev)
