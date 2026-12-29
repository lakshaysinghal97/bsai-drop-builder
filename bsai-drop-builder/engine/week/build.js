// Builds every drop as one plain HTML file: no JavaScript, one <style> block, one form, one "Complete the drop" button.
// Usage: node build.js <content.js> <out folder> <draft no> "<Class name>" "<Short title for the artifact>"
// Videos: put the mp4s in the out folder first; a missing one shows a dashed frame. VIDEO_BASE=https://... points them elsewhere.
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,SRC,OUT,DR,CLASS,SHORT]=process.argv;if(!SHORT){console.log('Usage: node build.js <content.js> <out> <draft no> "<Class name>" "<Short title>"');process.exit(1)}
const {W,DAYS}=require(path.resolve(SRC)),VB=process.env.VIDEO_BASE||'';
for(const [k,[label,fs_]] of Object.entries(DAYS)){const a=fs_.split(' ');a.forEach((f,i)=>{if(!W[f])throw Error('DAYS lists '+f+' but there is no W.'+f);Object.assign(W[f],{day:1,label,N:i+1,T:a.length,kind:'drop'})});if(!W[k+'_learned'])throw Error('No summary page W.'+k+'_learned');W[k+'_learned'].label=label}
const LOOK=fs.readFileSync(path.join(__dirname,'look.css'),'utf8');
const esc=s=>String(s).replace(/&(?!\w+;)/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;'),text=s=>String(s).replace(/<br>/g,' ').replace(/<[^>]+>/g,'').trim();
const hue=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.substr(i,2),16)*(1-t)+parseInt(b.substr(i,2),16)*t).toString(16).padStart(2,'0')).join('');
const at=(st,t)=>{for(let i=1;i<st.length;i++)if(t<=st[i][0])return hue(st[i-1][1],st[i][1],(t-st[i-1][0])/(st[i][0]-st[i-1][0]));return st[st.length-1][1]};
// ---- mascot, drawn with layered shapes instead of gradient links
const body=()=>{let s='';for(let i=0;i<14;i++){const t=i/13,w=48-32*t,h=56-38*t;s+=`<rect x="${(16+3.5*t).toFixed(1)}" y="${(20+3.5*t).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="${(w/2).toFixed(1)}" fill="${at([[0,'#3f30c4'],[.45,'#5e5cf2'],[1,'#8f84fb']],t)}"/>`}return s};
const MZ=`<ellipse cx="40" cy="81" rx="17" ry="2.8" fill="#15171a" opacity=".14"/><g class="mz-body"><path d="M40 21 Q40.5 13 44.5 8.5" stroke="#5E5CF2" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="45" cy="7.5" r="6.5" fill="#FFD84A" opacity=".28"/><circle cx="45" cy="7.5" r="4.8" fill="#FFE27A" opacity=".5"/><circle cx="45" cy="7.5" r="3.1" fill="#FFD84A"/><circle cx="44" cy="6.5" r="1" fill="#fff"/><ellipse cx="15.5" cy="53" rx="4.8" ry="7.5" fill="#4643DB" transform="rotate(22 15.5 53)"/><g class="mz-arm"><ellipse cx="64.5" cy="49" rx="4.8" ry="7.5" fill="#4643DB" transform="rotate(-28 64.5 49)"/></g><ellipse cx="32" cy="76.5" rx="5.6" ry="3" fill="#2A1D9E"/><ellipse cx="48" cy="76.5" rx="5.6" ry="3" fill="#2A1D9E"/>${body()}<ellipse cx="28" cy="29" rx="9" ry="4.6" fill="#fff" opacity=".34" transform="rotate(-28 28 29)"/><rect x="21.5" y="34" width="37" height="25" rx="12.5" fill="#E9EEFF"/><rect x="21.5" y="34" width="37" height="22" rx="11" fill="#fff"/><g class="mz-eyes"><ellipse cx="33" cy="45.5" rx="3.7" ry="4.7" fill="#15171a"/><ellipse cx="47" cy="45.5" rx="3.7" ry="4.7" fill="#15171a"/><circle cx="34.4" cy="43.6" r="1.35" fill="#fff"/><circle cx="48.4" cy="43.6" r="1.35" fill="#fff"/></g><ellipse cx="27" cy="52" rx="2.7" ry="1.6" fill="#FF8FB1"/><ellipse cx="53" cy="52" rx="2.7" ry="1.6" fill="#FF8FB1"/><path d="M36.8 52 Q40 55.4 43.2 52" stroke="#15171a" stroke-width="1.9" fill="none" stroke-linecap="round"/></g>`;
const mz=()=>`<svg class="mz" viewBox="0 0 80 84" aria-hidden="true">${MZ}</svg>`;
// ---- drawings: replace url(#gradient) fills with plain shapes
// cover picture for a video, from posters/<name>.jpg
function POST(f){const q=path.resolve('posters',f.replace('.mp4','.jpg'));return fs.existsSync(q)?` poster="data:image/jpeg;base64,${fs.readFileSync(q).toString('base64')}"`:''}
function plain(h){
 const G={};h=h.replace(/<(linear|radial)Gradient id="(\w+)"([^>]*)>(.*?)<\/\1Gradient>/g,(_,k,id,a,b)=>{G[id]=[...b.matchAll(/offset="([\d.]+)" stop-color="(#\w+)"/g)].map(m=>[+m[1],m[2]]);return ''}).replace(/<defs>\s*<\/defs>/g,'');
 h=h.replace(/<rect width="180" height="320" fill="url\(#(\w+)\)"\/>/g,(_,id)=>Array.from({length:40},(x,i)=>`<rect y="${i*8}" width="180" height="${i<39?9:8}" fill="${at(G[id],i/39)}"/>`).join(''));
 h=h.replace(/<(circle|ellipse)([^>]*?) fill="url\(#(\w+)\)"\/>/g,(_,k,a,id)=>k==='circle'?[1,.86,.6].map((z,i)=>`<circle${a.replace(/ r="([\d.]+)"/,(m,r)=>` r="${(r*z).toFixed(1)}"`)} fill="${at(G[id],[1,.8,.2][i])}"/>`).join(''):`<ellipse${a} fill="${at(G[id],.55)}"/>`);
 h=h.replace(/url\(#(\w+)\)/g,(_,id)=>at(G[id],.5));if(/url\(/.test(h))throw Error('url() left: '+h.match(/.{60}url\(.{30}/)[0]);return h}
// ---- one page
// Ds = the drops on this page, in order (one drop, or a whole day), each with .end = the words on the button that leads to the next one
function page(file,Ds,o={}){
 let d,P=0,QN=0;const many=Ds.length>1,G=[];
 const css=[],S=[];let n=0;const id=p=>p+(++n),rule=(s,v)=>css.push(s+'{'+v+'}');
 const go=(t,c='')=>{const i=id('go');return {id:i,html:`<label class="btn ${c}"><input class="sr" type="checkbox" id="${i}" aria-label="${esc(text(t))}"${''}>${t}</label>`}};
 const has=i=>`:has(#${i}:checked)`,lab=t=>text(t).replace(/\s*→$/,'');
 // cond: when the screen may show · pass: the control that ends it
 let cond='';const add=(html,o={})=>{S.push({html,cond:o.cond===undefined?cond:o.cond,off:o.off||'',cls:o.cls||''});if(o.next!==undefined)cond=o.next};
 const step=(html,label,cls)=>{const g=go(lab(label));add(html+g.html,{off:has(g.id),next:has(g.id),cls})};
 const h2=t=>t?`<h2>${t.replace(/^<span[^>]*>|<\/span>$/g,'')}</h2>`:'',p=t=>t?`<p>${t}</p>`:'';
 const how='<p class="how"><span class="tap">Press and hold, then tap Copy.</span><span class="key">Click the text to select it, then copy it.</span></p>';
 const mark=t=>esc(t).replace(/\[\[/g,'<u>').replace(/\]\]/g,'</u>').replace(/\[([^\]]+)\]/g,'<u>[$1]</u>');
 const pick=t=>`<div class="prompt pick">${t}</div>${how}`;
 const vid=s=>d.videos.has(s.src)?`<video class="vid${s.wide?' wide':s.ar?'':' tall'}" src="${VB+s.src}" controls playsinline preload="metadata"${POST(s.src)} aria-label="${esc(s.label)}"></video>`:`<div class="soon"><b>${s.label}</b><small>Video goes here</small></div>`;
 const radio=(name,value,i,x='')=>`<input class="sr" type="radio" name="${name}" value="${esc(value)}" id="${i}"${x}>`;
 const confetti=`<div class="confetti" aria-hidden="true">${'<i></i>'.repeat(16)}</div>`;
 let made=null,lastVid=null;const last=i=>i===d.screens.length-1;
 const T={
 hero(s){step(`<p class="bub">${s.say}</p>${mz()}`,s.reply,'hero')},
 still(s,i){const b=h2(s.q)+p(s.p)+(s.vis?`<div class="pic">${s.vis}</div>`:'');last(i)?add(b):step(b,s.cta||'Continue')},
 frames(s,i){s.frames.forEach((x,k)=>{const b=h2(x.h)+p(x.p)+(x.vis?`<div class="pic">${x.vis}</div>`:'');last(i)&&k===s.frames.length-1?add(b):step(b,'Next')})},
 video(s,i){lastVid=s;const b=h2(s.q)+vid(s)+p(s.p);last(i)?add(b):step(b,s.cta||'I’m done',s.wide?'film':'')},
 copy(s,i){const one=x=>{let t=mark(x.text);if(made)t=t.replace('{M}',made);return `<p class="where">${x.where}</p><div class="prompt pick">${t}</div>`};const b=h2(s.q)+p(s.p)+(s.parts||[s]).map(one).join('')+how;const g=last(i)?null:go(lab(s.cta||'Done'));
  const ag=s.back&&lastVid?`<details class="again"><summary><span class="open">Watch the video again</span><span class="shut">Close the video</span></summary>${vid(lastVid).replace('preload="metadata"','preload="none"').replace(/ poster="[^"]*"/,'')}</details>`:'';
  g?add(b+g.html+ag,{off:has(g.id),next:has(g.id)}):add(b+ag)},
 quiz(s,i){const q0=QN;QN+=s.cards.length;const name=k=>`answer-${q0+k+1}`,Q=s.cards.map(()=>({}));const look=(c,k,nm,cls,re)=>{const pair=s.pair||c.look;const L=c.opts.map((o,z)=>{const j=id('a'),v=text(o)||'Without captions';if(!re){Q[k][z===c.r?'ok':'no']=j}else if(z===c.r)Q[k].re=j;return `<label class="${pair?'tile':'opt c'+(z+1)} ${z===c.r?'ok':'no'}">${radio(nm,v,j,(text(o)?'':' aria-label="Without captions"')+' required')}${o}</label>`}).join('');
   return `<fieldset class="${cls}"><legend>${h2(c.q||s.q)}</legend>${pair?'':`<div class="qcard">${c.vis||''}<span>${c.t}</span></div>`}<div class="${pair?(c.look==='stack'?'stack':'side'):'opts'}">${L}</div></fieldset>`};
  s.cards.forEach((c,k)=>{const f=look(c,k,name(k),'once'),g=go('Next','nx');add(f+g.html,{off:has(g.id),next:has(g.id)})});
  const all=cond,rv=go('Try these again');add(`${h2('Look at these again')}${s.cards.map((c,k)=>{const j=id('m');rule(`form${has(Q[k].no)} .${j}`,'display:block');return `<div class="miss ${j}">${c.s}${s.pair||c.look?'':': <b>'+text(c.opts[c.r])+'</b>'}<small>${c.why}</small></div>`}).join('')}${rv.html}`,{cond:all+`:has(${Q.map(q=>`#${q.no}:checked`).join(',')})`,off:has(rv.id)});
  let done='';s.cards.forEach((c,k)=>{const f=look(c,k,`retry-${q0+k+1}`,'retry',1).replace(/ required/g,''),g=go('Next','nx');Q[k].go=g.id;add(f+'<p class="hint">Not yet. Try the other one.</p>'+g.html,{cond:has(rv.id)+has(Q[k].no)+done,off:has(g.id)});done+=`:has(#${Q[k].ok}:checked,#${g.id}:checked)`});
  cond=all+done;const w=confetti+h2(s.win.h)+p(s.win.p);last(i)?add(w,{cls:'win'}):step(w,'Continue','win')},
 choose(s,i){const nm='choice-'+(++T.c),R=[];const L=s.opts.map((o,k)=>{const j=id('a');R.push(j);return `<label class="tile">${radio(nm,s.grid?o.v:text(o.v.replace(/<small.*/,'')),j,' required')}<span class="${s.grid?'big':'who'}">${o.v}</span></label>`}).join('');
  const g=go('Continue');rule(`form:has(${R.map(r=>`#${r}:checked`).join(',')}) .pop-${R[0]}`,'display:flex');
  const res=s.opts.map((o,k)=>{rule(`form${has(R[k])} .res-${R[k]}`,'display:block');return `<div class="res res-${R[k]}"><span class="tag">${o.tag}</span><h3>${o.h}</h3>${p(o.p)}</div>`}).join('');
  add(`<fieldset><legend>${h2(s.q)}</legend><div class="${s.grid?'side':'stack'}">${L}</div></fieldset><div class="pop pop-${R[0]}"><div class="pc">${res}${g.html}</div></div>`,{off:has(g.id),next:has(g.id)})},
 pick(s,i){const nm='check-'+(++T.c);let ok;const L=s.opts.map((o,q)=>{const j=id('a');let pops='';if(o.ok){ok=[j,o]}else{rule(`form${has(j)} .pop-${j}`,'display:flex');const b=o.exit?'OK':o.btn||(o.fix?'I’ll try it':'Try again');pops+=`<div class="pop pop-${j}"><div class="pc"><span class="tag bad">${o.tag||'Not quite'}</span><h3>${o.h}</h3>${p(o.p)}${o.fix?pick(mark(o.fix)):''}<label class="btn">${radio(nm,'Trying again',id('x'))}${b}</label></div></div>`}
   return `<label class="opt c${q+1}">${radio(nm,text(o.t),j,' required')}${o.t}</label>${pops}`}).join('');
  add(`<fieldset><legend>${h2(s.q)}</legend><div class="opts">${L}</div></fieldset>`,{off:has(ok[0]),next:has(ok[0])});
  const o=ok[1],lv=/^Level (\d)/.exec(d.title);{const w=`${lv?'':confetti}<span class="tag">${o.tag||'Yes'}</span>${h2(o.h)}${p(o.p)}${lv?map(+lv[1]):''}`;last(i)?add(w,{cls:'win'}):step(w,'Continue','win')}},
 flip(s,i){const j=s.cards.map(c=>`<label class="card"><input class="sr" type="checkbox"><span class="front"><i>?</i>${c.f}</span><span class="back">${s.t==='story'?`<span class="shot">${c.vis}</span>`:c.vis||''}<span class="words"><strong>${c.h||c.f}${c.tag?` <mark>${c.tag}</mark>`:''}</strong>${c.b}</span></span></label>`).join('');
  const g=go(lab(s.cta||'Continue'),s.open?'':'nx');add(`${h2(s.q)}${p(s.p)}<div class="cards${s.t==='story'?' story':s.cards[0].vis?'':' plain'}">${j}</div>${g.html}`,{off:has(g.id),next:has(g.id)})},
 build(s,i){const V=[];s.slots.forEach((sl,k)=>{V[k]={gap:`<span class="gap gap-${P}-${k}">${sl.label.toLowerCase()}…</span>`,o:sl.opts.map(o=>({t:o.t||o,v:o.v||o,id:id('a')}))};rule(`form:has(${V[k].o.map(o=>`#${o.id}:checked`).join(',')}) .gap-${P}-${k}`,'display:none');V[k].o.forEach(o=>rule(`form${has(o.id)} .v-${o.id}`,'display:inline'))});
  const sen=m=>s.tpl.replace(/\{(\d)\}/g,(_,k)=>(m?V[k].gap:'')+V[k].o.map(o=>`<u class="v v-${o.id}">${o.v}</u>`).join(''));made=sen(0);
  s.slots.forEach((sl,k)=>{const g=go('Next','nx');add(`<div class="prompt">${sen(1)}</div><fieldset class="pic"><legend>${h2(sl.q)}</legend><div class="chips">${V[k].o.map((o,q)=>`<label class="opt c${q+1}">${radio(sl.label.toLowerCase(),o.t,o.id,' required')}${o.t}</label>`).join('')}</div></fieldset>${g.html}`,{off:has(g.id),next:has(g.id)})});
  const m=h2(s.made)+p(s.madep)+pick(sen(0));last(i)?add(m):step(m,s.cta)},
 spot(s){const f=[],b=[];const v=s.vis.replace(/<button([^>]*)><\/button>/g,(_,a)=>{const l=/aria-label="([^"]*)"/.exec(a)[1],st=/style="([^"]*)"/.exec(a)[1],bad=/data-bad="([^"]*)"/.exec(a),j=id('a');(bad?b:f).push([j,l,bad&&bad[1]]);return `<label class="hit" style="${st}"><input class="sr${bad?'':' find'}" type="checkbox" name="mistakes" value="${l}" id="${j}" aria-label="${l}"></label>`});
  f.forEach(x=>(rule(`form${has(x[0])} .got-${x[0]}`,'display:inline'),rule(`form${has(x[0])} .not-${x[0]}`,'display:none')));b.forEach(x=>rule(`form${has(x[0])} .fine-${x[0]}`,'display:block'));
  const g=go('Continue','nx');add(`<fieldset class="look"><legend>${h2(s.q)}</legend>${v}</fieldset><div class="found">${f.map((x,k)=>`<span class="not-${x[0]}">?</span><b class="v got-${x[0]}">${x[1]}</b>`).join('')}</div>${b.map(x=>`<p class="fine fine-${x[0]}">${x[2]}</p>`).join('')}<div class="all"><h3 class="tag">${s.done.h}</h3></div>${g.html}`,{off:has(g.id),next:has(g.id)})},
 order(s,i){const N=s.tiles.length,free=s.free||[],w=s.steps||['shock','start','problem','worse','fix'],I=[];for(let z=1;z<=N;z++)I[z]=s.tiles.map(()=>id('a'));const by=o=>s.tiles.findIndex(t=>t.o===o);
  // step z is right when the tile for z is tapped; two "free" steps accept either order
  const right=z=>free.includes(z)?free.map(o=>I[z][by(o)]):[I[z][by(z)]];const dn=z=>{if(z<1)return '';if(!free.length||z!==free[1])return `:has(${right(z).map(x=>`#${x}:checked`).join(',')})`;const[a,b]=free;return `:has(#${I[a][by(a)]}:checked,#${I[b][by(a)]}:checked):has(#${I[a][by(b)]}:checked,#${I[b][by(b)]}:checked)`};
  let before='';for(let z=1;z<=N;z++){rule(`form${before}:not(${dn(z)}) .step-${z}`,'display:block');rule(`form${before}:not(${dn(z)}) .ask-${z}`,'display:block');const wrong=s.tiles.map((t,k)=>k).filter(k=>!right(z).includes(I[z][k]));rule(`form${before}:not(${dn(z)}):has(${wrong.map(k=>`#${I[z][k]}:checked`).join(',')}) .oops-${z}`,'display:block');right(z).forEach(x=>{rule(`form${has(x)} .num-${x}`,'display:flex');rule(`form${has(x)} .spot:has(#${x}) .step`,'display:none!important')});before+=dn(z)}
  add(`<fieldset><legend>${h2(s.q)}</legend>${p(s.p)}${w.map((x,z)=>`<p class="ask ask-${z+1}">Tap the ${x}</p>`).join('')}<div class="order">${s.tiles.map((t,k)=>`<div class="spot"><div class="fr">${t.vis}</div>${t.t}${w.map((x,z)=>`<label class="step step-${z+1} tile ${right(z+1).includes(I[z+1][k])?'ok':'no'}">${radio('step-'+(z+1),text(t.t),I[z+1][k],` aria-label="${esc(text(t.t))}" required`)}</label>${right(z+1).includes(I[z+1][k])?`<b class="num num-${I[z+1][k]}">${z+1}</b>`:''}`).join('')}</div>`).join('')}</div></fieldset>${w.map((x,z)=>`<p class="oops oops-${z+1}">Not that one. Look for the ${x}.</p>`).join('')}`,{off:before,next:before});
  add(confetti+`<span class="tag">${s.done.tag}</span>`+h2(s.done.h)+p(s.done.p),{cls:'win'})},
 brief(s){step(`<div class="brief"><p class="lab">${s.from}</p><blockquote>“${s.quote}”</blockquote><p class="lab">What they need</p>${s.need.map((x,k)=>`<div class="rw"><b>${k+1}</b><span>${x}</span></div>`).join('')}</div>`,s.cta||'Continue')},
 input(s,i){const y=id('a'),z=id('a'),k=id('t');T.y=y;T.z=z;add(`<fieldset><legend>${h2(s.q)}</legend>${p(s.p)}<input class="text" type="text" id="${k}" name="link${P?'-'+(P+1):''}" inputmode="url" autocomplete="off" placeholder="${s.ph}" aria-label="${esc(s.q)}" pattern="(https?://)?[\\w\\-]+(\\.[\\w\\-]+)+(/\\S*)?"><p class="err">Paste the full link, like ${s.ph}</p></fieldset><fieldset class="ways"><legend class="sr">What next?</legend><label class="btn send">${radio('posted'+(P?'-'+(P+1):''),'Yes',y,' required')}${s.btn}</label><label class="btn quiet">${radio('posted'+(P?'-'+(P+1):''),'Later',z)}${s.later[0]}</label></fieldset>`,{off:`:has(#${y}:checked,#${z}:checked)`,next:`:has(#${y}:checked,#${z}:checked)`});rule(`form${has(y)} .if-yes-${P}`,'display:block');rule(`form${has(z)} .if-later-${P}`,'display:block')},
 celebrate(s){if(s.always)return add(`<div class="cel">${confetti}${mz()}<h2>${s.h}</h2>${p(s.sub)}<ul class="wins">${s.wins.map(w=>`<li>✓ ${w}</li>`).join('')}</ul></div>`);add(`<div class="res if-yes-${P}"><div class="cel">${confetti}${mz()}<h2>${s.h}</h2>${p(s.sub)}<ul class="wins">${s.wins.map(w=>`<li>✓ ${w}</li>`).join('')}</ul></div></div><div class="res if-later-${P}">${h2(s.laterH)}${p(s.laterP)}${map(LV().length-1)}</div>`)},
 locked(s){add(`<div class="res if-yes-${P}">${h2(s.q)}<div class="soon"><b>${s.label}</b><small>Video goes here</small></div></div><div class="res if-later-${P}">${h2(s.laterH)}${p(s.laterP)}</div>${s.help?`<p class="next"><small>${s.help}</small>(Community link goes here)</p>`:''}`)},
 learned(s){add(`<div class="idea">${mz()}${h2(s.idea)}</div>${s.points.map(x=>`<div class="lp"><i>✓</i><span>${x}</span></div>`).join('')}<p class="next"><small>${s.when}</small>${s.hook}</p>`)},
 map(s){add(h2(s.h)+p(s.p)+map(0))}};
 T.story=T.flip;T.c=0;
 Ds.forEach((x,k)=>{d=x;P=k;made=lastVid=null;const from=S.length;d.screens.forEach((s,i)=>{if(!T[s.t])throw Error(file+': no plain-HTML version of '+s.t);T[s.t](s,i)});
  if(k<Ds.length-1){const g=go(d.end||'Next drop'),j=id('jump'),e=S[S.length-1];G.push({go:g.id,jump:j});e.html+=g.html;e.off=has(g.id);cond=`:has(#${g.id}:checked,#${j}:checked)`}
  for(let z=from;z<S.length;z++)S[z].part=k});
 S[S.length-1].html+='<button type="submit" data-checkpoint="5">Complete the drop</button>';
 // a day page: a screen shows only while no later drop has been opened
 const later=k=>{const g=G.slice(k).flatMap(x=>[`#${x.go}:checked`,`#${x.jump}:checked`]);return g.length?`:not(:has(${g.join(',')}))`:''};
 const opened=k=>k?`:has(#${G[k-1].go}:checked,#${G[k-1].jump}:checked)`:'';
 if(o.jump)S[0].html+=`<details class="again"><summary><span class="open">Pick up where you left off</span><span class="shut">Close</span></summary><div class="list">${Ds.slice(1).map((x,k)=>x.kind==='learned'?'':`<label class="btn"><input class="sr" type="checkbox" id="${G[k].jump}">${text(x.title)}</label>`).join('')}</div></details>`;
 // the control that opens the last block is required, so pressing Enter early can't send the form
 const gate=[...S[S.length-1].cond.matchAll(/#(go\d+)/g)].map(m=>m[1]);let forms=S.map((s,i)=>`<section class="stage s${i+1} ${s.cls}">${s.html}</section>`).join('');if(many)forms=forms.replace(/(<input[^>]*?) required/g,'$1');if(gate.length===1)forms=forms.replace(`id="${gate[0]}"`,`id="${gate[0]}" required`);
 S.forEach((s,i)=>rule(`form${s.cond}${s.off?`:not(${s.off})`:''}${later(s.part)} .s${i+1}`,'display:flex'));
 const bars=(n,t,c='')=>`<ol class="bar${c}" aria-label="Drop ${n} of ${t}">${Array.from({length:t},(x,k)=>`<li class="${k+1<n?'was':k+1===n?'now':''}"></li>`).join('')}<li class="txt">${n} of ${t}</li></ol>`;
 let bar,h1;if(many){const T_=Ds.filter(x=>x.kind!=='learned').length;bar=Ds.map((x,k)=>x.kind==='learned'?'':bars(k+1,T_,' part part-'+(k+1))).join('');h1=Ds.map((x,k)=>`<span class="part part-${k+1}">${x.title}</span>`).join('');Ds.forEach((x,k)=>{rule(`.drop${opened(k)}${later(k)} .bar.part-${k+1}`,'display:flex');rule(`.drop${opened(k)}${later(k)} span.part-${k+1}`,'display:inline')})}
 else{d=Ds[0];bar=d.day&&d.N?bars(d.N,d.T):'';h1=d.title}
 let h=`<header><p class="week">${CLASS} · ${o.label||d.label}</p>${bar}<h1>${h1}</h1></header><main><form>${forms}</form></main>`;
 h=plain(h).replace(/ data-(visual|hit)(="[^"]*")?/g,'');
 // inline styles become classes
 const st={};h=h.replace(/<(\w+)([^>]*?) style="([^"]*)"([^>]*)>/g,(_,t,a,v,b)=>{const c=st[v]=st[v]||'u'+(Object.keys(st).length+1);const r=a+b;return `<${t}${/ class="/.test(r)?r.replace(/ class="/,` class="${c} `):r+` class="${c}"`}>`});
 for(const[v,c]of Object.entries(st))rule('.'+c+'.'+c,v);
 h=h.replace(/class="([^"]*)"/g,(_,c)=>{c=c.trim().split(/\s+/).join(' ');return c?`class="${c}"`:''}).replace(/ +>/g,'>');
 return {html:h,css:LOOK+css.join('\n')}}
// ---- roadmap, one drawing; k = levels cleared
const LV=()=>W.weekend_map.screens[0].levels;
function map(k){const L=LV(),M=L.length,H=330,P=[];for(let i=0;i<=M;i++)P.push([i===M?169:i%2?290:48,34+i*(H-58)/M]);let q=`M${P[0]}`;for(let i=1;i<=M;i++){const m=((P[i-1][1]+P[i][1])/2).toFixed(1);q+=` C${P[i-1][0]} ${m} ${P[i][0]} ${m} ${P[i].map(x=>+x.toFixed(1))}`}
 return `<svg class="map" viewBox="0 0 338 ${H}" role="img" aria-label="Roadmap: ${k} of ${M} levels cleared.${k<M?' Next: '+L[k].t+'.':''}"><path d="${q}" fill="none" stroke="#c3c8d2" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 11"/>${P.map(([x,y],i)=>{const s=i===M?'star':i<k?'was':i===k?'now':'';y=+y.toFixed(1);const r=i%2&&i<M;return `${s==='now'?`<circle cx="${x}" cy="${y}" r="24" fill="#cfcdfb"/>`:''}<circle cx="${x}" cy="${y}" r="18" fill="${s==='was'?'#17733f':s==='now'?'#4a3fe0':s==='star'&&k===M?'#ffd84a':'#d9dce3'}"/><text x="${x}" y="${y+5}" text-anchor="middle" fill="${s==='was'||s==='now'?'#fff':'#4b515c'}">${s==='star'?'★':s==='was'?'✓':i+1}</text><text x="${r?x-30:x+30}" y="${y+5}" text-anchor="${r?'end':'start'}" fill="${s==='was'||s==='now'?'#15171a':'#565d67'}">${i===M?W.weekend_map.screens[0].end:L[i].t}</text>`}).join('')}${k<M?`<svg x="${P[k][0]-15}" y="${(P[k][1]-48).toFixed(1)}" width="30" height="32" viewBox="0 0 80 84">${MZ}</svg>`:''}</svg>`}
// ---- the roadmap now closes the weekend opener, so it is not a page of its own
if(W.weekend_map)W.weekend_dots.screens.push(W.weekend_map.screens[0]);
const O=path.resolve(OUT);fs.mkdirSync(O,{recursive:true});for(const f of fs.readdirSync(O))if(f.endsWith('.html'))fs.unlinkSync(path.join(O,f));
const videos=new Set(fs.readdirSync(O).filter(f=>f.endsWith('.mp4'))),{JSDOM}=require('jsdom'),list=[];
function purge(css,doc){ // keep only rules this page uses
 const out=[];const parts=s=>{const r=[];let d=0,b=0;for(let i=0;i<s.length;i++){if(s[i]==='{')d++;if(s[i]==='}'&&!--d){r.push(s.slice(b,i+1).trim());b=i+1}}return r};
 const used=sel=>sel.split(/,(?![^(]*\))/).some(x=>{x=x.replace(/::[\w-]+|\[open\]/g,'').replace(/:(hover|focus-visible|checked|valid|invalid|focus|placeholder-shown)/g,'');for(let k=0;k<4;k++)x=x.replace(/:(not|has)\([^()]*\)/g,'');x=x.trim();if(!x||x==='*')return true;try{return !!doc.querySelector(x)}catch(e){return true}});
 const keep=r=>{const i=r.indexOf('{'),h=r.slice(0,i);if(h.startsWith('@media')){const k=parts(r.slice(i+1,-1)).filter(keep);return k.length?h+'{'+k.join('')+'}':''}if(h.startsWith('@'))return r;return used(h)?r:''};
 for(const r of parts(css)){const i=r.indexOf('{'),h=r.slice(0,i);if(h.startsWith('@media')){const k=parts(r.slice(i+1,-1)).map(keep).filter(Boolean);if(k.length)out.push(h+'{'+k.join('')+'}')}else if(keep(r))out.push(r)}
 const t=out.join('\n');return out.filter(r=>!r.startsWith('@keyframes')||new RegExp('animation:'+/@keyframes (\w+)/.exec(r)[1]+'\\b').test(t)).join('\n')}
for(const d of Object.values(W))d.videos=videos;
function write(f,Ds,o,meta){const{html,css}=page(f,Ds,o),doc=new JSDOM(`<body><div class="drop desk">${html}</div></body>`).window.document;
 fs.writeFileSync(path.join(O,f+'.html'),`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${meta.head}</title><style>
${purge(css,doc)}
</style></head><body><div class="drop${/^(sat|sun)/.test(f)?' desk':''}">${html}</div></body></html>`);list.push([f,meta])}
const learnt='See what you learned today';
if(process.env.PER_DROP)for(const[f,d]of Object.entries(W)){if(f!=='weekend_map')write(f,[d],{},{title:d.title,head:text(d.title)+' · '+d.label})}
else for(const[k,[label,fl]]of Object.entries(DAYS)){ // one page a day: its drops one after another, then the summary
 const Ds=[...(k==='sat'&&W.weekend_dots?[W.weekend_dots]:[]),...fl.split(' ').map(f=>W[f]),W[k+'_learned']],lv=x=>/^Level (\d+)/.exec(x.title);
 Ds.forEach((x,i)=>{const n=Ds[i+1];if(n)x.end=n.kind==='learned'?learnt:/^Homework/.test(n.title)?'See your homework':lv(n)?(lv(x)?'Next level':'Start '+lv(n)[0]):'Next drop'});
 write(label.toLowerCase(),Ds,{label,jump:k==='sat'||k==='sun'},{title:label,head:label+' · '+CLASS})}
execFileSync('prettier',['--write','--log-level','warn','--print-width','150','--html-whitespace-sensitivity','css',...list.map(([f])=>path.join(O,f+'.html'))],{stdio:'inherit'});
// ---- review page: only for us, never uploaded to the LMS (it may use JavaScript)
const N={mon:'Mon',tue:'Tue',wed:'Wed',thu:'Thu',fri:'Fri',sat:'Sat',sun:'Sun'};
const tab=(f,d)=>!process.env.PER_DROP?d.title:f==='weekend_dots'?'Weekend · Put it together':/_learned/.test(f)?N[f.slice(0,3)]+' · Learned':/^Level (\d)/.test(d.title)?d.title.slice(0,7):/^Homework/.test(d.title)?'Homework':N[f.slice(0,3)]+' '+f.slice(3);
const has=f=>list.some(x=>x[0]===f),ORD=Object.entries(DAYS).flatMap(([k,[,a]])=>[...(k==='sat'?['weekend_dots']:[]),...a.split(' '),k+'_learned']).filter(has),TB=[...ORD,...list.map(x=>x[0]).filter(f=>!ORD.includes(f))].map(f=>[f,W[f]||list.find(x=>x[0]===f)[1]]);
fs.writeFileSync(path.join(O,'index.html'),`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${SHORT} — Draft ${DR}</title><style>*{box-sizing:border-box}html,body{height:100%}body{margin:0;display:flex;flex-direction:column;background:#dcdcd8;font-family:system-ui,sans-serif;color-scheme:light}.bar{flex:none;display:flex;gap:7px;padding:10px 14px;background:#15171a;overflow-x:auto}.bar button{flex:none;border:0;border-radius:10px;padding:9px 13px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;background:#33363c;color:#fff}.bar button.on{background:#fff;color:#15171a}iframe{flex:1;width:100%;border:0;min-height:0}</style></head><body><div class="bar">${TB.map(([f,d],k)=>`<button type="button" data-f="${f}.html"${k?'':' class="on"'}>${tab(f,d)}</button>`).join('')}</div><iframe id="f" src="${TB[0][0]}.html" title="Drop"></iframe><script>
var B=[].slice.call(document.querySelectorAll('.bar button')),F=document.getElementById('f');
function open(b){B.forEach(function(x){x.classList.toggle('on',x===b)});b.scrollIntoView({block:'nearest',inline:'center'});F.src=b.dataset.f}
B.forEach(function(b){b.onclick=function(){open(b)}});
// stands in for the LMS: after "Complete the drop", open the next one
F.addEventListener('load',function(){try{if(F.contentWindow.location.href.indexOf('?')>0){var i=B.findIndex(function(x){return x.classList.contains('on')});if(B[i+1])open(B[i+1])}}catch(e){}});
</script></body></html>`);
console.log(list.length+(process.env.PER_DROP?' drops':' days'));
