"""Turns class footage into a clean demo: big screen on top, mascot + caption strip below, narration instead of the trainer.
python3 demo_video.py shots.py <level> <voice folder> <out.mp4>
shots.py defines (see shots.example.py):
  CROP = (width, height, lowest_y)   part of the source frame to use; lowest_y keeps the dock or taskbar out of view
  LV   = {level: [shot, ...]}        shot = (src, t0, t1, camera, said, rings[, cues])
           camera = [(u, x, y, w), ...]  u runs 0..1 through the shot; x, y, w is the visible area in source pixels
           rings  = [(t0, t1, x, y, r)]  circle a click between two source times
           cues   = [(u, text)]          only for a shot that plays the source's own sound (said=None)
  STEP = {level: ('Step 1 of 7', number of opening shots that show it)}
Voice folder: n0.wav, n1.wav, ... one per narrated shot, in order. The narration sets each shot's length; footage is sped up or slowed to fit."""
import cv2,numpy as np,soundfile as sf,subprocess,sys,html,re,importlib.util,pathlib
sys.path[:0]=[str(pathlib.Path(__file__).resolve().parents[2]/'engine'),'engine']
from mascot import MASCOT_SVG as M
_s=importlib.util.spec_from_file_location('shots',sys.argv.pop(1));_m=importlib.util.module_from_spec(_s);_s.loader.exec_module(_m)
_L=int(sys.argv[1]);SH=_m.LV[_L];STEP=getattr(_m,'STEP',{}).get(_L);CW,CHH,YMAX=_m.CROP;VO=sys.argv[2]
from playwright.sync_api import sync_playwright as P
W,H,F=1080,1350,30;X,Yy,SW,SHh=14,14,1052,1096
T=[0];A=[]
ni=-1;SRC=[]
def squeeze(a):  # shorten long pauses inside a line
    h=int(SR*.01);e=[abs(a[i:i+h]).max()>.012 for i in range(0,len(a)-h,h)];out=[];q=0
    for i,v in enumerate(e):
        q=0 if v else q+1
        if q<=45: out.append(a[i*h:(i+1)*h])
    return np.concatenate(out)
for k in range(len(SH)):
    pl=SH[k][6] if len(SH[k])>6 else None
    if pl:
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(SH[k][1]),'-to',str(SH[k][2]),'-i',SH[k][0],'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
        a=np.frombuffer(raw,np.float32).copy();a[-int(SR*.15):]*=np.linspace(1,0,int(SR*.15));A.append(a/abs(a).max()*.85);T.append(T[-1]+.3+len(a)/SR+.3);continue
    ni+=1;a,SR=sf.read(f'{VO}/n{ni}.wav',dtype='float32');a=a if a.ndim==1 else a.mean(1);i=np.where(abs(a)>.012)[0];a=squeeze(a[max(0,i[0]-400):i[-1]+2600]);A.append(a/abs(a).max()*.85)
    T.append(T[-1]+.3+len(a)/SR+.5+(1.0 if k in(0,len(SH)-1) else 0))
wav=np.zeros(int(T[-1]*SR)+9,np.float32)
for k,a in enumerate(A): s=int((T[k]+.3)*SR);wav[s:s+len(a)]+=a
sf.write(sys.argv[3]+'.wav',wav,SR);print('length',round(T[-1],1))
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:Inter,"DejaVu Sans",sans-serif;background:linear-gradient(160deg,#5b57f0,#2f25ad)}
.bub{position:absolute;left:226px;right:14px;top:1128px;height:206px;background:#fff;border-radius:32px;padding:14px 32px;color:#17181c;font-weight:700;font-size:50px;line-height:1.22;display:flex;align-items:center}.bub:before{content:"";position:absolute;left:-20px;top:50%;margin-top:-18px;border:18px solid transparent;border-right-color:#fff;border-left:0}'''
def cues(s):
    p=re.findall(r'[^.!?]+[.!?]+',s);out=[]
    for x in p:
        x=x.strip()
        if out and len(out[-1])+len(x)<44: out[-1]+=' '+x
        else: out.append(x)
    n=sum(map(len,out));c=0;r=[]
    for x in out: r.append((c/n,x));c+=len(x)
    return r
mouth='<path d="M36.8 52 Q40 55.4 43.2 52" stroke="#15171a" stroke-width="1.9" fill="none" stroke-linecap="round"/>';assert mouth in M
V={'c':M,'m':M.replace(mouth,'<ellipse cx="40" cy="53" rx="2.8" ry="1.9" fill="#15171a"/>'),'o':M.replace(mouth,'<ellipse cx="40" cy="53.3" rx="3.6" ry="3.5" fill="#15171a"/><ellipse cx="40" cy="55" rx="2.1" ry="1.3" fill="#ff7d9c"/>')}
for k in list(V): V[k+'b']=V[k].replace('<g class="mz-eyes">','<g transform="translate(0 41) scale(1 .1)">')
bg={};MS={}
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H})
    for k,s in enumerate(SH):
        bg[k]=[]
        for u,x in (s[6] if len(s)>6 and s[6] else cues(s[4])):
            g.set_content(f'<style>{CSS}</style><div class="bub"><span>{html.escape(x)}</span></div>')
            if g.evaluate("(()=>{let e=document.querySelector('.bub');return e.scrollHeight>e.clientHeight+1})()"): print('OVERFLOW',x)
            g.screenshot(path='t.png');bg[k].append((u,cv2.imread('t.png')))
    if STEP:
        n=int(STEP[0].split()[1]);seg=''.join(f'<i style="width:44px;height:14px;border-radius:7px;background:{"#ffd84a" if i<n else "#ffffff40"}"></i>' for i in range(int(STEP[0].split()[3])))
        g=b.new_page(viewport={'width':1080,'height':190});g.set_content(f'<body style="margin:0;background:transparent"><div style="position:absolute;left:44px;top:44px;background:#17181cf2;border-radius:28px;padding:20px 30px 22px;color:#fff;font:800 42px Inter">{STEP[0]}<div style="display:flex;gap:8px;margin-top:14px">{seg}</div></div>');g.screenshot(path='t.png',omit_background=True);PILL=cv2.imread('t.png',-1)
    g=b.new_page(viewport={'width':206,'height':232})
    for k,v in V.items():
        g.set_content('<body style="margin:0;background:transparent">'+v.replace('<svg ','<svg style="position:absolute;left:8px;top:22px;width:188px;overflow:visible" ',1));g.screenshot(path='t.png',omit_background=True);MS[k]=cv2.imread('t.png',-1)
def mask(w,h,r=32):
    m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1)
    for x,y in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    return m[...,None].astype(np.float32)/255
MK=mask(SW,SHh)
def cam(c,u):
    for a,b in zip(c,c[1:]):
        if u<=b[0]: e=(u-a[0])/max(1e-6,b[0]-a[0]);e=e*e*(3-2*e);return [a[q]+(b[q]-a[q])*e for q in(1,2,3)]
    return c[-1][1:]
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',sys.argv[3]+'.wav','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-movflags','+faststart',sys.argv[3]],stdin=subprocess.PIPE)
blank={};n=0;FB=CHH*CW*3
for k,sh in enumerate(SH):
    src,t0,t1,c,said,rings=sh[:6];pl=len(sh)>6 and sh[6]
    nf=round(T[k+1]*F)-round(T[k]*F);want=max(2,round((t1-t0)*F)) if pl else max(2,nf-10);d=T[k+1]-T[k];sp=len(A[k])/SR
    rd=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-i',src,'-an','-vf',f'fps={want/(t1-t0):.5f},crop={CW}:{CHH}:0:0','-frames:v',str(want),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);im=None
    lead=9 if pl else 0
    for f in range(nf):
        v=min(1,max(0,f-lead)/max(1,want-1))
        buf=rd.stdout.read(FB) if f==0 or lead<f<want+lead else b''
        if len(buf)==FB: ni_=np.frombuffer(buf,np.uint8).reshape(CHH,CW,3)
        if len(buf)==FB:  # a page that is still loading is blank: keep the last real picture instead
            if im is None or ni_[len(ni_)//5:len(ni_)*3//4:8,::8].std()>3: im=ni_
            elif not blank.get(k): blank[k]=1;print('shot',k,'skips a blank, loading page around',round(t0+max(0,f-lead)/max(1,want-1)*(t1-t0),1),'s: check no ring starts before the page is there')
        cx,cy,cw=cam(c,v);cy=max(0,min(cy,YMAX-cw*SHh/SW));sc=SW/cw;tl=(f/F-.3)/sp
        out=[b for u,b in bg[k] if u<=max(0,tl)][-1].copy()
        scr=cv2.warpAffine(im,np.float32([[sc,0,-cx*sc],[0,sc,-cy*sc]]),(SW,SHh),flags=cv2.INTER_CUBIC,borderValue=(255,255,255))
        tt=t0+v*(t1-t0)
        for a0,a1,rx,ry,rr in rings:
            if a0<=tt<=a1: cv2.circle(scr,(int((rx-cx)*sc),int((ry-cy)*sc)),int(rr*sc*(1+.1*np.sin(f/F*7))),(40,90,255),9,cv2.LINE_AA)
        roi=out[Yy:Yy+SHh,X:X+SW];roi[:]=(scr*MK+roi*(1-MK)).astype(np.uint8)
        if STEP and k<STEP[1]:
            q=min(1,(f+n)/9 if k==0 else 1)*(min(1,(nf-f)/8) if k==STEP[1]-1 else 1);al=PILL[:,:,3:].astype(np.float32)/255*q;r=out[:190];r[:]=(PILL[:,:,:3]*al+r*(1-al)).astype(np.uint8)
        tm=n/F;i=int(tm*SR);w_=int(SR*.02);amp=abs(wav[max(0,i-w_):i+w_]).mean() if i<len(wav) else 0
        if pl: amp=0
        key='o' if amp>.12 else 'm' if amp>.035 else 'c';key+='b' if tm%3.7<.13 else ''
        m=MS[key];my=1118+int(-7*abs(np.sin(tm*3.1)));al=m[:,:,3:].astype(np.float32)/255
        r=out[my:my+232,10:216];q=min(232,H-my);r[:]=(m[:q,:,:3]*al[:q]+r*(1-al[:q])).astype(np.uint8)
        ff.stdin.write(cv2.cvtColor(out,cv2.COLOR_BGR2RGB).tobytes());n+=1
    rd.stdout.close();rd.wait()
open(sys.argv[3]+'.T','w').write(' '.join(map(str,T)));ff.stdin.close();ff.wait();print(n)
