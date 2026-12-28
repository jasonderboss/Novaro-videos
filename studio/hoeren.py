"""Schreibt zur Kontrolle auf, was eine Spracherkennung aus der Stimme versteht."""
import sys,os,json,sherpa_onnx as so,soundfile as sf
d=os.environ.get('NOVARO_WORK','/tmp/nv')+'/asr/sherpa-onnx-whisper-base/base-';o=sys.argv[1]
sys.stderr.flush();os.dup2(os.open(os.devnull,os.O_WRONLY),2)
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='de',num_threads=4)
y,sr=sf.read(o+'/vo.wav',dtype='float32')
for i,s in enumerate(json.load(open(o+'/tl.json'))['scenes']):
  st=r.create_stream();st.accept_waveform(sr,y[int(s['start']*sr):int(s['end']*sr)]);r.decode_stream(st);print(i,st.result.text.strip())
