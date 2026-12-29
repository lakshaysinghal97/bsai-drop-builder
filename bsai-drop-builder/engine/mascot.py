# New guide mascot (Draft 124): original, glossy, animated. Same 80x84 viewBox as the old character.
MASCOT_SVG = ('<svg viewBox="0 0 80 84" class="mz" aria-hidden="true"><defs>'
 '<radialGradient id="mzb" cx="35%" cy="28%" r="80%"><stop offset="0" stop-color="#A99BFF"/><stop offset=".5" stop-color="#5E5CF2"/><stop offset="1" stop-color="#3122B3"/></radialGradient>'
 '<radialGradient id="mzg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF7CC"/><stop offset=".45" stop-color="#FFD84A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD84A" stop-opacity="0"/></radialGradient>'
 '<linearGradient id="mzf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E6ECFF"/></linearGradient></defs>'
 '<ellipse class="mz-shadow" cx="40" cy="81" rx="17" ry="2.8" fill="#15171a" opacity=".14"/>'
 '<g class="mz-body">'
 '<g class="mz-ant"><path d="M40 21 Q40.5 13 44.5 8.5" stroke="#5E5CF2" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
 '<circle class="mz-glow" cx="45" cy="7.5" r="7.5" fill="url(#mzg)"/><circle cx="45" cy="7.5" r="3.1" fill="#FFD84A"/><circle cx="44" cy="6.5" r="1" fill="#fff"/></g>'
 '<g class="mz-armL"><ellipse cx="15.5" cy="53" rx="4.8" ry="7.5" fill="#4643DB" transform="rotate(22 15.5 53)"/></g>'
 '<g class="mz-armR"><ellipse cx="64.5" cy="49" rx="4.8" ry="7.5" fill="#4643DB" transform="rotate(-28 64.5 49)"/></g>'
 '<ellipse cx="32" cy="76.5" rx="5.6" ry="3" fill="#2A1D9E"/><ellipse cx="48" cy="76.5" rx="5.6" ry="3" fill="#2A1D9E"/>'
 '<rect x="16" y="20" width="48" height="56" rx="24" fill="url(#mzb)"/>'
 '<ellipse cx="28" cy="29" rx="9" ry="4.6" fill="#fff" opacity=".38" transform="rotate(-28 28 29)"/>'
 '<rect x="21.5" y="34" width="37" height="25" rx="12.5" fill="url(#mzf)"/>'
 '<g class="mz-eyes"><ellipse cx="33" cy="45.5" rx="3.7" ry="4.7" fill="#15171a"/><ellipse cx="47" cy="45.5" rx="3.7" ry="4.7" fill="#15171a"/>'
 '<circle cx="34.4" cy="43.6" r="1.35" fill="#fff"/><circle cx="48.4" cy="43.6" r="1.35" fill="#fff"/></g>'
 '<ellipse cx="27" cy="52" rx="2.7" ry="1.6" fill="#FF8FB1" opacity=".85"/><ellipse cx="53" cy="52" rx="2.7" ry="1.6" fill="#FF8FB1" opacity=".85"/>'
 '<path d="M36.8 52 Q40 55.4 43.2 52" stroke="#15171a" stroke-width="1.9" fill="none" stroke-linecap="round"/>'
 '</g></svg>')
MASCOT_CSS = '''
  /* ===== guide mascot (Draft 124) ===== */
  .mz{overflow:visible}
  .mz .mz-body{animation:mzhop 3.2s cubic-bezier(.3,.7,.4,1) infinite;transform-origin:40px 78px}
  @keyframes mzhop{0%{transform:translateY(0) scale(1,1)}6%{transform:translateY(0) scale(1.06,.93)}14%{transform:translateY(-9px) scale(.95,1.06)}24%{transform:translateY(0) scale(1.05,.95)}30%{transform:translateY(0) scale(1,1)}62%{transform:translateY(-3px)}100%{transform:translateY(0)}}
  .mz .mz-shadow{animation:mzsh 3.2s cubic-bezier(.3,.7,.4,1) infinite;transform-origin:40px 81px}
  @keyframes mzsh{0%,30%,100%{transform:scaleX(1);opacity:.14}14%{transform:scaleX(.7);opacity:.07}62%{transform:scaleX(.88);opacity:.1}}
  .mz .mz-eyes{animation:mzblink 4.4s infinite;transform-origin:40px 45.5px}
  @keyframes mzblink{0%,91%,97%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
  .mz .mz-glow{animation:mzglow 1.7s ease-in-out infinite;transform-origin:45px 7.5px}
  @keyframes mzglow{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.45);opacity:.55}}
  .mz .mz-ant{animation:mzant 3.2s ease-in-out infinite;transform-origin:40px 21px}
  @keyframes mzant{0%,100%{transform:rotate(0)}18%{transform:rotate(-10deg)}36%{transform:rotate(7deg)}}
  .mz .mz-armR{animation:mzwave 1.3s ease-in-out infinite;transform-origin:60px 55px}
  @keyframes mzwave{0%,100%{transform:rotate(0)}50%{transform:rotate(-26deg)}}
  .mz .mz-armL{animation:mzarm 3.2s ease-in-out infinite;transform-origin:19px 55px}
  @keyframes mzarm{0%,100%{transform:rotate(0)}14%{transform:rotate(14deg)}}
  @media (prefers-reduced-motion:reduce){.mz *{animation:none!important}}
  .body{overflow-x:hidden}
'''
