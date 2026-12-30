import sherpa_onnx as s,soundfile as sf,glob,sys
A=glob.glob('dl/asr/*/')[0]
r=s.OfflineRecognizer.from_whisper(encoder=A+'base.en-encoder.int8.onnx',decoder=A+'base.en-decoder.int8.onnx',tokens=A+'base.en-tokens.txt',num_threads=2)
x,sr=sf.read(sys.argv[1],dtype='float32');x=x if x.ndim==1 else x.mean(1)
for i in range(0,len(x),25*sr):
    t=r.create_stream();t.accept_waveform(sr,x[i:i+25*sr]);r.decode_stream(t);print(i//sr,t.result.text)
