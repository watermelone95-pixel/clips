# look.sh DIR times : small test pictures, then one sheet
cd "$(dirname "$0")"; rm -rf $1; mkdir -p $1; ST=$1 IK=${IK:-.6} timeout 580 node render.mjs stills $2 > $1.log 2>&1; cut -c1-500 $1.log | grep -v '^ *$' | sort -u | head -${3:-24}; python3 - $1 <<'P'
import sys,glob
from PIL import Image,ImageDraw,ImageFont
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));C=min(6,max(1,len(F)));w,h=300,533
if F:
    S=Image.new('RGB',(C*w,-(-len(F)//C)*h));D=ImageDraw.Draw(S);ft=ImageFont.load_default(20)
    for i,f in enumerate(F):S.paste(Image.open(f).resize((w,h)),(i%C*w,i//C*h));D.text((i%C*w+6,i//C*h+4),'%.2f'%(int(f[-10:-4])/100),fill='#0f0',font=ft,stroke_width=2,stroke_fill='#000')
    S.save(sys.argv[1]+'.png')
P
