# st.sh outdir cols times
rm -rf $1; ST=$1 timeout 1500 node render.mjs stills $3 2>&1 | grep -E "FAIL|PAGE|ERR|LOST"; python3 - $1 $2 <<'P'
import sys,glob;from PIL import Image
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=int(sys.argv[2]);w=1920//n;h=w*9//16;W=Image.new('RGB',(w*n,h*-(-len(F)//n)))
for i,f in enumerate(F):W.paste(Image.open(f).resize((w,h)),(i%n*w,i//n*h))
W.save('z.jpg',quality=88)
P
