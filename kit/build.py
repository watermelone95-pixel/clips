import sys,json,re,os,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n=sys.argv[1]; d=f'f_{n}/'
a=open('base/art.js').read()
def q(x,y):
    global a
    assert a.count(x)==1,(a.count(x),x[:60]); a=a.replace(x,y)
q("  function person(c, o, pose, p, expr) {",open('parts/beasts.js').read()+"  function person(c, o, pose, p, expr) {")
q("    const a = (p / 12) * TAU, run = pose === 'run', walk = pose === 'walk'","    if (o.beast) { expr0 = expr; (o.beast === 'emu' ? emu : bear)(c, o, pose, p, { ell, shape, line, taper }); c.restore(); paint(c, PW, PH, o.id); return; }\n    const a = (p / 12) * TAU, run = pose === 'run', walk = pose === 'dance' || pose === 'walk'")
q("[60 - swing * 90, -830]] : POSE[pose];","[60 - swing * 90, -830]] : pose === 'dance' ? [[-172, -900 - swing * 90], [-190 + swing * 40, -960 - swing * 210], [172, -900 + swing * 90], [190 + swing * 40, -960 + swing * 210]] : POSE[pose];")
q("    else {\n      shape(`M-36 ${sh - 20}L36","    else if (o.tunic) { shape(`M-32 ${sh - 20}L32 ${sh - 20}L0 ${sh + 78}Z`, o.trim || '#d9cfb8', 5); for (const s of [-1, 1]) shape(`M${s * 34} ${sh - 28}L${s * 70} ${sh + 8}L${s * 26} ${sh + 58}L0 ${sh + 74}Z`, o.lapel || o.coat, 5); line(`M0 ${sh + 78}L2 ${hem + 14 + by}`, 4); for (const s of [-1, 1]) if (o.pocket) shape(`M${s * 30} ${sh + 110}h${s * 44}v50h${-s * 44}Z`, o.lapel || o.coat, 4); shape(`M-94 ${sh + 252}Q0 ${sh + 272} 94 ${sh + 252}L95 ${sh + 282}Q0 ${sh + 302} -95 ${sh + 282}Z`, '#33231c', 5); shape(`M-16 ${sh + 260}h32v32h-32Z`, '#c9a25a', 4); if (o.badge) shape(`M46 ${sh + 78}l8 16 18 2 -13 12 4 18 -17 -9 -17 9 4 -18 -13 -12 18 -2Z`, '#e0b64c', 4); line(`M-60 ${sh + 310}Q-56 ${hem - 60} -66 ${hem}M58 ${sh + 310}Q66 ${hem - 60} 60 ${hem}`, 3, 'rgba(20,10,8,.55)'); }\n    else {\n      shape(`M-36 ${sh - 20}L36")
q("    if (o.old) line(","    if (o.coif) shape('M-86 66Q-112 -124 0 -138Q112 -124 86 66L64 44Q76 -66 0 -74Q-76 -66 -64 44Z', '#ddd3bd', 6);\n    if (o.old) line(")
film=open(f'parts/{n}.js').read(); cast,sets,cuts,titl=[film.split('//@@'+k)[1].split('//@@')[0].split('\n',1)[1] for k in('CAST','SETS','CUTS','TITLE')]
i=a.index('  const CAST = ['); j=a.index('  ].map((o, id)'); a=a[:i]+'  const CAST = [\n'+cast+a[j:]
open(d+'art.js','w').write(a)
f=open('base/film.js').read()
i=f.index('  // ---------- sets ----------'); j=f.index('  const built = {}; let gl;')
f=f[:i]+open('parts/extra.js').read()+'  const SETS = {\n'+sets+'  };\n'+f[j:]
i=f.index('  function title(ctx, u)'); j=f.index('  function white('); f=f[:i]+titl+f[j:]
i=f.index('  const CUTS = ['); j=f.index('  function caption('); f=f[:i]+'  const CUTS = [\n'+cuts+'  ];\n'+f[j:]
f=f.replace('&& ![5, 13].includes(k)','').replace('(/\\.$/.test(w)','(/[.?]$/.test(w)'); assert '[.?]$' in f
open(d+'film.js','w').write(f)
L=json.load(open(d+'lines.json')); M=json.loads(re.search(r'//@@META(.*)',film)[1]); P=M['pad']
st=[];t=0
for (_,x),p in zip(L,P+[0]*99): st.append(round(t*30)/30); t+=x+p
D=round((st[-1]+L[-1][1]+2)*30)/30
s=open('base/score.js').read().replace("pickFormat('9:16')",f"pickFormat('{M.get('format','9:16')}')"); i=s.index('  const lines ='); j=s.index('  const markers ='); ev={k:st[v[0]]+v[1] for k,v in M['ev'].items()}
s=s[:i]+f"  const lines = {json.dumps(L)}, LEAD = 0.15, starts = {json.dumps(st)}, DURATION = {D}, ev = {json.dumps(ev)}, mood = {json.dumps(M['mood'])};\n"+s[j:]
s=s.replace('starts, lines, ev,','starts, lines, ev, mood,'); open(d+'score.js','w').write(s); open(d+'song.js','w').write(open('parts/song.js').read()); print(n,D,ev)
