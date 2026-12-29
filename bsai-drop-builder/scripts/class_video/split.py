"""split.py joined.mp3 outdir count [t0 t1]   splits a joined narration at its count-1 longest silences.
Always run hear.py afterwards: a first word that starts softly gets clipped if the cut is late."""
import subprocess,sys,soundfile as sf,os,numpy as np
src,o,N=sys.argv[1],sys.argv[2],int(sys.argv[3]);os.makedirs(o,exist_ok=True)
cut=['-ss',sys.argv[4],'-to',sys.argv[5]] if len(sys.argv)>4 else []
subprocess.run(['ffmpeg','-v','error','-y',*cut,'-i',src,'-ac','1','-ar','44100','j.wav'],check=True)
a,sr=sf.read('j.wav',dtype='float32');h=441;e=np.array([abs(a[i:i+h]).max() for i in range(0,len(a)-h,h)])
e=np.where(e>.02)[0];e=[i for k,i in enumerate(e) if (k and i-e[k-1]<12) or (k+1<len(e) and e[k+1]-i<12)]
g=sorted(range(1,len(e)),key=lambda k:e[k-1]-e[k])[:N-1];g=sorted(g);print('gaps s',[round((e[k]-e[k-1])/100,2) for k in g],'next longest',round(sorted([e[k]-e[k-1] for k in range(1,len(e)) if k not in g])[-1]/100,2))
b=[0]+g+[len(e)]
for k in range(N): p,q=e[b[k]],e[b[k+1]-1];sf.write(f'{o}/n{k}.wav',a[max(0,p*h-3500):(q+1)*h+6000],sr)
