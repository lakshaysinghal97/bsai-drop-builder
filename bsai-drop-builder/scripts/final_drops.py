"""Puts the Bunny videos and download links into copies of approved drops (references/final-drops.md).
  python3 -I scripts/final_drops.py list  IN              what each day needs: its videos in order, its download buttons
  python3 -I scripts/final_drops.py embed IN OUT links.json [--reuse]
links.json: {"videos":{"c_mon1.mp4":"<direct play link>"},"files":{"saturday/orders.xlsx":"<Google Drive share link>"}}
Matches by file name, so the order can't be mixed up. Never changes IN. Stops, writing nothing, if anything is missing, repeated or unknown.
A day with none of its links given is skipped and named. --reuse: the same Bunny video under two names is meant."""
import sys,re,json,html,pathlib
CDN='https://vz-aaf3ef7a-e4a.b-cdn.net'  # keep the same as BUNNY in lms_check.py
UUID=r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}'
VID=re.compile(r'<video\b([^>]*)>(.*?)</video\s*>',re.S|re.I);LINK=re.compile(r'<a\b[^>]*>',re.I)
def att(t,k):
    m=re.search(rf'''\s{k}\s*=\s*(?:"([^"]*)"|'([^']*)')''',t,re.I);return (m[1] if m[1] is not None else m[2]) if m else None
base=lambda p:p.split('?')[0].rsplit('/',1)[-1].lower()
def videos(s):  # (match, file name), or (match, None) if the video is already on the web
    for m in VID.finditer(s):
        src=att(m[1],'src') or att(m[2],'src') or ''
        yield m,(None if re.match(r'(https?:)?//',src) else base(src))
def files(s):  # download buttons whose file is beside the page or packed inside it
    for m in LINK.finditer(s):
        h=att(m[0],'href') or ''
        if h.startswith('data:') or (h and not re.match(r'[a-z]+:|//|#',h,re.I)): yield m,base(att(m[0],'download') or ('' if h.startswith('data:') else h))
def need(day,s):
    v=list(dict.fromkeys(n for _,n in videos(s) if n is not None));return v,list(dict.fromkeys(f'{day}/{n}' for _,n in files(s)))
def drive(u):  # a Drive share link opens a page; this form downloads the file
    if re.search(r'docs\.google\.com/(spreadsheets|document|presentation)',u): return None
    if 'drive.google.com' not in u: return u if u.startswith('https://') else None
    m=re.search(r'/file/d/([\w-]{20,})|[?&]id=([\w-]{20,})',u);return m and f'https://drive.google.com/uc?export=download&id={m[1] or m[2]}'
def video(a,vid,cover):
    b=f'{CDN}/{vid}';a=re.sub(r'''\s(?:src|preload|poster)\s*=\s*(?:"[^"]*"|'[^']*')''','',a).rstrip()
    for k in('controls','playsinline'):
        if not re.search(rf'\s{k}\b',a): a+=' '+k
    return (f'<video{a} preload="none" poster="{cover or b+"/thumbnail.jpg"}">\n'
        +''.join(f'<source src="{b}/play_{q}p.mp4" type="video/mp4" />\n' for q in(720,480,360,240))
        +f'<source src="{b}/playlist.m3u8" type="application/vnd.apple.mpegurl" />\n</video>')
mode,D=sys.argv[1],pathlib.Path(sys.argv[2])
days=[d for d in 'monday tuesday wednesday thursday friday saturday sunday'.split() if (D/f'{d}.html').exists()]
T={d:open(D/f'{d}.html',encoding='utf-8',newline='').read() for d in days}
if not days: sys.exit('no day files (monday.html to sunday.html) in '+str(D))
if mode=='list':
    for d in days:
        v,f=need(d,T[d]);w=sum(n is None for _,n in videos(T[d]))
        print(f'{d}: {len(v)} video(s):',', '.join(x or 'NO FILE NAME' for x in v) or '-','| download buttons:',', '.join(f) or '-',f'| already on the web: {w}' if w else '','| A VIDEO IS MISSING (dashed frame)' if 'class="soon"' in T[d] else '')
    sys.exit()
O=pathlib.Path(sys.argv[3]);L=json.load(open(sys.argv[4]));bad=[]
if O.resolve()==D.resolve() or D.resolve() in O.resolve().parents: sys.exit('OUT must be a separate folder: the draft is never changed')
ids,own,links={},{},{}
for n,u in L.get('videos',{}).items():
    m=re.search(rf'({UUID})/?(?:\?.*)?$',u.strip().lower());n=n.lower()
    if not m: bad.append(f'{n}: not a direct play link: {u}');continue
    if m[1] in own and '--reuse' not in sys.argv: bad.append(f'{n}: same Bunny video as {own[m[1]]}')
    own[m[1]]=n;ids[n]=m[1]
seen={}
for n,u in L.get('files',{}).items():
    x=drive(u.strip());n=n.lower()
    if not x: bad.append(f'{n}: not a link that downloads a file (a Google Sheet, Doc or Slides link opens an editor): {u}');continue
    if x in seen and base(n)!=base(seen[x]): bad.append(f'{n}: same link as {seen[x]}')
    seen[x]=n;links[n]=x
want={d:need(d,T[d]) for d in days};go=[]
for d in days:
    v,f=want[d];lack=[x or 'a video with no file name' for x in v if x not in ids]+[x for x in f if x not in links]
    if not v+f: print(f'{d}: nothing to replace, copied as it is')
    elif len(lack)==len(v+f): print(f'{d}: NOT MADE, no links given');continue
    elif lack: bad.append(f'{d}: no link for '+', '.join(lack))
    go.append(d)
extra=(set(ids)-{x for v,_ in want.values() for x in v})|(set(links)-{x for _,f in want.values() for x in f})
if extra: bad.append('given but not in any drop: '+', '.join(sorted(extra)))
if bad: sys.exit('STOPPED, nothing written:\n'+'\n'.join(bad))
O.mkdir(parents=True,exist_ok=True)
for d in go:
    s=T[d];cover={}  # the drop's own cover; "Watch the video again" has none, so it takes the first showing's
    for m,n in videos(s):
        if n and att(m[1],'poster'): cover.setdefault(n,att(m[1],'poster'))
    edits=[(m.start(),m.end(),video(m[1],ids[n],cover.get(n))) for m,n in videos(s) if n]
    for m,n in files(s):
        t=re.sub(r'''\s(?:download|target|rel)(?:\s*=\s*(?:"[^"]*"|'[^']*'))?(?=[\s>/])''','',m[0])
        edits.append((m.start(),m.end(),re.sub(r'''(\s)href\s*=\s*(?:"[^"]*"|'[^']*')''',lambda k:f'{k[1]}href="{html.escape(links[f"{d}/{n}"])}" target="_blank" rel="noopener"',t,count=1)))
    new,p='',0
    for a,b,t in sorted(edits): new+=s[p:a]+t;p=b
    new+=s[p:]
    with open(O/f'{d}.html','w',encoding='utf-8',newline='') as h: h.write(new)
    strip=lambda x:LINK.sub('',VID.sub('',x));v,f=want[d]
    print(f'{d}: videos: {", ".join(v) or "-"} | downloads: {len(f)} | rest unchanged: {strip(new)==strip(s)} | own covers: {sum(x in cover for x in v)} of {len(v)} | left behind: {", ".join(x for y in need(d,new) for x in y) or "none"}')
