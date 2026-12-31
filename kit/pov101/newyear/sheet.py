import sys,glob,json
from PIL import Image,ImageDraw,ImageFont
d,a,b,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];TM=json.load(open('timing.json'))
F=[f for f in sorted(glob.glob(d+'/*.jpg')) if a<=int(f[-10:-4])/100<b];C=6;w,h=400,225
S=Image.new('RGB',(C*w,-(-len(F)//C)*h));D=ImageDraw.Draw(S);ft=ImageFont.load_default(20)
for i,f in enumerate(F):
    t=int(f[-10:-4])/100;im=Image.open(f).resize((w,h));S.paste(im,(i%C*w,i//C*h));l=next((s['id'] for s in TM if t<s['t1']),'?');D.text((i%C*w+6,i//C*h+200),f'{t:.1f} {l}',fill='#0f0',font=ft,stroke_width=2,stroke_fill='#000')
S.save(o,quality=82);print(len(F))
