# Timing voice only, never shipped (the person rejected robotic voices). Writes w<n>.wav and t<n>.json (start, end of each line).
# Needs pip install sherpa-onnx soundfile, and the kokoro-int8-multi-lang-v1_0 model from the sherpa-onnx GitHub releases (KOKORO=folder).
# When the real voice arrives, write t<n>.json from its word timings instead; scenes.js follows by itself.
import os,sys,json,numpy as np,soundfile as sf,sherpa_onnx as s
from lines import V
d=os.environ.get('KOKORO','kokoro-int8-multi-lang-v1_0').rstrip('/')+'/'
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=d+'model.int8.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-us-en.txt'),num_threads=2)))
for n in map(int,sys.argv[1:] or V):
    o=[];T=[];p=0
    for x in V[n]:
        g=t.generate(x.replace('UGC','U G C'),sid=16,speed=.93);a=np.array(g.samples,np.float32);sr=g.sample_rate
        i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-200):i[-1]+900];T.append([round(p,2),round(p+len(a)/sr,2)]);o+=[a,np.zeros(int(.8*sr),np.float32)];p+=len(a)/sr+.8
    sf.write(f'w{n}.wav',np.concatenate(o),sr);json.dump(T,open(f't{n}.json','w'));print(n,round(p,1),T)
