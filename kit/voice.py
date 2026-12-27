# usage: python3 voice.py NAME  - makes f_NAME/ and records parts/NAME.lines.json as f_NAME/n0.wav...
# each line is [caption text, spoken text or null]; the spoken text writes numbers out and respells hard names
import sys,os,json,re,shutil,numpy as np,onnxruntime as ort,soundfile as sf
from piper.phonemize_espeak import EspeakPhonemizer
os.chdir(os.path.dirname(os.path.abspath(__file__))); n=sys.argv[1]; d=f'f_{n}'
os.makedirs(d+'/out',exist_ok=True); shutil.copytree('engine',d+'/engine',dirs_exist_ok=True)
for f in ('index.html','package.json'): shutil.copy('base/'+f,d)
L=json.load(open(f'parts/{n}.lines.json')); m='voice/kokoro-en-v0_19/'; tok={}
for l in open(m+'tokens.txt',encoding='utf-8'): c,i=l.rstrip('\n').rsplit(' ',1); tok[c or ' ']=int(i)
s=ort.InferenceSession(m+'model.onnx'); k=[x.name for x in s.get_inputs()]; v=np.fromfile(m+'voices.bin',np.float32).reshape(11,-1,256); ph=EspeakPhonemizer(); out=[]
for i,(cap,say) in enumerate(L):
    ids=[tok[c] for p in ph.phonemize('en-us',say or cap) for c in p+[' '] if c in tok]
    a=s.run(None,{k[0]:np.array([[0,*ids,0]],np.int64),k[1]:v[5][len(ids)][None],k[2]:np.array([1.0],np.float32)})[0].squeeze()
    if n[0]=='L': k0=np.flatnonzero(np.abs(a)>0.012); a=a[max(0,k0[0]-1200):k0[-1]+2400]  # long videos: no dead air at the ends of a line
    sf.write(f'{d}/n{i}.wav',a,24000,subtype='PCM_16'); out.append([cap,round(len(a)/24000,2)])
json.dump(out,open(d+'/lines.json','w')); print(n,'speech seconds:',round(sum(x[1] for x in out),1),[x[1] for x in out])
