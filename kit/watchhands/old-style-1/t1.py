import skia,time,scenes as s
L=[('pool',0),('deep',0),('deep',1),('red',0),('red',1),('manga',0),('manga',1),('fest',0),('tunnel',0)]
S=skia.Surface(1080*len(L)//4+10,1290//4); c=S.getCanvas()
for i,(n,v) in enumerate(L):
  q=skia.Surface(1080,1290); a=time.time(); s.SC[n](q.getCanvas(),7.3+i,.5,.6,v); im=q.makeImageSnapshot(); print(n,v,round(time.time()-a,2)); c.drawImageRect(im,skia.Rect.MakeXYWH(i*270,0,268,322),s.CUB)
S.makeImageSnapshot().save('sc.png',skia.kPNG)
