const fs=require('fs'),{execSync}=require('child_process');const {art}=require('../../engine/week/art2.js');
const mz=execSync(`python3 -c "import sys;sys.path.insert(0,'../../engine');from mascot import MASCOT_SVG as c;print(c)"`).toString().trim();
const css=execSync(`python3 -c "import sys;sys.path.insert(0,'../../engine');from mascot import MASCOT_CSS as c;print(c)"`).toString();
const f=(n,o,w,h,x='')=>`<div class="fr" style="width:${w}px;height:${h}px" ${x}>${art(n,o)}</div>`;
const step=(n,t)=>`<div class="hd an" data-d="0"><i>${n}</i><b>${t}</b></div>`;
const L=['It’s raining, and Gopu the elephant has a new umbrella.','He sees a puppy, cold and wet.','Gopu shares his umbrella.','Now they’re both happy.'];
const script=`<div class="paper">${L.map((t,k)=>`<p class="an" data-d="${.5+k*.55}">${t}</p>`).join('')}</div>`;
const board=(x='')=>`<div class="bd">${[1,2,3,4].map(k=>`<div class="an" data-d="${.3+k*.3}">${f('g'+k,{},400,560)}${x&&k==3?'<div class="ring an" data-d="1.200"></div>':''}</div>`).join('')}</div>`;
const S=[
 `<div class="mid">${`<div class="an" data-d="0.100">${f('g4',{},640,1000,'data-z="1"')}</div>`}<div class="cap an" data-d="1.200">No camera. No actors. No studio.</div></div>`,
 `<div class="mid"><div class="mzb an" data-d="0">${mz}</div><h1 class="an" data-d=".4">6 building blocks</h1><div class="six">${[1,2,3,4,5,6].map(k=>`<i class="an" data-d="${.8+k*.18}">${k}</i>`).join('')}</div></div>`,
 step(1,'Script')+`<div class="mid">${script}</div>`,
 step(1,'Script')+`<div class="mid"><div class="paper sm"><p>${L[2]}</p></div><div class="arr an" data-d=".2">↓</div><div class="an" data-d=".5">${f('g3',{},520,800)}</div></div>`,
 step(2,'Character sheet')+`<div class="mid"><div class="sh">${[[{},'Happy'],[{mood:'sad'},'Sad'],[{arm:'up'},'Waving']].map(([o,t],k)=>`<div class="an" data-d="${.7+k*.7}">${f('ele',o,300,560)}<span>${t}</span></div>`).join('')}</div></div>`,
 step(2,'Character sheet')+`<div class="mid"><div class="sh">${['g1','g3','g4'].map((g,k)=>`<div class="an" data-d="${.2+k*.45}">${f(g,{},300,560)}</div>`).join('')}</div><div class="ok an" data-d="1.900">Same character, every scene</div></div>`,
 step(3,'Storyboard')+`<div class="mid">${board()}</div>`,
 step(3,'Storyboard')+`<div class="mid">${board(1).replace(/data-d="0?\.?[0-9.]+"/g,m=>/1\.200/.test(m)?m:'data-d="-9"')}</div>`,
 step(4,'Animation')+`<div class="mid"><div class="phone">${f('g3',{},640,1100,'data-z="2"')}<div class="play" data-play="1"></div></div></div>`,
 step(5,'Voiceover')+`<div class="mid"><div class="paper sm"><p>${L[2]}</p></div><div class="wv">${Array.from({length:23},(_,k)=>`<i data-w="${k}"></i>`).join('')}</div><div class="two"><span class="an" data-d="2.600">Your voice</span><span class="an" data-d="3.500">An AI voice</span></div></div>`,
 step(6,'Edit')+`<div class="mid"><div class="phone">${f('g4',{},600,960,'data-z="2"')}<div class="cp an" data-d="2.700">Now they’re both happy.</div><div class="play" data-play="1"></div></div><div class="two"><span class="an" data-d=".9">Video</span><span class="an" data-d="1.700">Voice</span><span class="an" data-d="2.700">Captions</span></div></div>`,
 `<div class="mid"><div class="ls">${['Script','Character sheet','Storyboard','Animation','Voiceover','Edit'].map((t,k)=>`<div class="an" data-d="${[0,.7,1.6,2.4,3.1,3.8][k]}"><i>${k+1}</i>${t}</div>`).join('')}</div><div class="mzs an" data-d="4.300">${mz}</div></div>`];
fs.writeFileSync('v.html',`<!DOCTYPE html><meta charset="utf-8"><style>${css.replace(/animation:[^;}]*/g,'')}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#f3f4f0;font-family:Inter,Montserrat,sans-serif;color:#15171a;overflow:hidden;position:relative}
#s{position:absolute;inset:0}.hd{position:absolute;top:150px;left:80px;right:80px;display:flex;align-items:center;gap:32px}.hd i{width:112px;height:112px;border-radius:50%;background:#1f5fd1;color:#fff;font:900 62px Inter,Montserrat;display:flex;align-items:center;justify-content:center;font-style:normal}.hd b{font-size:88px;font-weight:900;letter-spacing:-3px}
.mid{position:absolute;inset:300px 80px 180px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:44px}.fr{border-radius:44px;overflow:hidden;box-shadow:0 18px 50px rgba(20,30,60,.18);background:#fff}.fr svg{width:100%;height:100%;display:block;transform-origin:50% 60%}
.cap{font-size:60px;font-weight:800;text-align:center}h1{font-size:104px;font-weight:900;letter-spacing:-4px}.six{display:flex;gap:28px}.six i{width:118px;height:118px;border-radius:32px;background:#1f5fd1;color:#fff;font:900 60px Inter,Montserrat;display:flex;align-items:center;justify-content:center}
.mzb svg,.mzb .mz{width:430px!important;height:452px!important}.mzs svg,.mzs .mz{width:230px!important;height:242px!important}
.paper{background:#fff;border-radius:44px;padding:70px 70px;width:920px;box-shadow:0 18px 50px rgba(20,30,60,.14)}.paper p{font-size:62px;line-height:1.35;font-weight:700;padding:24px 0;border-bottom:3px solid #e6e9ef}.paper p:last-child{border:0}.paper.sm{padding:36px 60px}.paper.sm p{text-align:center;padding:8px 0;color:#1f5fd1}
.arr{font-size:90px;font-weight:900;color:#1f5fd1;line-height:1}.sh{display:flex;gap:26px}.sh span{display:block;text-align:center;font-size:46px;font-weight:700;margin-top:20px}.ok{font-size:58px;font-weight:800;color:#1c8a4e;margin-top:20px}
.bd{display:grid;grid-template-columns:400px 400px;gap:34px}.bd>div{position:relative}.ring{position:absolute;inset:-12px;border:14px solid #e8902b;border-radius:54px}
.phone{position:relative;border:20px solid #15171a;border-radius:76px;overflow:hidden}.phone .fr{border-radius:50px;box-shadow:none}.play{position:absolute;left:40px;bottom:34px;height:12px;border-radius:6px;background:#fff;width:0}.cp{position:absolute;left:60px;right:60px;bottom:110px;background:rgba(0,0,0,.78);color:#fff;font-size:50px;font-weight:800;text-align:center;padding:22px;border-radius:22px}
.wv{display:flex;align-items:center;gap:14px;height:420px}.wv i{width:22px;border-radius:11px;background:#1f5fd1}.two{display:flex;gap:28px}.two span{background:#fff;border:4px solid #b9c9ea;color:#1f5fd1;font-size:50px;font-weight:800;padding:26px 44px;border-radius:30px}
.ls{width:860px}.ls div{display:flex;align-items:center;gap:36px;font-size:74px;font-weight:800;padding:24px 0;letter-spacing:-2px}.ls i{width:96px;height:96px;border-radius:50%;background:#1f5fd1;color:#fff;font:900 50px Inter,Montserrat;display:flex;align-items:center;justify-content:center}
#b{position:absolute;left:0;bottom:0;height:16px;background:#1f5fd1}</style><div id="s"></div><div id="b"></div><script>
var S=${JSON.stringify(S).replace(/<\//g,'<\\/')},cur=-1,T=window.TT||[];function setT(a){T=a}
function ease(x){x=Math.max(0,Math.min(1,x));var c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}
function render(t){var k=0;while(k<T.length-2&&t>=T[k+1])k++;var u=t-T[k],d=T[k+1]-T[k],s=document.getElementById('s');if(k!==cur){s.innerHTML=S[k];cur=k}
 s.querySelectorAll('.an').forEach(function(e){var x=(u-(+e.dataset.d))/.38;e.style.opacity=Math.max(0,Math.min(1,x*2));e.style.transform='translateY('+(1-Math.min(1,Math.max(0,x)))*40+'px) scale('+(.9+.1*ease(x))+')'});
 s.querySelectorAll('[data-z] svg').forEach(function(e){var p=u/d;e.style.transform='scale('+(1.04+.12*p)+') rotate('+(Math.sin(u*2.2)*1.1)+'deg) translateY('+(-Math.abs(Math.sin(u*3.6))*1.2)+'%)'});
 s.querySelectorAll('[data-play]').forEach(function(e){e.style.width=(u/d*86)+'%'});
 s.querySelectorAll('[data-w]').forEach(function(e){var w=+e.dataset.w;e.style.height=(50+Math.abs(Math.sin(u*7+w*.9)*Math.cos(u*3.1+w*.5))*330)+'px'});
 document.getElementById('b').style.width=(t/T[T.length-1]*100)+'%'}</script>`);
