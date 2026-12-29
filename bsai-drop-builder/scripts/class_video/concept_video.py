"""Concept videos for the weekend opener and weekdays: one picture that builds up, a counter, words landing as they are spoken.
python3 concept_video.py storyboard.html <n> voice.wav out.mp4          full video
python3 concept_video.py storyboard.html <n> voice.wav stills 1 5 9.5   contact sheet of those narration times
storyboard.html defines V[n]() (see concept.example.html). It sets CH (headline words with start and end times) and
META = {lead, tail, intro:[clip.mp4, from, to], pops:[...], dings:[...]}; all times are narration times.
NOVOICE=1 in front mutes the timing voice while the real one isn't ready: say so in the reply."""
import sys,subprocess,pathlib,os,numpy as np,soundfile as sf
sys.path[:0]=[str(pathlib.Path(__file__).resolve().parents[2]/'engine'),'engine']
from mascot import MASCOT_SVG as M
from playwright.sync_api import sync_playwright as P
SB,N,VW,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4];F=30;SR=44100
def rd(src,*cut): return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*(['-ss',str(cut[0]),'-to',str(cut[1])] if cut else []),'-i',src,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def page(p):
    g=p.chromium.launch(args=['--allow-file-access-from-files']).new_page(viewport={'width':1080,'height':1350});g.goto(pathlib.Path(SB).resolve().as_uri())
    m='<path d="M36.8 52 Q40 55.4 43.2 52" stroke="#15171a" stroke-width="1.9" fill="none" stroke-linecap="round"/>';assert m in M
    V={'c':M,'m':M.replace(m,'<ellipse cx="40" cy="53" rx="2.8" ry="1.9" fill="#15171a"/>'),'o':M.replace(m,'<ellipse cx="40" cy="53.3" rx="3.6" ry="3.5" fill="#15171a"/><ellipse cx="40" cy="55" rx="2.1" ry="1.3" fill="#ff7d9c"/>')}
    g.evaluate('([v,n])=>{window.MV=v;V[n]()}',[{k:x.replace('<svg ','<svg style="width:100%;overflow:visible" ',1) for k,x in V.items()},N])
    g.evaluate("Promise.all([...document.images,...FA,...FB].map(i=>i.decode().catch(()=>0))).then(()=>document.fonts.ready).then(()=>1)");return g
with P() as p: X=page(p).evaluate('()=>META')
LD=X.get('lead',.4);v=rd(VW);v/=abs(v).max()/.85;tot=LD+len(v)/SR+X.get('tail',1.6);a=np.zeros(int(tot*SR)+9,np.float32);q=int(LD*SR);a[q:q+len(v)]+=v[:len(a)-q];A=a.copy()
if os.environ.get('NOVOICE'): a[:]=0  # layout preview: mouth and pops stay, the timing voice is never heard
def add(t,s): i=int((LD+t)*SR);a[i:i+len(s)]+=s[:max(0,len(a)-i)]
if X.get('intro') and os.path.exists(X['intro'][0]): c=rd(*X['intro']);c[-3000:]*=np.linspace(1,0,3000);a[:len(c)]+=c/abs(c).max()*.75
elif X.get('intro'): print('intro clip missing:',X['intro'][0])
x=np.arange(int(.09*SR))/SR;POP=(np.sin(2*np.pi*(520*x+832*x*x))*np.exp(-x*34)*.10).astype(np.float32);x=np.arange(int(.5*SR))/SR;DING=((np.sin(2*np.pi*988*x)+.6*np.sin(2*np.pi*1480*x))*np.exp(-x*8)*.07).astype(np.float32)
for t in X.get('pops',[]): add(t,POP)
for t in X.get('dings',[]): add(t,DING)
def amp(t): i=int(t*SR);w=int(.02*SR);y=A[max(0,i-w):i+w];return float(abs(y).mean()) if len(y) else 0
draw=lambda g,t:g.evaluate('([t,a])=>render(t,a)',[t-LD,amp(t)])
if out=='stills':
    import cv2
    with P() as p:
        g=page(p);im=[]
        for t in map(float,sys.argv[5:]): draw(g,t+LD);im.append(cv2.resize(cv2.imdecode(np.frombuffer(g.screenshot(type='jpeg'),np.uint8),1),(324,405),interpolation=cv2.INTER_AREA));cv2.putText(im[-1],f'{t}',(4,398),0,.6,(0,0,255),2)
        while len(im)%6: im.append(im[0]*0)
        cv2.imwrite(f'stills{N}.jpg',np.vstack([np.hstack(im[i:i+6]) for i in range(0,len(im),6)]));print(f'stills{N}.jpg');sys.exit()
nf=round(tot*F)
if len(sys.argv)>5:
    k=int(sys.argv[5])
    with P() as p:
        g=page(p);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(F),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'part{N}{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(nf*k//2,nf*(k+1)//2): draw(g,f/F);ff.stdin.write(g.screenshot(type='jpeg',quality=90))
        ff.stdin.close();sys.exit(ff.wait())
sf.write(f'mix{N}.wav',a,SR);ps=[subprocess.Popen([sys.executable,__file__,SB,str(N),VW,out,str(k)]) for k in(0,1)];assert not any([p.wait() for p in ps])
open(f'parts{N}.txt','w').write(f'file part{N}0.mp4\nfile part{N}1.mp4\n')
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'parts{N}.txt','-i',f'mix{N}.wav','-c:v','copy','-c:a','aac','-b:a','128k','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-movflags','+faststart',out],check=True);print(out,round(tot,1),'s')
