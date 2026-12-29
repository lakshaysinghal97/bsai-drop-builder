"""Offline narration for an explainer, with a check that every word is spoken.
Setup (GitHub is reachable from the workspace; Higgsfield/cloudfront is not):
  pip install sherpa-onnx soundfile --break-system-packages
  B=https://github.com/k2-fsa/sherpa-onnx/releases/download
  curl -sSL $B/tts-models/kokoro-int8-multi-lang-v1_0.tar.bz2 | tar xj
  curl -sSL $B/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj
Usage (in the folder holding both models): python3 voice.py lines.json      # lines.json = ["line 1", ...]
Writes n0.wav, n1.wav, ... then prints what a transcriber hears. Compare every line.
The model SILENTLY SKIPS words missing from its dictionary: it only logs "OOV word skipped".
Any such log = add the word to EXTRA (phonemes as in lexicon-us-en.txt) and run again."""
import sherpa_onnx as s,soundfile as sf,json,sys,pathlib
EXTRA={"copies":"k ˈ ɑ p i z","makes":"m ˈ A k s","voiceover":"v ˈ Y s ˌ O v ə ɹ","that's":"ð ˈ æ t s","videos":"v ˈ ɪ d i ˌ O z","becomes":"b ə k ˈ ʌ m z"}
d='kokoro-int8-multi-lang-v1_0/';lx=pathlib.Path(d+'lexicon-us-en.txt');have={l.split(' ',1)[0] for l in lx.read_text().splitlines()}
with lx.open('a') as f:
    for w,p in EXTRA.items():
        if w not in have: f.write(f'{w} {p}\n')
t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=s.OfflineTtsKokoroModelConfig(model=d+'model.int8.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=str(lx)),num_threads=2)))
a='sherpa-onnx-whisper-base.en/base.en-';r=s.OfflineRecognizer.from_whisper(encoder=a+'encoder.int8.onnx',decoder=a+'decoder.int8.onnx',tokens=a+'tokens.txt',num_threads=2)
for k,x in enumerate(json.load(open(sys.argv[1]))):
    g=t.generate(x,sid=16,speed=.98);sf.write(f'n{k}.wav',g.samples,g.sample_rate)   # sid 16 = am_michael
    q=r.create_stream();q.accept_waveform(g.sample_rate,g.samples);r.decode_stream(q);print(k,'WROTE',x,'\n   HEARD',q.result.text.strip())
