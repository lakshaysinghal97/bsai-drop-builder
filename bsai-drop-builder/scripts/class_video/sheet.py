"""sheet.py out.jpg video.mp4:12,14.5,16 other.mp4:3,5 ...   contact sheet of frames with their times.
Use it to find the exact second a screen, menu or click appears, and to check a finished video line by line."""
import subprocess,sys,tempfile,os
out,n,d=sys.argv[1],0,tempfile.mkdtemp()
for a in sys.argv[2:]:
    f,ts=a.rsplit(':',1)
    for t in ts.split(','):
        n+=1;subprocess.run(['ffmpeg','-v','error','-y','-ss',t,'-i',f,'-frames:v','1','-vf',f"scale=480:-1,drawtext=text='{t}':x=6:y=6:fontsize=30:fontcolor=yellow:box=1:boxcolor=black",f'{d}/c_{n:03}.png'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{d}/c_%03d.png','-vf',f'tile=4x{-(-n//4)}:padding=4','-frames:v','1','-q:v','3',out],check=True)
