// Cartoon office worker + scenes, drawn as SVG (viewBox 180x320). Runs in the page (live previews) and in node (build).
function guy(o){
  o=Object.assign({hair:'curly',glasses:1,shirt:'#E9A93A',shirt2:'#C98717',bag:1,mood:'happy',pose:'stand',beard:0},o||{});
  var sk='#C98A5E',sk2='#B27549',hr='#1d1512',s=o.shirt,d=o.shirt2,x='';
  // legs
  x+='<path d="M76 246 L74 300" stroke="#27324f" stroke-width="19" stroke-linecap="round"/><path d="M104 246 L106 300" stroke="#27324f" stroke-width="19" stroke-linecap="round"/><ellipse cx="71" cy="309" rx="15" ry="7" fill="#fff"/><ellipse cx="109" cy="309" rx="15" ry="7" fill="#fff"/>';
  // body
  var arm=function(p){return '<path d="'+p+'" stroke="'+d+'" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'};
  var hand=function(cx,cy){return '<circle cx="'+cx+'" cy="'+cy+'" r="9" fill="'+sk+'"/>'};
  var body='<path d="M60 184 Q62 168 90 168 Q118 168 120 184 L124 250 Q90 260 56 250Z" fill="'+s+'"/><path d="M78 168 L90 184 L102 168Z" fill="'+sk+'"/><path d="M78 167 L90 184 L82 190 L72 171Z M102 167 L90 184 L98 190 L108 171Z" fill="'+d+'"/><path d="M90 186 V252" stroke="'+d+'" stroke-width="2"/>';
  if(o.check) body+='<g stroke="#fff" stroke-opacity=".45" stroke-width="2.5"><path d="M60 200H121M59 218H123M58 236H124M72 172V252M108 172V252"/></g>';
  var bag=o.bag===1?'<path d="M66 172 L118 236" stroke="#6b3f22" stroke-width="5"/><rect x="104" y="226" width="30" height="24" rx="6" fill="#8a5330"/><path d="M104 236h30" stroke="#6b3f22" stroke-width="2"/>':(o.bag===2?'<path d="M68 172V222M112 172V222" stroke="#c4322c" stroke-width="8" stroke-linecap="round"/>':'');
  if(o.bag===2) x+='<rect x="48" y="172" width="84" height="66" rx="18" fill="#d9413a"/>';
  var P={stand:[['M64 184 Q48 206 52 232',52,238],['M116 184 Q132 206 128 232',128,238]],
   phone:[['M64 184 Q44 210 58 214',62,212],['M116 184 Q146 196 134 168',133,162]],
   cheer:[['M64 184 Q40 170 38 138',38,130],['M116 184 Q136 200 140 178',141,172]],
   hold:[['M64 184 Q48 212 74 218',76,218],['M116 184 Q132 212 106 218',104,218]],
   save:[['M64 184 Q48 206 54 230',55,236],['M116 184 Q138 190 140 206',140,212]]}[o.pose];
  x+=arm(P[0][0])+hand(P[0][1],P[0][2])+body+bag;
  var front=arm(P[1][0])+hand(P[1][1],P[1][2]);
  if(o.pose==='hold') front=arm(P[0][0])+front;
  if(o.pose==='phone') front+='<rect x="122" y="132" width="20" height="34" rx="4" fill="#15171a" transform="rotate(8 132 149)"/><rect x="124.500" y="136" width="15" height="25" rx="2" fill="#9fd0ff" transform="rotate(8 132 149)"/>';
  if(o.pose==='cheer') front+='<rect x="132" y="140" width="19" height="32" rx="4" fill="#15171a"/><rect x="134.500" y="144" width="14" height="23" rx="2" fill="#a6f0c0"/>';
  // head
  var h='<rect x="80" y="150" width="20" height="24" rx="9" fill="'+sk2+'"/>';
  if(o.hair==='long') h+='<path d="M50 112 Q46 66 90 64 Q134 66 130 112 L131 142 Q126 150 118 144 L62 144 Q54 150 49 142Z" fill="'+hr+'"/>';
  h+='<circle cx="54" cy="122" r="8" fill="'+sk2+'"/><circle cx="126" cy="122" r="8" fill="'+sk2+'"/><rect x="55" y="78" width="70" height="80" rx="34" fill="'+sk+'"/>';
  if(o.hair==='curly') h+='<g fill="'+hr+'"><circle cx="60" cy="92" r="10"/><circle cx="64" cy="79" r="12"/><circle cx="77" cy="71" r="13"/><circle cx="92" cy="68" r="14"/><circle cx="107" cy="72" r="13"/><circle cx="117" cy="81" r="12"/><circle cx="121" cy="93" r="9"/><circle cx="84" cy="82" r="11"/><circle cx="100" cy="82" r="11"/></g>';
  if(o.hair==='short') h+='<path d="M55 102 Q52 66 90 64 Q128 66 125 102 Q118 86 104 84 Q80 88 62 84 Q56 92 55 102Z" fill="'+hr+'"/>';
  if(o.hair==='long') h+='<path d="M54 108 Q56 70 90 68 Q124 70 126 108 Q112 84 90 84 Q66 86 54 108Z" fill="'+hr+'"/>';
  var ey=118,big=o.mood==='shock';
  h+='<ellipse cx="76" cy="'+ey+'" rx="'+(big?7:5.500)+'" ry="'+(big?9:7)+'" fill="'+(big?'#fff':'#1a1412')+'"/><ellipse cx="104" cy="'+ey+'" rx="'+(big?7:5.500)+'" ry="'+(big?9:7)+'" fill="'+(big?'#fff':'#1a1412')+'"/>';
  if(big) h+='<circle cx="77" cy="119" r="3.600" fill="#1a1412"/><circle cx="105" cy="119" r="3.600" fill="#1a1412"/>';
  else h+='<circle cx="78" cy="115.500" r="1.900" fill="#fff"/><circle cx="106" cy="115.500" r="1.900" fill="#fff"/>';
  var br=big?'M67 100 Q76 94 84 99 M96 99 Q104 94 113 100':(o.mood==='sad'?'M68 107 Q76 100 84 102 M96 102 Q104 100 112 107':'M68 105 Q76 100 84 104 M96 104 Q104 100 112 105');
  h+='<path d="'+br+'" stroke="'+hr+'" stroke-width="4" fill="none" stroke-linecap="round"/>';
  if(o.glasses) h+='<g fill="#fff" fill-opacity=".18" stroke="#17181c" stroke-width="3.200"><circle cx="76" cy="118" r="13"/><circle cx="104" cy="118" r="13"/><path d="M89 116 h2" /><path d="M63 116 L56 113 M117 116 L124 113" fill="none"/></g>';
  h+='<path d="M88 126 Q86 133 92 133" stroke="'+sk2+'" stroke-width="3" fill="none" stroke-linecap="round"/>';
  if(o.beard) h+='<path d="M74 140 Q82 133 90 137 Q98 133 106 140 Q98 145 90 141 Q82 145 74 140Z" fill="'+hr+'"/>';
  h+= big?'<ellipse cx="90" cy="145" rx="7" ry="8" fill="#5a1f1c"/>' : (o.mood==='sad'?'<path d="M81 147 Q90 140 99 147" stroke="#5a1f1c" stroke-width="3.200" fill="none" stroke-linecap="round"/>' : (o.beard?'<path d="M83 146 Q90 151 97 146" stroke="#5a1f1c" stroke-width="3" fill="none" stroke-linecap="round"/>':'<path d="M78 139 Q90 155 102 139 Z" fill="#fff" stroke="#5a1f1c" stroke-width="2.500" stroke-linejoin="round"/>'));
  h+='<ellipse cx="66" cy="136" rx="5" ry="3" fill="#e8836a" opacity=".5"/><ellipse cx="114" cy="136" rx="5" ry="3" fill="#e8836a" opacity=".5"/>';
  return x+h+front;
}
var BG={
 room:'<rect width="180" height="320" fill="#3b3560"/><rect y="262" width="180" height="58" fill="#2a2547"/><rect x="14" y="40" width="50" height="62" rx="5" fill="#20264a"/><circle cx="48" cy="58" r="8" fill="#ffe9a8"/><path d="M39 40V102M14 71H64" stroke="#5a5388" stroke-width="3"/><circle cx="152" cy="96" r="46" fill="#ffc96b" opacity=".22"/><path d="M138 84h28l-6-22h-16z" fill="#ffd27a"/><rect x="150" y="84" width="4" height="178" fill="#6d6596"/>',
 office:'<rect width="180" height="320" fill="#d9ecfb"/><rect y="264" width="180" height="56" fill="#b9cfdf"/><rect x="8" y="28" width="164" height="112" rx="6" fill="#fff6d8"/><path d="M8 140V96h22V78h24v28h18V66h26v40h20V84h24v24h30v32z" fill="#bcd3e6"/><path d="M62 28V140M118 28V140" stroke="#fff" stroke-width="5"/><rect x="0" y="214" width="42" height="7" fill="#8d6e53"/><rect x="6" y="184" width="30" height="24" rx="3" fill="#3a4250"/><rect x="146" y="226" width="22" height="34" rx="4" fill="#d2714b"/><path d="M157 226 Q140 200 146 186 M157 226 Q158 196 160 182 M157 226 Q172 204 172 192" stroke="#2f8f5b" stroke-width="6" fill="none" stroke-linecap="round"/>',
 door:'<rect width="180" height="320" fill="#f3d9c2"/><rect y="268" width="180" height="52" fill="#c99f7c"/><rect x="28" y="34" width="124" height="234" rx="5" fill="#2f7a72"/><rect x="42" y="50" width="42" height="80" rx="4" fill="#276860"/><rect x="96" y="50" width="42" height="80" rx="4" fill="#276860"/><rect x="42" y="150" width="96" height="100" rx="4" fill="#276860"/><circle cx="142" cy="158" r="5" fill="#ffd27a"/>',
 sofa:'<rect width="180" height="320" fill="#26304f"/><rect y="258" width="180" height="62" fill="#1b2440"/><circle cx="24" cy="180" r="90" fill="#5fa8ff" opacity=".18"/><rect x="118" y="36" width="46" height="34" rx="3" fill="#36436b"/><rect x="6" y="176" width="168" height="78" rx="22" fill="#7b4fa3"/><rect x="0" y="206" width="180" height="66" rx="18" fill="#8d5fb8"/>',
 desk:'<rect width="180" height="320" fill="#fdeccc"/><circle cx="142" cy="60" r="30" fill="#ffd76a"/><rect x="96" y="22" width="76" height="92" rx="5" fill="none" stroke="#fff" stroke-width="6"/><path d="M134 22V114M96 68H172" stroke="#fff" stroke-width="4"/><rect y="252" width="180" height="68" fill="#b98558"/>',
 street:'<rect width="180" height="320" fill="#bfe3ff"/><rect x="0" y="96" width="50" height="170" fill="#f0a57a"/><rect x="50" y="66" width="56" height="200" fill="#f7cf83"/><rect x="106" y="110" width="74" height="156" fill="#c9a5dd"/><g fill="#fff" opacity=".8"><rect x="10" y="114" width="12" height="16"/><rect x="30" y="114" width="12" height="16"/><rect x="60" y="86" width="13" height="18"/><rect x="84" y="86" width="13" height="18"/><rect x="120" y="128" width="14" height="16"/><rect x="150" y="128" width="14" height="16"/></g><path d="M0 196h180v14H0z" fill="#e8572b"/><rect y="266" width="180" height="54" fill="#8a93a3"/><path d="M10 294h36M72 294h36M134 294h36" stroke="#fff" stroke-width="5"/>',
 plain:'<rect width="180" height="320" fill="#e9ebf1"/><ellipse cx="90" cy="312" rx="56" ry="8" fill="#15171a" opacity=".12"/>'};
var bagS=function(x,y,w,h){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="3" fill="#c79461"/><path d="M'+(x+w*.3)+' '+y+' q'+(w*.2)+' -12 '+(w*.4)+' 0" stroke="#8f6238" stroke-width="3" fill="none"/>'};
var box=function(x,y,w,h){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="3" fill="#d6a56f"/><rect x="'+(x+w*.42)+'" y="'+y+'" width="'+(w*.16)+'" height="'+h+'" fill="#efcf9f"/>'};
var NEAR='translate(-47 -80) scale(1.52)';
var SC={
 1:function(o){return BG.room+'<g transform="'+NEAR+'">'+guy(Object.assign({pose:'phone',mood:'shock'},o))+'</g>'},
 2:function(o){return BG.office+'<g transform="translate(0 -14)">'+guy(Object.assign({pose:'cheer'},o))+'</g>'},
 3:function(o){return BG.door+guy(Object.assign({pose:'hold'},o))+bagS(58,172,36,42)+bagS(88,180,32,36)},
 4:function(o){return BG.sofa+'<g transform="translate(0 -8)">'+guy(Object.assign({mood:'sad'},o))+'</g><rect x="0" y="236" width="180" height="84" fill="#8d5fb8"/>'+box(6,226,46,38)+box(120,218,54,46)+box(44,250,50,40)+box(92,258,44,34)+box(0,270,46,40)+box(136,268,44,42)},
 5:function(o){return BG.desk+guy(Object.assign({pose:'save'},o))+'<rect y="252" width="180" height="68" fill="#b98558"/><rect y="252" width="180" height="7" fill="#d3a071"/><rect x="118" y="222" width="46" height="54" rx="9" fill="#e6f5ff" opacity=".75"/><rect x="122" y="240" width="38" height="33" rx="6" fill="#f2b632"/><g fill="#ffd96b" stroke="#c98d12" stroke-width="1.500"><circle cx="131" cy="244" r="6"/><circle cx="146" cy="242" r="6"/><circle cx="139" cy="254" r="6"/><circle cx="152" cy="256" r="6"/></g><rect x="121" y="216" width="40" height="8" rx="3" fill="#a9c4d6"/><circle cx="140" cy="206" r="6" fill="#ffd96b" stroke="#c98d12" stroke-width="1.500"/>'},
 6:function(){return '<rect width="180" height="320" fill="#f6e3cd"/><g stroke="#ecd2b4" stroke-width="2"><path d="M0 80H180M0 160H180M0 240H180M60 0V320M120 0V320"/></g><rect x="86" y="214" width="16" height="106" rx="8" fill="#2b2f38"/><circle cx="92" cy="150" r="72" fill="#2b2f38"/><circle cx="92" cy="150" r="60" fill="#e2762a"/><g fill="#f7c948"><circle cx="70" cy="130" r="11"/><circle cx="112" cy="126" r="9"/><circle cx="104" cy="172" r="12"/><circle cx="66" cy="172" r="8"/></g><g fill="#4d9d4a"><circle cx="90" cy="112" r="6"/><circle cx="124" cy="154" r="6"/><circle cx="82" cy="152" r="6"/><circle cx="90" cy="194" r="5"/></g><path d="M118 142 L160 78" stroke="#8a5a35" stroke-width="9" stroke-linecap="round"/><ellipse cx="112" cy="150" rx="15" ry="11" fill="#a06b40" transform="rotate(-50 112 150)"/><path d="M190 30 Q170 66 158 84" stroke="#C98A5E" stroke-width="26" stroke-linecap="round" fill="none"/><path d="M-8 268 Q26 246 40 216" stroke="#C98A5E" stroke-width="24" stroke-linecap="round" fill="none"/>'},
 7:function(){return '<rect width="180" height="320" fill="#151a3c"/><g fill="#fff"><circle cx="24" cy="40" r="2"/><circle cx="60" cy="84" r="1.500"/><circle cx="150" cy="36" r="2"/><circle cx="118" cy="62" r="1.500"/><circle cx="22" cy="220" r="2"/><circle cx="158" cy="250" r="2"/><circle cx="90" cy="28" r="1.500"/><circle cx="40" cy="280" r="1.500"/></g><circle cx="92" cy="156" r="54" fill="#e6b565"/><path d="M42 136 Q92 156 142 134 M39 162 Q92 184 145 160" stroke="#c98f3f" stroke-width="9" fill="none"/><ellipse cx="92" cy="156" rx="84" ry="19" fill="none" stroke="#f3dca8" stroke-width="7" transform="rotate(-16 92 156)"/><path d="M42 136 A54 54 0 0 1 142 136" fill="#e6b565"/>'},
 8:function(){return BG.office+'<g transform="translate(-40 -60) scale(1.45)">'+guy({hair:'short',glasses:0,shirt:'#4b7bd6',shirt2:'#3560b4',bag:0})+'</g><rect x="84" y="250" width="12" height="70" fill="#2b2f38"/><rect x="76" y="222" width="28" height="40" rx="13" fill="#2b2f38"/>'},
 0:function(o){return BG.plain+guy(o)}
};
function pic(n,o,vb){return '<svg class="art" viewBox="'+(vb||'0 0 180 320')+'" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'+SC[n](o||{})+'</svg>'}
function scene(bg,o,vb){return '<svg class="art" viewBox="'+(vb||'0 0 180 320')+'" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'+BG[bg]+guy(o||{})+'</svg>'}
if(typeof module!=='undefined') module.exports={guy:guy,BG:BG,pic:pic,scene:scene,SC:SC};
