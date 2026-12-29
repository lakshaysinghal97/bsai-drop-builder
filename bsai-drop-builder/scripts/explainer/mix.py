"""Usage: python3 mix.py <folder with n*.wav>  -> a.wav and T.json (scene start times, plus the end)"""
import numpy as np,soundfile as sf,json,sys,pathlib
P=pathlib.Path(sys.argv[1]);n=len(list(P.glob('n[0-9]*.wav')));SR=24000;T=[0];A=[]
for k in range(n):
    a,SR=sf.read(P/f'n{k}.wav',dtype='float32');i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-300):i[-1]+1500];A.append(a/abs(a).max()*.85)
    T.append(T[-1]+.25+len(a)/SR+.5+(1.2 if k==n-1 else 0))
m=np.zeros(int(T[-1]*SR)+9,np.float32)
for k,a in enumerate(A): s=int((T[k]+.25)*SR);m[s:s+len(a)]+=a
sf.write('a.wav',m,SR);json.dump(T,open('T.json','w'));print([round(t,1) for t in T])
