# finished pictures + clean strip + new captions -> new.mp4 (video only). join.py out bitrate [t0 t1]
import json,os,subprocess as S,sys,numpy as np
from PIL import Image
from functools import lru_cache
H,W=1080,1920;out,br=sys.argv[1:3];lo,hi=(int(float(x)*24) for x in (sys.argv[3:5] or (0,883.125)));hi=min(hi,21195)
CAP=json.load(open('caps.json'));full={0,1,82,83,84}
def rd(f,h,s=0):
  p=S.Popen(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=S.PIPE,bufsize=W*h*3*4);p.stdout.read(W*h*3*s) if s else 0
  while len(b:=p.stdout.read(W*h*3))==W*h*3:yield np.frombuffer(b,'u1').reshape(h,W,3)
@lru_cache(8)
def cp(i,k):
  a=np.asarray(Image.open(f'c/{i}_{k}.png')).astype('f4');x=np.flatnonzero(a[...,3].any(0));l,r=x[0],x[-1]+1;return l,r,a[:,l:r,:3],a[:,l:r,3:]/255
fe=np.ones((160,1,1),'f4');fe[:10,0,0]=np.linspace(0,1,10);fe[-10:,0,0]=np.linspace(1,0,10)
enc=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','cas=.25,format=yuv420p','-c:v','libx264','-preset','medium','-b:v',br,'-maxrate','8M','-bufsize','16M',out],stdin=S.PIPE)
c=0
for p in range(lo//240,(hi-1)//240+1):
  g=f'/home/claude/gz/out/w{p:03d}.mp4';n=f'/home/claude/nbr2/out/w{p:03d}.mp4';o=f'/home/claude/nbr/out/w{p:03d}.mp4';s=max(0,lo-p*240)
  A=rd(g if p in full else n if os.path.exists(n) else o,1080,s);B=None if p in full else rd(f'/home/claude/cap/out/w{p:03d}.mp4',160,s)
  for k in range(s,240):
    f=p*240+k
    if f>=hi:break
    im=next(A).copy();t=f/24
    if B is not None:
      b=next(B);z=im[890:1050];im[890:1050]=(z*(1-fe)+b*fe+.5).astype('u1')
    while c<len(CAP)-1 and CAP[c]['b']<=t:c+=1
    q=CAP[c]
    if q['a']<=t<q['b']:
      l,r,x,a=cp(q['i'],0 if t-q['a']<.042 else 1 if t-q['a']<.084 else 2);im[890:1050,l:r]=(im[890:1050,l:r]*(1-a)+x*a+.5).astype('u1')
    enc.stdin.write(im.tobytes())
enc.stdin.close();print('exit',enc.wait())
