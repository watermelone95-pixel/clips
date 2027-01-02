# build.js = old helpers + the star city + six sets
H=open('build_head.js').read();S=open('bits_src.js').read()
S=S[:S.index('// ================= 1. January')].replace('paint(','pnt(')
H=H.replace("export const NL=12,CY=104,WR=86;   // the map: twelve stages riding a giant New Year's clock, one for each hour","export const NL=6,CY=96,WR=78;   // the map: a giant six-pointed police star, one rank on each point")
i=H.index("export const O=[null");j=H.index("export const S=0")
H=H[:i]+"export const O=[null,[0,13,40],[67,57,24],[-67,57,24],[-67,135,24],[67,135,24],[0,177,24]];\n"+H[j:]
H=H.replace("import {person} from './draw.js'","import {person,goose} from './draw.js'").replace("Math.abs(x)<62&&z>-30","Math.abs(x)<92&&z>-34")
i=H.index("export const FAR=");j=H.index("const NC=");H=H[:i]+H[j:]
i=H.index("{const L=[],H=[];   // bars");j=H.index(" const mk=(A,halo)=>")
H=H[:i]+open('star.js').read()+H[j:]
H=H.replace("// ---- the giant clock","// ---- the giant police star")
open('build.js','w').write(H+'\n'+open('people.js').read()+'\n'+S+'\n'+open('sets.js').read())
