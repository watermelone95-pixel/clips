# usage: python3 look.py NAME [shot shot ...]  -> f_NAME/out/look.png: one frame from the middle of every shot (or only the given shots), numbered left to right, 4 per row
import sys,re,json,subprocess,os,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=sys.argv[1]; d=f'f_{n}/'
sc=open(d+'score.js').read(); st=json.loads(re.search(r'starts = (\[.*?\])',sc)[1]); D=float(re.search(r'DURATION = ([\d.]+)',sc)[1])
cuts=open(f'parts/{n}.js').read().split('//@@CUTS')[1].split('//@@TITLE')[0]
T=[0.0 if a is None or a=='' else st[int(a)]+float(b or 0) for a,b in re.findall(r'^    \[(?:0|AT\((\d+)(?:, ([\d.]+))?\)),',cuts,re.M)]
assert T==sorted(T),'cuts out of order'
E=T[1:]+[D]; want=[int(x) for x in sys.argv[2:]] or range(len(T))
print('shots',len(T),'shortest %.1f longest %.1f'%(min(b-a for a,b in zip(T,E)),max(b-a for a,b in zip(T,E))), 'duration',D)
pr={'%.2f'%(T[k]+(E[k]-T[k])*0.6):k for k in want}
subprocess.run(['node','song.js'],cwd=d,capture_output=True); shutil.rmtree(d+'out/stills',ignore_errors=True)
r=subprocess.run(['node','engine/render.js','stills',*pr],cwd=d,capture_output=True,text=True); print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if re.search('rror|undefined',l))[:1500])
w=480 if len(pr)>6 else 760
subprocess.run(['ffmpeg','-v','error','-y','-pattern_type','glob','-i','out/stills/*.png','-vf',f'scale={w}:-1,tile={4 if w==480 else 2}x{-(-len(pr)//(4 if w==480 else 2))}','-frames:v','1','-update','1','out/look.png'],cwd=d)
