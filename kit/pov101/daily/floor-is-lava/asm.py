# build.js = old helpers + lava world + six sets
H=open('build_head.js').read();TL=open('build_tail.js').read();S=open('build_sets.js').read().split('\n')
imp=H[:H.index('export const NL=12')].replace('hAt,water','hAt,lava,water')
i=H.index('export function M(');j=H.index('// ---- sky, sea, island');help_=H[i:j]+'export const skyM=dome();scene.add(skyM);\n'
i=H.index('const facade=()');j=H.index('{const B=[],nr=rnd(41)');fac=H[i:j].replace('vec3(.55,.15,.5)*exp(-y*.05)*.8','vec3(1.3,.42,.08)*exp(-max(vW.y,0.)*.045)*1.0').replace("if(up<.5&&vs.y>.45)","if(up<.5&&vs.y>2.)")
i=H.index('// drifting clouds');j=H.index('// ---- helpers for sets');cl=H[i:j]
k=cl.index('export const clouds=');cl=cl[:k]+"export const clouds=new Sprites(20,cloudT,(i,t)=>{const a=h(i)*3.1416+t*.01,q=150+h(i+9)*240,x=cos(a)*q,z=-sin(a)*q-34;return{x,y:30+h(i+4)*170,z,s:80+h(i+2)*80,k:.42,a:.55,c:i%3?'#e8a8a0':'#b08ab8'}});scene.add(clouds.g);\n"
hs=H[H.index('// ---- helpers for sets'):]+'\n'+TL
a=hs.index("const K=[{kind:'hoodie',coat:'#3e8ed0'");b=hs.index("];K.forEach(")
hs=hs[:a]+"""const K=[{kind:'hoodie',coat:'#3e8ed0',hair:'#3a2422'},{kind:'suit',coat:'#8a3a6a',hair:'#d9903a',tie:'#ffd23e'},{kind:'farmer',coat:'#e2553a',hair:'#8a5a2c'},{kind:'hoodie',coat:'#3fa06a',hair:'#1f1a24',skin:'#c98d62'},{kind:'sweater',coat:'#2c4a88',hair:'#b9b4b0',skin:'#e9bd92'},{kind:'granny',coat:'#4aa0c8',hair:'#d8d4e4',glasses:1},{kind:'suit',coat:'#1f8a8a',hair:'#1a1420',skin:'#7a4a34',tie:'#ff7ab0'},{kind:'kid',coat:'#ff5a4a',hair:'#3a2422',gog:1},{kind:'kid',coat:'#3fb6ff',hair:'#e8b04a',pig:1,trunk:'#e8402f'},{kind:'kid',coat:'#5cc25a',hair:'#1f1a24',skin:'#c98d62',trunk:'#7a4bd8'},{kind:'kid',coat:'#ffb52e',hair:'#7a2a30',skin:'#8f5f42',pig:1},{kind:'kid',coat:'#c77bff',hair:'#1a1420',skin:'#7a4a34',gog:1,trunk:'#2a9a5a'},{kind:'kid',coat:'#ff86b8',hair:'#f0d080',trunk:'#3a5ac8'},{kind:'kid',coat:'#22b4b4',hair:'#c0482a',skin:'#f4cfae',trunk:'#ffb52e'}"""+hs[b:]
for x,y in[("const ms=L.map(([x,z,s],i)=>{","const ms=L.map(([x,z,s,yy=0],i)=>{"),("export function crowd(k,L){","export function crowd(k,L,kids){const B0=kids?7:0;"),("z:O[k][2]+z,i}","z:O[k][2]+z,i,yy}"),("for(const{m,x,z,i}of ms){const r","for(const{m,x,z,i,yy}of ms){const r"),("O[k][1]+.12+Math.abs","O[k][1]+yy+.12+Math.abs"),("CM[(i*5+k)%14]","CM[B0+(i*5+k)%7]"),("CR[((i*5+k)%14)*6","CR[(B0+(i*5+k)%7)*6")]:
    assert x in hs,x;hs=hs.replace(x,y)
W=open('world_lava.js').read().replace('//@@HELP',help_).replace('//@@FACADE',fac).replace('//@@CLOUDS',cl)
e=next(i for i,l in enumerate(S) if l.startswith('// ================= 1. January'))
open('build.js','w').write(imp+W+hs+'\n'.join(S[:e])+'\n'+open('sets.js').read())
