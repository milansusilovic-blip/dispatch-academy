/* ===== 1.5.0: Africa Pro — "SOON" circle on the map + early-list sign-up (sent by the player's own email app) ===== */
const AFP=/*AFP*/[]/*AFP_END*/;
const AF_MAIL='office@panonia-games.com';
const afOn=()=>{try{return localStorage.getItem('pd-af-list')==='1'}catch(e){return false}};
let AFSEL=new Set(['buy']);
const AFI=[['buy','Buy from Africa'],['sell','Sell in Africa'],['food','Coffee & cocoa'],['tex','Fashion & textiles']];
function afPath(){return AFP.map(p=>'M'+p.map(([x,y])=>{const q=cnP(x,y);return q[0].toFixed(1)+','+q[1].toFixed(1)}).join('L')+'Z').join('')}
function afSvg(w,h){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;AFP.forEach(p=>p.forEach(([x,y])=>{x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}));
 const s=Math.min(w/(x1-x0),h/(y1-y0))*.95,ox=(w-(x1-x0)*s)/2,oy=(h-(y1-y0)*s)/2;
 const d=AFP.map(p=>'M'+p.map(([x,y])=>(ox+(x-x0)*s).toFixed(1)+','+(oy+(y1-y)*s).toFixed(1)).join('L')+'Z').join('');
 return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" class="af-map"><path d="${d}" class="af-mg"/><path d="${d}" class="af-ml"/></svg>`}
function afGlow(){const sv=$('#map');if(!sv||!S)return;let g=$('#afGlow');
 if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='afGlow';g.innerHTML=`<path d="${afPath()}" class="af-g1"/><path d="${afPath()}" class="af-g2"/>`}
 const st=$('#bxStars');if(st)sv.insertBefore(g,st);else if(g.parentNode!==sv)sv.appendChild(g)}
function afMarker(){const g=$('#bxStars');if(!g)return;const old=g.querySelector('.bx-star.af');if(old)old.remove();
 const [x,y]=cnP(21,4),on=afOn();
 g.insertAdjacentHTML('beforeend',`<g class="bx-star af${on?' own':''}" data-x="${x}" data-y="${y}" data-k="af"><circle r="21" class="af-ring"/><circle r="17" class="bxs-c af-c"/><text y="6.5" class="bxs-i">🌍</text><g transform="translate(0,30)"><rect x="-60" y="-9" width="120" height="17" rx="8.5" class="bxs-p"/><text y="3.5" class="bxs-t">${on?'✓ On the list':'SOON · Africa Pro'}</text></g></g>`)}
{const _b=bxStars;bxStars=function(){_b.apply(this,arguments);try{afMarker();afGlow();bxStarsScale()}catch(e){}}}
{const _t=bxStarTap;bxStarTap=function(k){if(k==='af')return afOpen();return _t.apply(this,arguments)}}
function afChip(k){if(AFSEL.has(k))AFSEL.delete(k);else AFSEL.add(k);document.querySelectorAll('.af-chips b').forEach(b=>b.classList.toggle('on',AFSEL.has(b.dataset.k)))}
function afOpen(){const on=afOn();
 modal(`<div class="af"><div class="af-hero" style="background-image:linear-gradient(180deg,#0b163010 0%,#0b163000 40%,#0b1630f2 100%),url(${PWCP.af_capetown})">
 <span class="af-badge">COMING SOON</span><button class="sm af-x" onclick="IA.closeM()">✕</button><div class="af-hm">${afSvg(104,114)}</div>
 <div class="af-ht"><small>🌍 NEW COUNTRY PRO</small><h2>Africa Pro</h2></div></div>
 <div class="af-pr"><b>$14.99</b><span>the whole of Africa · one-time</span></div>
 <div class="af-mini"><div style="background-image:url(${PWCP.port})"><span>⚓ Big ports</span></div><div style="background-image:url(${PWCP.beans})"><span>☕ Coffee &amp; cocoa</span></div><div style="background-image:url(${PWCP.af_capetown})"><span>🏢 Sell in Africa</span></div></div>
 ${on?`<div class="af-ok"><b>✓ You're on the list!</b><span>We'll email you the day Africa Pro opens.</span></div><button class="pri" style="width:100%;margin-top:10px" onclick="IA.closeM()">▶ Back to my game</button>`:
 `<div class="af-form"><h4>🔔 Tell me when it launches</h4><div class="af-q">What do you want to learn?</div>
 <div class="af-chips">${AFI.map(([k,t])=>`<b data-k="${k}" class="${AFSEL.has(k)?'on':''}" onclick="IA.afChip('${k}')">${t}</b>`).join('')}</div>
 <div class="tip" style="font-size:11.5px;margin-top:8px">🔒 “Notify me” opens your own email app with a message to <b>${AF_MAIL}</b> — nothing is sent until you press send there. We use it only to tell you when Africa Pro opens. We don't share it or use it for ads. The game itself does not collect or store your email.</div></div>
 <button class="pri" style="width:100%;margin-top:10px" onclick="IA.afSend()">🔔 Notify me</button>
 <button style="width:100%;margin-top:8px" onclick="IA.closeM()">Not now</button>`}
 <p class="af-fine">Planned price. No payment now. Learning game · Game money only</p></div>`)}
function afSend(){const lab=AFI.filter(([k])=>AFSEL.has(k)).map(x=>x[1]);
 const body='Please let me know when Africa Pro opens.\n\nI want to learn: '+(lab.join(', ')||'—')+'\nI play from: '+((S&&S.country)||st.country||'—')+'\n\n—\nSent from Panonia Dropshipping';
 const url='mailto:'+AF_MAIL+'?subject='+encodeURIComponent('Africa Pro — notify me')+'&body='+encodeURIComponent(body);
 try{localStorage.setItem('pd-af-list','1')}catch(e){}
 try{window.location.href=url}catch(e){}
 try{bxStars()}catch(e){}
 setTimeout(()=>modal(`<div class="af"><div class="af-done"><div class="af-tick">✓</div><h2>You're on the list!</h2><p class="mut">Your email app should open now with the message ready — press send there. We'll email you the day <b>Africa Pro</b> opens.</p><p class="mut" style="margin-top:6px">If nothing opened, write to <b>${AF_MAIL}</b>.</p>
 <button class="pri" style="width:100%;margin-top:12px" onclick="IA.closeM()">▶ Back to my game</button></div></div>`),400)}
function afCard(){const on=afOn();return `<div class="af-card" onclick="IA.bxShopClose();IA.afOpen()"><div class="af-cp" style="background-image:linear-gradient(90deg,#0b1630e6 0%,#0b163066 60%,#0b163000),url(${PWCP.af_capetown})"><span class="af-badge" style="position:static;align-self:flex-start">${on?'✓ ON THE LIST':'COMING SOON'}</span><b>🌍 Africa Pro</b><small>The whole of Africa · $14.99</small></div><span class="af-cb">${on?'✓':'🔔 Notify me'}</span></div>`}
{const _s=bxShopHTML;bxShopHTML=function(){let h=_s.apply(this,arguments);if(BXTAB==='pro'){const m='<div class="bx-pro-h" style="margin-top:12px">';const i=h.indexOf(m);if(i>0)h=h.slice(0,i)+afCard()+h.slice(i)}return h}}
