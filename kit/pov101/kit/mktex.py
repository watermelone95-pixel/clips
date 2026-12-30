# colour + height for every surface. raw/<name>.png (photo) wins over the generated one.
import numpy as np,os
from PIL import Image
from scipy.ndimage import gaussian_filter as G
N=1024;os.makedirs('tx',exist_ok=True);os.makedirs('raw',exist_ok=True)
y,x=np.mgrid[0:N,0:N]/N;R=np.random.default_rng(3)
def noise(f,s,ay=1):  # tiling value noise
    r=np.random.default_rng(s);fy=max(1,int(f*ay));g=r.random((fy,f));u=x*f;v=y*fy;i=u.astype(int);j=v.astype(int);a=u-i;b=v-j;a=a*a*(3-2*a);b=b*b*(3-2*b);q=lambda p,o:g[p%fy,o%f];return (q(j,i)*(1-a)+q(j,i+1)*a)*(1-b)+(q(j+1,i)*(1-a)+q(j+1,i+1)*a)*b
def fbm(f,s,o=6,ay=1):
    t=0;w=0
    for k in range(o):
        if f<<k>N//2:break
        t=t+noise(f<<k,s+k,ay)*.5**k;w+=.5**k
    return t/w
S=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1))
mix=lambda a,b,t:np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]
grain=lambda k,s=0.:G(R.standard_normal((N,N)),s,mode='wrap')*k
ridge=lambda f,s,o=5,ay=1:1-np.abs(fbm(f,s,o,ay)*2-1)
def blocks(rows,cols,j,seed,vary):
    r=np.random.default_rng(seed);v=y*rows;j0=v.astype(int);u=x*cols+.5*(j0%2);i0=u.astype(int);wx=(fbm(12,seed,4)-.5)*.10;fu=(u%1)+wx*cols/rows*0;fv=v%1
    d=np.minimum(np.minimum(u%1,1-u%1)*(rows/cols),np.minimum(fv,1-fv))+wx*.35;m=S(j*.6,j*1.9,d);t=r.random((rows,cols));return m,t[j0%rows,i0%cols]*vary,d
def peb(n,a,b,seed):
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);p=r.random((n,2));z=a+(b-a)*r.random(n)**2;t=r.random(n);k=cKDTree(p,boxsize=1);d,i=k.query(np.stack([x.ravel()%1,y.ravel()%1],1),k=4);h=np.sqrt(np.clip(1-(d/z[i])**2,0,1));j=h.argmax(1);return h.max(1).reshape(N,N),t[i[np.arange(len(j)),j]].reshape(N,N)
def proc(n):
    if n=='asphalt':
        g=S(.4,.9,G(R.random((N,N)),1.1,mode='wrap')*4-1.5);cr=S(.965,.995,ridge(5,8,5));f=fbm(5,1);h=.45+g*.3+(f-.5)*.4-cr*.4;return mix([44,45,50],[108,106,104],np.clip(g*.55+(f-.4)*.6,0,1))*(1-.6*cr[...,None]),h
    if n=='block':
        m,t,d=blocks(4,3,.022,4,.35);e=fbm(8,3);p=S(.62,.8,fbm(24,9,5));st=fbm(6,12,5);h=m*(.62+t*.3+(e-.5)*.35-p*.25);c=mix([150,104,60],[232,186,118],np.clip(e*.8+t*.6-.1,0,1));c=c*(.88+.24*st[...,None])*(1-.35*p[...,None])*(.9+.2*fbm(96,31,3)[...,None]);return c*(.38+.62*m[...,None]),h
    if n=='brick':
        m,t,d=blocks(16,6,.10,5,1);e=fbm(16,2);c=mix([96,40,32],[168,82,58],np.clip(t*.8+e*.5-.2,0,1));h=m*(.6+t*.2+(e-.5)*.4);return c*m[...,None]+np.array([128,118,108])*(.6+.4*e[...,None])*(1-m[...,None]),h
    if n=='wood':
        k=6;i=(x*k).astype(int);t=np.random.default_rng(1).random(k)[i];g=fbm(64,6,4,.05);w=ridge(12,9,4,.12);e=np.minimum(x*k%1,1-x*k%1);m=S(.008,.03,e);return mix([92,54,28],[196,134,78],np.clip(g*.7+t*.45-.1,0,1))*(.75+.3*w[...,None])*(.25+.75*m[...,None]),m*(.55+.35*g+t*.1)
    if n=='snow':
        f=fbm(4,3,6);w=np.sin((y*14+fbm(4,8,4)*3)*2*np.pi)*.5+.5;h=f*.9+w*.05+grain(.02,1);sp=(R.random((N,N))>.9975);c=mix([206,218,240],[252,253,255],np.clip(h*1.5-.3,0,1));return c+sp[...,None]*60,h
    if n=='grass':
        g=fbm(128,3,3,.35);f=fbm(6,8);h=g*.8+.2*f;return mix([28,58,18],[126,168,58],np.clip(g*1.3-.25+(f-.5)*.7,0,1)),h
    if n=='marble':
        wv=fbm(4,2,6);v=S(.955,.998,1-np.abs(np.sin((x*2+y+wv*2.2)*np.pi*2))*.9)+.7*S(.97,.999,ridge(4,21,6));f=fbm(5,30);c=mix([226,224,222],[250,248,244],f);return c*(1-v[...,None].clip(0,1))+np.array([176,132,66])*v[...,None].clip(0,1),.6+0*x-v*.05
    if n=='dirt':
        f=fbm(6,4);p,t=peb(2600,.004,.013,5);q,t2=peb(5000,.002,.006,8);h=f*.35+np.maximum(p,q*.6)*.6+grain(.03,1);c=mix([118,88,62],[176,140,104],np.clip(f*1.3-.2,0,1));k=S(.05,.35,p)[...,None];c=c*(1-k)+mix([120,108,98],[214,200,182],t)*k*(.6+.5*p[...,None]);k=S(.05,.3,q)[...,None]*(1-k);return c*(1-k)+mix([104,86,70],[190,166,138],t2)*k*(.7+.4*q[...,None]),h
    if n=='concrete':
        f=fbm(4,5);s=fbm(24,7,4,.08);e=np.minimum(np.minimum(x*2%1,1-x*2%1),np.minimum(y*2%1,1-y*2%1));m=S(.0,.008,e);p=S(.70,.76,fbm(64,17,2));return mix([112,114,116],[178,178,174],np.clip(f*.7+s*.5-.1,0,1))*(.6+.4*m[...,None])*(1-.4*p[...,None]),.5*m+f*.3-p*.3+.2
    if n=='cliff':
        a=fbm(5,6,6,3);r=ridge(6,9,6);h=a*.5+r*.5;return mix([70,58,50],[176,152,128],np.clip(h*1.5-.35,0,1)),h
    if n=='tower':
        i=(x*12).astype(int);j=(y*20).astype(int);r=np.random.default_rng(6);t=r.random((20,12))[j,i];fr=np.minimum(np.minimum(x*12%1,1-x*12%1)*1.0,np.minimum(y*20%1,1-y*20%1)*.7);m=S(.07,.11,fr);lit=t>.52;c=np.where(lit[...,None],np.where((t>.9)[...,None],[170,210,255],[255,206,128])*(.55+.5*fbm(48,3,3)[...,None]),[24,34,54]);return c*m[...,None]+np.array([30,32,40])*(1-m[...,None]),1-m*.6
    if n=='plaster':
        f=fbm(5,5);cr=S(.975,.998,ridge(4,23,6));p=S(.70,.72,fbm(6,40,6));c=mix([44,104,112],[86,152,152],f);c=c*(1-p[...,None])+np.array([188,180,164])*p[...,None];return c*(1-.5*cr[...,None]),.6+f*.2-cr*.3-p*.3
def tile(a):  # hide the seam: cross-fade with a half-shifted copy near the borders
    b=np.roll(a,(N//2,N//2),(0,1));e=np.minimum(np.minimum(x,1-x),np.minimum(y,1-y));w=S(.02,.14,e)[...,None];return a*w+b*(1-w)
for n in 'asphalt block brick wood snow grass marble dirt concrete cliff tower plaster'.split():
    p=f'raw/{n}.png'
    if os.path.exists(p):
        a=np.asarray(Image.open(p).convert('RGB').resize((N,N),Image.LANCZOS)).astype(float);a=tile(a);l=a.mean(2);l=l-G(l,90,mode='wrap');h=G(l,.8,mode='wrap')*.6+G(l,5,mode='wrap')*.4;h=np.clip(.5+h/(l.std()*5),0,1);c=a-G(a.mean(2),160,mode='wrap')[...,None]*.6+a.mean()*.6
    else:c,h=proc(n);c=c+grain(4)[...,None]
    Image.fromarray(np.clip(c,0,255).astype('uint8')).save(f'tx/{n}.jpg',quality=93);Image.fromarray(np.clip(h*255,0,255).astype('uint8')).save(f'tx/{n}_h.png')
ims=[Image.open(f'tx/{n}.jpg').resize((300,300)) for n in 'asphalt block brick wood snow grass marble dirt concrete cliff tower plaster'.split()]
s=Image.new('RGB',(1800,600));[s.paste(i,(k%6*300,k//6*300)) for k,i in enumerate(ims)];s.save('tx.jpg')
