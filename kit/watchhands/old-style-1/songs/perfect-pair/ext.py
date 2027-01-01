import subprocess,numpy as np,sys
from scipy.signal import find_peaks
F=sys.argv[1]; p=subprocess.Popen(['ffmpeg','-v','error','-i',F,'-vf','crop=1080:1100:0:0,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
R=[560,700,840]; rows=[];med=[];hit=[]
while True:
    b=p.stdout.read(1080*1100)
    if len(b)<1080*1100: break
    f=np.frombuffer(b,np.uint8).reshape(1100,1080)
    rows.append(f[R]); med.append(np.median(f[:900],axis=0)); hit.append(np.argmax(f[950:1100].mean(1))+950)
np.savez('rows.npz',rows=np.array(rows),med=np.array(med,np.float32),hit=np.array(hit)); print(len(rows))
