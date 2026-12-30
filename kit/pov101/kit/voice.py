import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
# (id, text, silence before, silence after)
L=[("hook","This is your life... as a faceless AI creator.",.15,.1),
("hook2","Six levels. Almost nobody makes it to the top.",.1,.35),
("l1","Level one. The Beginner.",1.5,.15),
("bed","It's three A.M. You post your first video. It gets two views.",.05,.3),
("bed2","Both of them... are you.",.05,.75),
("l2","Level two. The Grinder.",2.45,.15),
("street","Now you post every single day. In the rain. At the bus stop.",.05,.2),
("street2","You finally get a comment. It says... first.",.1,.8),
("l3","Level three. The Lucky One.",2.45,.15),
("viral","One video about a toaster hits ten million views. You're rich!",.05,.25),
("viral2","You check your payout. Four dollars.",.1,.85),
("l4","Level four. The Machine.",2.45,.15),
("snow","Five channels. Forty videos a week. It's snowing. You didn't notice.",.05,.2),
("snow2","You haven't been outside since March.",.05,.6),
("l5","Level five. The Boss.",2.45,.15),
("car","The car. The lake house. The money is real now.",.05,.25),
("car2","Your grandma asks what you do. You say... computers.",.1,.75),
("l6","Level six. The Legend.",2.45,.15),
("top","A billion views. The most famous person on Earth.",.05,.3),
("top2","So you walk into your own award show... and the guard says, who are you?",.1,.9),
("fall","Then, overnight... the algorithm changes.",.35,1.2),
("end","Level one. Two views.",1.7,1.75)]
SAY={"emus":"eemyooz","emu":"eemyoo"}
k=Kokoro('dl/kokoro-v1.0.onnx','dl/voices-v1.0.bin');sr=24000;out=[];t=0;S=[]
for id,tx,pre,gap in L:
    s0=t;out.append(np.zeros(int(pre*sr)));t+=int(pre*sr)/sr
    P=re.findall(r'[^.?!,]+(?:\.\.\.|[.?!,]+)',tx);W=[]
    for j,p in enumerate(P):
        p=p.strip();sp=re.sub(r'\bemus?\b',lambda m:SAY[m[0].lower()],p,flags=re.I)
        a,_=k.create(sp,voice='am_michael',speed=1.17,lang='en-us')
        i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-300):i[-1]+900]
        d=len(a)/sr;ws=p.split();c=[len(re.sub(r'\W','',w))+1.5 for w in ws];q=np.cumsum([0]+c)/sum(c)
        W+=[[w,round(t+q[n]*d,3),round(t+q[n+1]*d,3)] for n,w in enumerate(ws)]
        g=gap if j==len(P)-1 else (.5 if p.endswith('...') else .1 if p.endswith(',') else .28)
        z=np.zeros(int(g*sr));out+=[a,z];t+=d+len(z)/sr
    S.append(dict(id=id,t0=round(s0,3),t1=round(t,3),words=W))
x=np.concatenate(out);x=x/np.abs(x).max()*.9;sf.write('voice.wav',x,sr);json.dump(S,open('timing.json','w'))
for s in S:print(s['id'],round(s['t0'],1),round(s['t1']-s['t0'],1),' '.join(f"{i}{w[0]}@{w[1]-s['t0']:.1f}" for i,w in enumerate(s['words'])))
