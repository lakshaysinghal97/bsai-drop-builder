"""The zip for the tech team. Usage: python3 scripts/lms_zip.py <week folder> "Drops for LMS.zip"
Day files on top, videos in videos/<day>/, no index.html. Changes only the copies inside the zip, and stops if a video is missing or unused."""
import re,sys,zipfile,pathlib
D=pathlib.Path(sys.argv[1]);out=sys.argv[2];T=pathlib.Path(out).stem;used={}
pages=[D/f'{d}.html' for d in 'monday tuesday wednesday thursday friday saturday sunday'.split() if (D/f'{d}.html').exists()]
if not pages: sys.exit('no day files found')
with zipfile.ZipFile(out,'w',zipfile.ZIP_STORED) as z:
    for p in pages:
        s=p.read_text();v=sorted(set(re.findall(r'src="([^"/]+\.mp4)"',s)))
        for x in v:
            if not (D/x).exists(): sys.exit(f'{p.name}: {x} is missing')
            if x in used: sys.exit(f'{x} is used by {used[x]} and {p.name}')
            used[x]=p.name;z.write(D/x,f'{T}/videos/{p.stem}/{x}')
        s,n=re.subn(r'src="([^"/]+\.mp4)"',rf'src="videos/{p.stem}/\1"',s)
        if n!=len(re.findall(r'\.mp4',s)): sys.exit(f'{p.name}: a video path was not changed')
        z.writestr(f'{T}/{p.name}',s);print(p.name,len(v),'videos')
left=sorted(x.name for x in D.glob('*.mp4') if x.name not in used)
print('not used by any page:',', '.join(left)) if left else None
print('ok',out,len(pages),'pages',len(used),'videos')
