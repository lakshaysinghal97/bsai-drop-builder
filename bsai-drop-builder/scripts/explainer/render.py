"""Usage: python3 render.py storyboard.html   -> explainer.mp4 (needs a.wav and T.json beside it; about a minute for 75 s of video)
The storyboard page (1080x1920) must define setT(times) and render(t); storyboard.example.js shows how one is made."""
import sys,json,subprocess,pathlib
from playwright.sync_api import sync_playwright as P
T=json.load(open('T.json'));F=30;N=2;H=pathlib.Path(sys.argv[1]).resolve()
if len(sys.argv)==2:
    ps=[subprocess.Popen([sys.executable,__file__,sys.argv[1],str(k)]) for k in range(N)]
    assert not any([p.wait() for p in ps])
    open('l.txt','w').write(''.join(f'file p{k}.mp4\n' for k in range(N)))
    subprocess.run('ffmpeg -y -loglevel error -f concat -i l.txt -i a.wav -c:v copy -c:a aac -b:a 96k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -movflags +faststart explainer.mp4',shell=True,check=True)
    subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,duration','-of','csv','explainer.mp4']);sys.exit()
k=int(sys.argv[2]);tot=round(T[-1]*F);a,z=tot*k//N,tot*(k+1)//N
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920},device_scale_factor=2/3);g.goto(H.as_uri());g.evaluate('T=>setT(T)',T);g.wait_for_timeout(500)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(F),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p',f'p{k}.mp4'],stdin=subprocess.PIPE)
    for f in range(a,z): g.evaluate('t=>render(t)',f/F);ff.stdin.write(g.screenshot(type='jpeg',quality=88))
    ff.stdin.close();sys.exit(ff.wait())
