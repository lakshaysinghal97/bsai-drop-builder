"""Checks built drops against the LMS team's rules. Usage: python3 lms_check.py <folder>   Rule 3 (five checkpoints) is reported, not enforced."""
import sys,re,pathlib,html.parser,collections
bad=[];n=0;cp=collections.Counter()
for f in sorted(pathlib.Path(sys.argv[1]).glob('*.html')):
    if f.stem=='index':continue
    n+=1;s=f.read_text();say=lambda t:bad.append(f'{f.name}: {t}');tags=[]
    class P(html.parser.HTMLParser):
        def handle_starttag(self,t,a):tags.append((t,dict(a),self.getpos()))
        handle_startendtag=handle_starttag
    P().feed(s);T=[t for t,_,_ in tags]
    for t in('script','iframe','object','embed','base','link'):
        if t in T:say(f'<{t}> is not allowed')
    for t,a,_ in tags:
        if any(k.startswith('on') for k in a):say('event attribute on '+t)
        if t=='meta' and 'http-equiv' in a:say('meta http-equiv')
        if 'style' in a:say('inline style on '+t)
        if any('javascript:' in str(v).lower() for v in a.values()):say('javascript: link')
        if 'src' in a and re.match(r'(https?:)?//',a['src']) and t!='video':say('external '+t)
        if t=='input' and a.get('type') in('radio','text') and not a.get('name'):say('answer without a name')
        if t=='input' and a.get('type')=='radio' and not a.get('value'):say('answer without a value')
        if 'data-checkpoint' in a:cp[f.stem]+=1
        if [k for k in a if k.startswith('data-') and k!='data-checkpoint']:say('extra data attribute')
    if T.count('style')!=1:say('needs one <style>')
    if re.search(r'@import|url\(',s):say('@import or url()')
    if not s.startswith('<!doctype html>') and not s.startswith('<!DOCTYPE html>'):say('doctype')
    if 'lang="en"' not in s:say('lang')
    for t in('title','header','main','h1','form'):
        if T.count(t)!=1:say(f'needs one <{t}>')
    if 'section' not in T:say('no <section>')
    b=re.findall(r'<button[^>]*>.*?</button>',s,re.S)
    if len(b)!=1 or re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',b[0])).strip()!='Complete the drop' or 'type="submit"' not in b[0] or 'data-checkpoint="5"' not in b[0]:say('button must be one "Complete the drop" submit')
    if b and not re.match(r'\s*</section>\s*</form>',s[s.rfind('</button>')+9:]):say('button is not last in the form')
    fa=[a for t,a,_ in tags if t=='form'][0]
    if fa:say('form has attributes')
    h=[int(t[1]) for t in T if re.fullmatch('h[1-6]',t)]
    if h[0]!=1 or any(y-x>1 for x,y in zip(h,h[1:])) or max(h)>3:say(f'heading order {h}')
    ids=[a['id'] for _,a,_ in tags if 'id' in a]
    if len(ids)!=len(set(ids)):say('duplicate id')
print('\n'.join(bad) or f'{n} drops: rules 1, 2 and 4 pass');print('Rule 3 passes' if set(cp.values())=={5} else 'Rule 3 (five checkpoints) is parked, not done: checkpoints per drop '+str(dict(collections.Counter(cp.values()))));sys.exit(bool(bad))
