"""Plays every page (a whole day of drops) like a learner, with JavaScript switched off (taps a wrong answer once, then the right one).
Usage: python3 play_week.py <folder> <width> <height> s|n [--key] [page names, like monday]     s = also save strips/<page>.png
Run at 360 640, 412 760 and 1200 900, and once with --key (keyboard only, plus: does Enter send the form too early?).
Every line must end OK. Flags: scroll, cut text, tap targets under 48px, words > 50 (aim for 40; prompts to copy and buttons don't count), more than one screen
showing at once, and NO WAY OUT (stuck, or "Complete the drop" did not send the form)."""
import sys,io,re,pathlib
from playwright.sync_api import sync_playwright as P
from PIL import Image
key='--key' in sys.argv;sys.argv=[x for x in sys.argv if x!='--key'];D=pathlib.Path(sys.argv[1]).resolve();W,H=int(sys.argv[2]),int(sys.argv[3]);sh=len(sys.argv)>4 and sys.argv[4]=='s';N=sys.argv[5:] or sorted(f.stem for f in D.glob('*.html') if f.stem!='index')
O=pathlib.Path('strips');O.mkdir(exist_ok=True)
ST=r'''()=>{const v=e=>e.getClientRects().length>0;const s=[...document.querySelectorAll('.stage')].filter(v);const pop=[...document.querySelectorAll('.pop')].find(e=>e.getClientRects().length);
const root=pop||s[0];const R=document.documentElement;let words=0,small=[],cut=[];
if(root){const wc=t=>t.split(/\s+/).filter(x=>/\w/.test(x)).length;words=wc(root.innerText);for(const e of root.querySelectorAll('.prompt,.btn,button,svg.map'))if(v(e)&&(pop||!e.closest('.pop')))words-=wc(e.tagName==='svg'?'':e.innerText);
for(const e of root.querySelectorAll('label,button,summary')){if(!v(e)||e.closest('details[open]'))continue;const r=e.getBoundingClientRect();if(r.height<48)small.push('small button: '+e.textContent.trim().slice(0,20)+' '+Math.round(r.height)+'px')}
for(const e of document.querySelectorAll('.stage *,header *')){if(!v(e)||e.closest('svg'))continue;const r=e.getBoundingClientRect();if(r.right>innerWidth+1&&!e.closest('.confetti'))cut.push('cut text: too wide '+e.tagName+' '+(e.className||''));if(e.matches('.words,.front,.qcard,.big,.opt')&&e.scrollHeight>e.clientHeight+2)cut.push('cut text: '+e.textContent.trim().slice(0,24))}}
const vis=[...document.querySelectorAll('.stage input')].filter(e=>v(e)&&(!pop||pop.contains(e))&&v(e.closest('label')||e)&&!e.closest('details')).map(e=>({id:e.id,type:e.type,c:e.checked,name:e.name,ok:!!e.closest('.ok'),no:!!e.closest('.no'),find:e.classList.contains('find'),go:e.id.startsWith('go'),nx:!!e.closest('.btn'),n:[...document.querySelectorAll('input')].indexOf(e)}));
return {n:s.length,cls:s.map(x=>x.className),pop:!!pop,words,small,cut,over:R.scrollHeight-innerHeight,side:R.scrollWidth-innerWidth,vis,btn:[...document.querySelectorAll('button')].filter(v).length,txt:root?root.innerText.slice(0,60).replace(/\n/g,' | '):''}}'''
with P() as p:
    b=p.chromium.launch()
    for f in N:
        cx=b.new_context(viewport={'width':W,'height':H},java_script_enabled=False,has_touch=not key,reduced_motion='reduce');g=cx.new_page();er=[];g.goto((D/(f+'.html')).as_uri());ims=[];probs=[];end='NO WAY OUT';mt='';mw=0;ov=0;wrong=set();tried=0;last=None;ta=0
        for i in range(260):
            g.wait_for_timeout(340 if sh else 60);s=g.evaluate(ST)
            if s['n']!=1:probs.append(f"{s['n']} stages {s['cls']}");break
            if s['words']>mw:mw=s['words'];mt=s['txt'][:40]
            if s['over']>0 and s['over']>ov:ov=s['over'];wh=s['txt'][:30]
            probs+= [x for x in s['small']+s['cut'] if x not in probs]
            if s['side']>0:probs.append('cut text: sideways '+s['cls'][0])
            if s['btn'] and not s['pop']:
                if sh:ims.append(g.screenshot())
                before=g.url
                if key:
                    for _ in range(12):
                        g.keyboard.press('Tab')
                        if g.evaluate("document.activeElement.tagName")=='BUTTON':break
                    else:probs.append('KEY cannot reach the button')
                    g.keyboard.press('Enter')
                else:g.click('button')
                g.wait_for_timeout(80)
                end='SENT' if '?' in g.url else 'NO WAY OUT';break
            if sh and (s['txt'],len([x for x in s['vis'] if x['c']]))!=last:ims.append(g.screenshot());last=(s['txt'],len([x for x in s['vis'] if x['c']]))
            V=[x for x in s['vis']];txt=[x for x in V if x['type']=='text']
            pick=None
            if txt and ta<2:
                g.fill('input[type=text]:visible','abc' if ta==0 else 'youtu.be/abc123');ta+=1;continue
            un=[x for x in V if not x['c'] and x['type']!='text']
            go=[x for x in un if x['nx']]
            bads=[x for x in un if (x['no'] or (not x['ok'] and not x['nx'])) and x['id'] not in wrong]
            nonx=[x for x in un if not x['nx']]
            group=[x for x in V if x['type']=='radio' and not x['nx']]
            if s['pop']:pick=[x for x in V if x['nx']][0]
            elif group and any(x['c'] for x in group) and go and not ('retry' in group[0]['name'] and not any(x['c'] and x['ok'] for x in group)) and ('step' not in group[0]['name']):pick=go[0]
            elif group:
                named=[x for x in group if x['id'] not in wrong];w=[x for x in named if x['no']];first=group[0]['name']
                c=[x for x in group if x['ok']]
                if w and (first in('answer-1','answer-3') or 'retry-1'==first or 'step-1'==first):pick=w[0];wrong.add(pick['id'])
                elif c:pick=c[0]
                elif first.startswith('check'):pick=[x for x in named if not x['c']][-1];wrong.add(pick['id'])
                else:pick=named[0]
            elif nonx:pick=nonx[0]
            elif go:pick=go[0]
            else:probs.append('stuck at '+s['txt']);break
            if key:
                hit=False
                for t in range(40):
                    e=g.evaluate("(()=>{const a=document.activeElement;return [a.id,a.name,a.type]})()")
                    if (pick['id'] and e[0]==pick['id']) or (e[0]=='' and pick['id']=='' and e[2]=='checkbox' and g.evaluate("!document.activeElement.checked")):hit=True;break
                    if e[2]=='radio' and e[1]==pick['name'] and pick['name']:
                        g.keyboard.press('ArrowDown');g.wait_for_timeout(40);z=g.evaluate(ST)
                        if [x['id'] for x in z['vis']]!=[x['id'] for x in s['vis']] or z['btn']!=s['btn']:hit=None;break
                    else:g.keyboard.press('Tab')
                if hit is None:continue
                if not hit:probs.append('KEY cannot reach '+s['txt'][:30]);break
                if not g.evaluate("document.activeElement.checked"):g.keyboard.press('Space')
            else:
                loc=g.locator('input').nth(pick['n']).locator('xpath=ancestor::label')
                loc.tap(timeout=4000)
        else:probs.append('loop at '+s['txt'])
        if ims:
            A=[Image.open(io.BytesIO(x)).convert('RGB') for x in ims];A=[a.resize((240,int(a.height*240/a.width))) for a in A];R=(len(A)+7)//8;o=Image.new('RGB',(244*min(8,len(A)),(A[0].height+4)*R),'#888')
            for k,a in enumerate(A):o.paste(a,(k%8*244,k//8*(a.height+4)))
            o.save(O/(f+'.png'))
        if key and '_learned' not in f:  # Enter on the first controls must not send an unfinished drop
            g.goto((D/(f+'.html')).as_uri())
            for _ in range(3):
                g.keyboard.press('Tab');g.keyboard.press('Enter');g.wait_for_timeout(60)
                if '?' in g.url:probs.append('Enter sends the drop too early');break
                g.keyboard.press('Space');g.wait_for_timeout(40)
        if ov:probs.insert(0,f'scroll {ov} ({wh})')
        if mw>50:probs.append(f'{mw} words: {mt}')
        if end!='SENT':probs.append(end)
        print(f,end.replace(' ','-'),i+1,mw,' | '.join(dict.fromkeys(map(str,probs))) or 'OK',flush=True);cx.close()
    b.close()
