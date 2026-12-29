"""hear.py <folder with n*.wav | file.mp4> ...   prints what a listener hears. Compare every word with the script.
Needs sherpa-onnx and its whisper base.en model in this folder (setup in scripts/explainer/voice.py)."""
import sherpa_onnx as s,numpy as np,subprocess,sys,glob,os
a='sherpa-onnx-whisper-base.en/base.en-';r=s.OfflineRecognizer.from_whisper(encoder=a+'encoder.int8.onnx',decoder=a+'decoder.int8.onnx',tokens=a+'tokens.txt',num_threads=2)
for p in sys.argv[1:]:
    fs=[f'{p}/n{k}.wav' for k in range(len(glob.glob(p+'/n*.wav')))] if os.path.isdir(p) else [p]
    for f in fs:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);o=[]
        for j in range(0,len(x),16000*25): q=r.create_stream();q.accept_waveform(16000,x[j:j+16000*25]);r.decode_stream(q);o.append(q.result.text.strip())
        print(os.path.basename(f),round(len(x)/16000,1),'s |',' '.join(o))
