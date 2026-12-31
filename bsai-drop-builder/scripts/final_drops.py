"""Puts the Bunny videos into copies of approved drops (references/final-drops.md).
  python3 -I scripts/final_drops.py list  IN              each day's videos, in order
  python3 -I scripts/final_drops.py embed IN OUT links.json [--reuse]
links.json: {"c_mon1.mp4":"<direct play link>"}
Matches by file name, so the order can't be mixed up. Never changes IN. Stops, writing nothing, if a link is missing, repeated or unknown.
A day with none of its links given is skipped and named. --reuse: the same Bunny video under two names is meant.
Download buttons are counted and left as they are: tell the person."""
import sys,re,json,pathlib
CDN='https://vz-aaf3ef7a-e4a.b-cdn.net'  # keep the same as BUNNY in lms_check.py
UUID=r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}'
VID=re.compile(r'<video\b([^>]*)>(.*?)</video\s*>',re.S|re.I)
def att(t,k):
    m=re.search(rf'''\s{k}\s*=\s*(?:"([^"]*)"|'([^']*)')''',t,re.I);return (m[1] if m[1] is not None else m[2]) if m else None
def videos(s):  # (match, file name), or (match, None) if the video is already on the web
    for m in VID.finditer(s):
        src=att(m[1],'src') or att(m[2],'src') or ''
        yield m,(None if re.match(r'(https?:)?//',src) else src.split('?')[0].rsplit('/',1)[-1].lower())
def need(s): return list(dict.fromkeys(n for _,n in videos(s) if n is not None))
def buttons(s):  # links to a file beside the page or packed inside it: neither works in a final drop
    n=sum(bool(h) and (h.startswith('data:') or not re.match(r'[a-z]+:|//|#',h,re.I)) for h in(att(t,'href') for t in re.findall(r'<a\b[^>]*>',s,re.I)))
    return f' | {n} download button{"s"*(n>1)}, not changed: TELL THE PERSON' if n else ''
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
        v=need(T[d]);w=sum(n is None for _,n in videos(T[d]))
        print(f'{d}: {len(v)} video(s): '+(', '.join(x or 'NO FILE NAME' for x in v) or '-')+(f' | already on the web: {w}' if w else '')+(' | A VIDEO IS MISSING (dashed frame)' if 'class="soon"' in T[d] else '')+buttons(T[d]))
    sys.exit()
O=pathlib.Path(sys.argv[3]);L=json.load(open(sys.argv[4]));bad=[]
if O.resolve()==D.resolve() or D.resolve() in O.resolve().parents: sys.exit('OUT must be a separate folder: the draft is never changed')
ids,own={},{}
for n,u in L.items():
    m=re.search(rf'({UUID})/?(?:\?.*)?$',str(u).strip().lower());n=n.lower()
    if not m: bad.append(f'{n}: not a direct play link: {u}');continue
    if m[1] in own and '--reuse' not in sys.argv: bad.append(f'{n}: same Bunny video as {own[m[1]]}')
    own[m[1]]=n;ids[n]=m[1]
want={d:need(T[d]) for d in days};go=[]
for d in days:
    v=want[d];lack=[x or 'a video with no file name' for x in v if x not in ids]
    if not v: print(f'{d}: no videos to replace, copied as it is')
    elif len(lack)==len(v): print(f'{d}: NOT MADE, no links given');continue
    elif lack: bad.append(f'{d}: no link for '+', '.join(lack))
    go.append(d)
extra=set(ids)-{x for v in want.values() for x in v}
if extra: bad.append('given but not in any drop: '+', '.join(sorted(extra)))
if bad: sys.exit('STOPPED, nothing written:\n'+'\n'.join(bad))
O.mkdir(parents=True,exist_ok=True)
for d in go:
    s=T[d];cover={}  # the drop's own cover; "Watch the video again" has none, so it takes the first showing's
    for m,n in videos(s):
        if n and att(m[1],'poster'): cover.setdefault(n,att(m[1],'poster'))
    new,p='',0
    for m,n in videos(s):
        if n: new+=s[p:m.start()]+video(m[1],ids[n],cover.get(n));p=m.end()
    new+=s[p:]
    with open(O/f'{d}.html','w',encoding='utf-8',newline='') as h: h.write(new)
    v=want[d]
    print(f'{d}: videos: {", ".join(v) or "-"} | rest unchanged: {VID.sub("",new)==VID.sub("",s)} | own covers: {sum(x in cover for x in v)} of {len(v)} | left behind: {", ".join(need(new)) or "none"}'+buttons(new))
