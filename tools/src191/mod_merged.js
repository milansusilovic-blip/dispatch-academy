
/* ===== 1.9.0: Level 2 → All levels offer · Shop packs (All levels + Everything) · Custom Version: contact field + in-game reply ===== */
(function(){
try{const X=__UGTR__;for(const l in X)TXD[l]=Object.assign(TXD[l]||{},X[l])}catch(e){}
Object.assign(BST,__UGBST__);
try{for(const l in TXD){const v=TXD[l]['💬 Write to us'];if(v&&!TXD[l]['💬 Write us'])TXD[l]['💬 Write us']=v}}catch(e){}
try{const w=document.getElementById('p17wb');if(w&&w.textContent.trim()==='💬 Write to us')w.textContent='💬 Write us'}catch(e){}
BXI.every={id:'pd_everything',price:'$34.99',sec:'offers',ic:'💎'};
const EVIMG='data:image/jpeg;base64,__CONT__',SHIPIMG='data:image/jpeg;base64,__SHIP__';
const EV_ITEMS=['of_all','mk_all','mk_kr','mk_jp','mk_br','mk_flow','mk_nl','mk_yacht','mk_car','mk_veh','mk_fall','mk_sea','mk_tech','af','mk_iball','mk_ceall','mk_odall','mapw','off_mod','off_big','fleet','wh2','bigwh'];
const ph=k=>{try{return (typeof PWCP!=='undefined'&&PWCP[k])||''}catch(e){return ''}};
const num=p=>{const m=String(p||'').replace(',','.').match(/(\d+(?:\.\d+)?)/);return m?+m[1]:NaN};
const usd=p=>/^\s*(US)?\$/.test(String(p||''));

/* ---- Everything pack ---- */
const _bg=bxGrant;
bxGrant=function(k,silent){if(k!=='every')return _bg.apply(this,arguments);
 if(OWN.every){if(!silent)toast('💎 '+bxS('every'));return}
 OWN.every=true;saveOwn();try{grant('all',true)}catch(e){}
 EV_ITEMS.forEach(x=>{try{if(BXI[x]&&!OWN[x])_bg(x,true)}catch(e){}});OWN.every=true;saveOwn();
 if(!silent){try{closeM()}catch(e){}toast('💎 '+bxS('every')+' ✓')}
 try{if(S&&!titleOn())render()}catch(e){}try{upgBtn()}catch(e){}try{if(document.querySelector('#bxShop.on'))bxShop()}catch(e){}};
window.PDUnlock=(f=>function(id){if(id===BXI.every.id){bxGrant('every',true);return}return f(id)})(window.PDUnlock);
(function evNative(){try{if(typeof BXNP==='undefined'||!BXNP)return;BXNP.getProducts({productIdentifiers:[BXI.every.id],productType:'inapp'}).then(r=>{(r&&r.products||[]).forEach(p=>{if(p.priceString)BXPR[p.identifier]=p.priceString})}).catch(()=>{})}catch(e){}})();

/* ---- Shop: two packs at the top of Levels ---- */
const LV4=['l2','l3','l4','usa'];
function allStrike(){let s=0;for(const k of LV4){if(has(k))continue;const p=priceOf(k);if(!usd(p))return '';s+=num(p)}return s>0?'$'+s.toFixed(2):''}
function ugPacks(){const allOwn=!!OWN.all||LV4.every(k=>has(k)),evOwn=!!OWN.every,st=allStrike(),pa=priceOf('all');
 const strike=st&&usd(pa)&&num(st)>num(pa)?`<s>${st}</s>`:'';
 return `<div class="ugx-pk">
 <div class="ug-pk${allOwn?' own':''}" onclick="IA.ugBuyAll()"><div class="ug-ph" style="background-image:url(${SHIPIMG})"><span class="ug-tag pop">Most popular</span></div>
  <div class="ug-b"><div class="ug-n">All levels bundle</div><div class="ug-d">Levels 2–5 · own brand, big store, USA online sale</div>
  <div class="ug-pr">${allOwn?'<span class="ug-own">Owned</span>':`<span><b>${pa}</b>${strike}</span><span class="ug-btn">Buy</span>`}</div></div></div>
 <div class="ug-pk best${evOwn?' own':''}" onclick="IA.ugEvery()"><div class="ug-ph" style="background-image:url(${EVIMG})"><span class="ug-tag val">Best value</span></div>
  <div class="ug-b"><div class="ug-n">Everything pack</div><div class="ug-d">All levels + every country, market and industry pack + all style items</div>
  <div class="ug-pr">${evOwn?'<span class="ug-own">Owned</span>':`<span><b>${bxPrice('every')}</b></span><span class="ug-btn">Buy</span>`}</div></div></div>
 <p class="ug-f">One-time purchase · no subscription · game money only</p></div>`}
const _sh=bxShopHTML;
bxShopHTML=function(){const h=_sh.apply(this,arguments);if(BXTAB!=='levels'||(OWN.every&&(OWN.all||LV4.every(k=>has(k)))))return h;let i=h.indexOf('<div class="of-strip">');if(i<0)i=h.indexOf('<div class="bx-cards">');if(i<0)return h;
 const t=document.createElement('template');t.innerHTML=h.slice(0,i)+ugPacks()+h.slice(i);
 t.content.querySelectorAll('.of-c.all,#lv_all').forEach(n=>n.remove());
 t.content.querySelectorAll('.of-strip').forEach(n=>{if(!n.querySelector('.of-c'))n.remove()});
 return t.innerHTML};
const allOwned=()=>!!OWN.all||LV4.every(k=>has(k));
function ugBuyAll(){if(allOwned()&&OWN.every){toast(bxS('owned'));return}evOffer(OWN.every||allOwned()?'every':'all')}
function ugEvery(){if(OWN.every){toast(bxS('owned'));return}evOffer('every')}
let EVSEL='every';
function evOffer(sel){EVSEL=OWN.every?'all':(allOwned()?'every':(sel||'every'));try{bxShopClose()}catch(e){}
 let el=document.getElementById('evOf');if(!el){el=document.createElement('div');el.id='evOf';document.body.appendChild(el)}
 const pe=bxPrice('every'),pa=priceOf('all'),fine=(typeof PLATFORM!=='undefined'&&PLATFORM==='android')?'One-time · no subscription · game money only · paid via Google Play':'One-time · no subscription · game money only · paid via Apple';
 const plan=(k,ic,name,pr,sub,own)=>`<div class="ev-plan${EVSEL===k?' on':''}${own?' own':''}" onclick="IA.evPick('${k}')">${k==='every'?'<span class="ev-pill">Best value</span>':''}<small>${ic} <span>${name}</span></small><b>${own?'✓':pr}</b><em>${sub}</em></div>`;
 el.innerHTML=`<div class="ev-bd" onclick="IA.evClose()"></div><div class="ev-sh"><div class="ev-hero" style="background-image:url(${EVIMG})"></div><button class="ev-x" onclick="IA.evClose()" aria-label="Close">✕</button>
 <div class="ev-in"><div class="ev-k">💎 <span>Everything pack</span></div><h2 class="ev-h"><span>The whole world</span><br><em>is yours to trade</em></h2>
 <div class="ev-f"><i>⭐</i><span>All levels · own brand, big store, USA</span></div><div class="ev-f"><i>🌍</i><span>Every country, market and industry pack</span></div><div class="ev-f"><i>✨</i><span>Every style item · yours forever</span></div>
 <div class="ev-plans">${plan('every','💎','Everything',pe,'all levels + all packs',!!OWN.every)}${plan('all','⭐','All levels',pa,'levels 2–5',allOwned())}</div>
 <button class="ev-go" onclick="IA.evGo()">${EVSEL==='every'?'Continue with Everything · '+pe:'Continue with All levels · '+pa}</button>
 <p class="ev-fine"><span>${fine}</span></p></div></div>`;
 if(!el.classList.contains('on')){const t=EVT=(EVT||0)+1;requestAnimationFrame(()=>{if(t===EVT)el.classList.add('on')})}}
let EVT=0;
function evPick(k){if((k==='every'&&OWN.every)||(k==='all'&&allOwned()))return;EVSEL=k;evOffer(k)}
function evClose(){EVT++;const el=document.getElementById('evOf');if(el){el.classList.remove('on');setTimeout(()=>{if(!el.classList.contains('on'))el.innerHTML=''},250)}}
function evGo(){const k=EVSEL;evClose();if(k==='every')bxBuy('every');else buy('all')}

/* ---- right after buying Level 2: calm All-levels offer (once) ---- */
const ugSeen=()=>{try{return localStorage.getItem('pd-ug-l2')==='1'}catch(e){return true}};
const ugMark=()=>{try{localStorage.setItem('pd-ug-l2','1')}catch(e){}};
function ugOffer(){if(OWN.all||OWN.every||LV4.every(k=>has(k)))return;const st=allStrike(),pa=priceOf('all');const left=['l3','l4','usa'].filter(k=>!has(k)).length;
 const save=st&&usd(pa)&&num(st)>num(pa)?'$'+(num(st)-num(pa)).toFixed(2):'';
 modal(`<div class="ugx"><div class="ug-hero" style="background-image:url(${ph('office')})"></div>
 <div class="ug-k">Level 2 unlocked</div><h2 class="ug-t">🎉 Scale Up is yours!</h2><p class="mut">Bigger orders and more products are open now.</p>
 ${left?`<div class="ug-box"><div class="ug-q">Want every level at once?</div><div class="ug-s">Levels 3, 4 and 5 in one purchase</div>${save?`<div class="ug-s good">You save ${save}</div>`:''}
 <div class="ug-pr"><span><b>${pa}</b>${save?`<s>${st}</s>`:''}</span><button class="ug-btn" onclick="IA.closeM();IA.ugBuyAll()">All levels</button></div></div>`:''}
 <button class="pri" style="width:100%;margin-top:12px" onclick="IA.closeM()">Start Level 2 ›</button>
 <p class="ug-f">One-time purchase · no subscription · game money only</p></div>`)}
const _gr=grant;
grant=function(k,silent){const had=!!OWN[k];const r=_gr.apply(this,arguments);
 if(k==='l2'&&!silent&&!had&&!OWN.all&&!OWN.every&&!ugSeen()){ugMark();setTimeout(ugOffer,450)}return r};

/* ---- Custom Version: optional WhatsApp / Instagram ---- */
const _cg=cvGrab;
cvGrab=function(){_cg.apply(this,arguments);const a=document.querySelector('#cvCt'),b=document.querySelector('#cvSc');if(a&&CVF)CVF.ct=a.value.trim().slice(0,60);if(b&&CVS)CVS.ct=b.value.trim().slice(0,60)};
const _cb=cvBody;
cvBody=function(sp){let t=_cb.apply(this,arguments);const ct=sp?(CVS&&CVS.ct||''):(CVR&&CVR.ct||'');
 if(ct)t=t.replace(/(Reply to: [^\n]*)/,'$1\nAlso reachable on (WhatsApp / Instagram): '+ct);return t};

/* ---- Custom Version: our reply shows inside the game (and by email) ----
   We publish a small file https://panonia-games.com/r/<REQUEST-ID>.json  {"msg":"...","v":1}
   The game only asks for the request number it already has – no personal data is sent. */
const RP_URL='https://panonia-games.com/r/';
let RPS=cvLS('pd-rp-seen')||{},RPN=cvLS('pd-rp-new');
function rpIds(){const a=[];try{if(CVR){if(CVR.id)a.push(CVR.id);if(CVR.sp&&CVR.sp.id)a.push(CVR.sp.id)}}catch(e){}return a}
let rpBusy=0,rpLast=0;
async function rpCheck(force){if(rpBusy||(!force&&Date.now()-rpLast<10*60e3))return;const ids=rpIds();if(!ids.length||typeof fetch!=='function')return;rpBusy=1;rpLast=Date.now();
 try{for(const id of ids){try{const r=await fetch(RP_URL+encodeURIComponent(id)+'.json?t='+Math.floor(Date.now()/6e5),{cache:'no-store'});if(!r.ok)continue;const j=await r.json();
  if(!j||!j.msg)continue;const key=id+'|'+(j.v||String(j.msg).length);if(RPS[key]||(RPN&&RPN.key===key))continue;
  RPN={id,key,msg:String(j.msg).slice(0,2500),from:String(j.from||'Panonia Games').slice(0,60)};cvLS('pd-rp-new',RPN);break}catch(e){}}}finally{rpBusy=0}}
function rpCanShow(){try{return RPN&&!open()&&!document.querySelector('#bxShop.on')&&!(cvQ('#cv')&&cvQ('#cv').style.display==='flex')&&S&&!titleOn()}catch(e){return false}}
const rpEsc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]).replace(/\n/g,'<br>');
function rpOpen(){if(!RPN)return;const r=RPN;
 modal(`<div class="rpx"><div class="rp-k">Message from Panonia Games</div><h2 class="rp-t">💬 We replied to your request</h2>
 <div class="rp-id notx">${rpEsc(r.id)}</div><div class="rp-msg notx">${rpEsc(r.msg)}</div><div class="rp-from notx">— ${rpEsc(r.from)}</div>
 <p class="rp-also">We also sent this reply to your email.</p>
 <button class="pri" style="width:100%;margin-top:10px" onclick="IA.rpMail()">Reply by email</button>
 <button style="width:100%;margin-top:8px" onclick="IA.rpDone()">Close</button></div>`)}
function rpDone(){if(RPN){RPS[RPN.key]=1;cvLS('pd-rp-seen',RPS);RPN=null;cvLS('pd-rp-new',null)}closeM()}
function rpMail(){const r=RPN;rpDone();if(!r)return;const u='mailto:'+CV_MAIL+'?subject='+encodeURIComponent('Re: '+r.id);
 try{const a=document.createElement('a');a.href=u;a.target='_system';document.body.appendChild(a);a.click();a.remove()}catch(e){try{location.href=u}catch(x){}}}
function rpDemo(){cvClose();RPN={id:(CVR&&(CVR.id||(CVR.sp&&CVR.sp.id)))||'PD-12345',key:'demo'+Date.now(),from:'Milan · Panonia Games',
 msg:'Hi! Thank you for your Custom Version request.\n\nWe can build your version with your company name, your products and your routes. Before we start, could you tell us how many students will play and when you would like to use it?\n\nJust reply to this message by email.'};rpOpen()}
const _cvb=cvBan;
cvBan=function(){let h=_cvb.apply(this,arguments);if(RPN)h=`<button class="rp-pill" onclick="event.stopPropagation();IA.rpOpenNow()">💬 <span>New reply</span></button>`+h;
 if(!native())h+=`<button class="rp-demo" onclick="event.stopPropagation();IA.rpDemo()">🧪 Test: sample reply</button>`;return h};
function rpOpenNow(){try{bxShopClose()}catch(e){}cvClose();rpOpen()}
setTimeout(()=>rpCheck(true),8000);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')rpCheck()});
setInterval(()=>{if(rpCanShow())rpOpen()},4000);
setInterval(()=>rpCheck(),30*60e3);
setInterval(()=>{try{const w=document.getElementById('p17wb');if(!w||!w.offsetParent)return;const mx=Math.floor(w.getBoundingClientRect().right-6)+'px';if(w.style.maxWidth!==mx)w.style.setProperty('max-width',mx,'important');let f=parseFloat(w.style.fontSize)||10.5;if(w.scrollWidth>w.clientWidth+1&&f>8.5){w.style.setProperty('font-size',(f-.5)+'px','important')}}catch(e){}},300);

Object.assign(window.IA,{ugBuyAll,ugEvery,evOffer,evPick,evClose,evGo,rpOpen,rpOpenNow,rpDone,rpMail,rpDemo,bxGrant});
try{if('grant' in window.IA)window.IA.grant=grant}catch(e){}

const st=document.createElement('style');st.textContent=`
.ugx-pk{margin:4px 0 14px}.ug-pk{border-radius:18px;overflow:hidden;margin-top:12px;border:2px solid #e8dfcc;background:#fff;color:#0b1b3a;cursor:pointer}
.ug-pk.best{border-color:#e9b949;box-shadow:0 0 0 2px #f2c75c55}.ug-pk.own{opacity:.75}
.ug-ph{height:88px;background:#15315c center/cover no-repeat;position:relative}
.ug-tag{position:absolute;left:10px;top:10px;font:800 10.5px Arial;padding:4px 8px;border-radius:7px;letter-spacing:.6px;text-transform:uppercase}
.ug-tag.pop{background:#16a34a;color:#fff}.ug-tag.val{background:#e9b949;color:#0b1b3a}
.ug-b{padding:11px 13px 13px}.ug-n{font:800 16px Arial}.ug-d{font-size:12.5px;color:#5a6b82;margin-top:3px;line-height:1.35}
.ug-pr{display:flex;align-items:center;justify-content:space-between;margin-top:9px;gap:8px}.ug-pr b{font:800 18px Arial;color:#0b1b3a}.ug-pr s{color:#95a2b5;font-size:13px;margin-left:6px}
.ug-btn{background:#0b1b3a;color:#f2c75c;border:0;border-radius:11px;padding:8px 14px;font:800 13px Arial;width:auto;margin:0}
.ug-own{color:#16a34a;font:800 13px Arial}.ug-f{font-size:11px;color:#95a2b5;text-align:center;margin:8px 0 0}
.ugx .ug-hero{height:130px;margin:-6px -6px 12px;border-radius:16px;background:#15315c center/cover no-repeat}
.ug-k{font:700 11px Arial;letter-spacing:1.4px;color:#b8860b;text-transform:uppercase}.ug-t{margin:4px 0 6px}
.ug-box{background:#f3ecdc;border-radius:14px;padding:11px 12px;margin-top:12px;color:#0b1b3a}.ug-q{font:800 14px Arial}.ug-s{font-size:12.5px;color:#5a6b82;margin-top:2px}.ug-s.good{color:#16a34a;font-weight:700}
.cv-note{font-size:11.5px;opacity:.7;margin:5px 0 0;padding:0 14px}
.rp-k{font:700 11px Arial;letter-spacing:1.4px;color:#b8860b;text-transform:uppercase}.rp-t{margin:4px 0 8px}
.rp-id{font-size:11px;opacity:.6}.rp-msg{background:#f6f2e8;color:#0b1b3a;border-radius:14px;padding:12px 13px;margin-top:6px;font-size:14px;line-height:1.45;text-align:left}
.rp-from{font-size:12.5px;opacity:.75;margin-top:6px;text-align:right}.rp-also{font-size:11.5px;opacity:.65;margin:10px 0 0;text-align:center}
.rp-pill{display:block;width:100%;margin:0 0 8px;background:#16a34a;color:#fff;border:0;border-radius:12px;padding:9px;font:800 13px Arial}
#evOf{position:fixed;inset:0;z-index:9000;display:flex;align-items:flex-end;justify-content:center;pointer-events:none}
#evOf .ev-bd{position:absolute;inset:0;background:#0009;opacity:0;transition:opacity .25s}
#evOf .ev-sh{position:relative;width:100%;max-width:480px;height:100%;max-height:900px;background:#081226;color:#fff;overflow:auto;transform:translateY(30px);opacity:0;transition:transform .25s,opacity .25s;border-radius:0}
#evOf.on{pointer-events:auto}#evOf.on .ev-bd{opacity:1}#evOf.on .ev-sh{transform:none;opacity:1}
.ev-hero{position:absolute;left:0;right:0;top:0;height:62%;background:#081226 30% 45%/cover no-repeat}
.ev-hero:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,#08122600 35%,#081226e6 80%,#081226)}
.ev-x{position:absolute;right:16px;top:calc(env(safe-area-inset-top,0px) + 14px);z-index:3;width:34px;height:34px;border-radius:50%;border:0;background:#0007;color:#fff;font-size:15px;padding:0;margin:0}
.ev-in{position:relative;z-index:2;padding:calc(38vh) 22px calc(env(safe-area-inset-bottom,0px) + 20px)}
.ev-k{font:600 11px Inter,Arial;letter-spacing:2.4px;color:#f6d77a;text-transform:uppercase}
.ev-h{font:700 31px/1.12 Poppins,Arial;margin:8px 0 14px;color:#fff}.ev-h em{font-style:italic;font-weight:500;color:#f6d77a}
.ev-f{display:flex;gap:12px;align-items:center;margin:9px 0;font:14px Inter,Arial;color:#dbe3f1}.ev-f i{flex:0 0 32px;height:32px;border-radius:10px;background:#f6d77a1f;border:1px solid #f6d77a55;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:15px}
.ev-plans{display:flex;gap:10px;margin:16px 0 12px}.ev-plan{position:relative;flex:1;border-radius:18px;padding:12px;border:1.5px solid #ffffff2a;background:#ffffff0a;cursor:pointer}
.ev-plan.on{border:2px solid #f6d77a;background:#f6d77a14}.ev-plan.own{opacity:.55}
.ev-plan small{display:block;font:600 10.5px Inter,Arial;color:#b9c5da}.ev-plan b{display:block;font:700 22px Poppins,Arial;margin-top:2px;color:#fff}.ev-plan em{font-style:normal;font:12px Inter,Arial;color:#9fb0cc}
.ev-pill{position:absolute;top:-10px;right:10px;background:#f6d77a;color:#1b1404;font:700 9.5px Poppins,Arial;padding:3px 8px;border-radius:10px;letter-spacing:.8px;text-transform:uppercase}
.ev-go{display:block;width:100%;border:0;margin:0;background:linear-gradient(180deg,#fbe39a,#e0ad45 60%,#c9922c);color:#1b1404;border-radius:18px;padding:16px;font:700 15.5px Poppins,Arial;box-shadow:0 10px 26px #e0ad4566,inset 0 1px 0 #fff8}
.ev-fine{text-align:center;font:11px Inter,Arial;color:#8796b0;margin:10px 0 0;line-height:1.5}
#bxGrab .m6-t #p17wb{background:linear-gradient(180deg,#ffbe55,#ff8a00)!important;color:#1b1404!important;border:1.5px solid #ffffffc0!important;border-radius:17px!important;padding:0 7px!important;height:33px!important;max-width:calc(50vw - 98px)!important;overflow:hidden;text-overflow:ellipsis;white-space:nowrap!important;font:800 10.5px Poppins,sans-serif!important;box-shadow:0 4px 12px #0007,inset 0 1px 0 #fff9!important;letter-spacing:.1px}
.rp-demo{display:block;width:100%;margin:8px 0 0;background:transparent;border:1px dashed #95a2b5;color:#95a2b5;border-radius:10px;padding:7px;font:600 12px Arial}`;
document.head.appendChild(st);
})();

/* ===== 1.9.0 Map colour themes: Neon night (default, free) / Classic / Bright (paid pd_map_bright) ===== */
(function(){
 const TILE='__NEOTILE__';
 const _md=mapDefs;
 mapDefs=function(){return _md().replace('</defs>',`<pattern id="neoRl" patternUnits="userSpaceOnUse" width="56" height="56"><image href="${TILE}" width="56" height="56" preserveAspectRatio="none"/></pattern></defs>`)};
 const css=document.createElement('style');css.textContent=`
 body.neo{--bg:#070a20;--card:#12163a;--card2:#1b2050;--line:#2c3274;--ink:#070a20}
 body.neo header{background:#070a20!important;border-bottom:2px solid #00e5ff!important}
 body.neo header .logo span{color:#00e5ff!important}
 body.neo #mapBox{background:#05071a!important}
 body.neo #map #og stop:nth-child(1){stop-color:#141c4d}
 body.neo #map #og stop:nth-child(2){stop-color:#0b1036}
 body.neo #map #og stop:nth-child(3){stop-color:#05071a}
 body.neo #map #wv path{stroke:#00e5ff;stroke-opacity:.09}
 body.neo #map path[fill="#061f4a"]{fill:#000}
 body.neo #map .cty{fill:url(#neoRl);stroke:#00e5ff;stroke-opacity:.6;stroke-width:.6}
 body.neo #map .cty.home{fill:#4a4f8f}
 body.neo #map.pick .cty:hover{fill:#5a60a8}
 body.neo #map .cty.sel{fill:#ff3dbb}
 body.neo #map text:not([class]){fill:#a7aee0}
 body.neo #nav{background:#070a20!important;border-top:1px solid #00e5ff55!important}
 body.neo #nav button.on{color:#00e5ff!important}
 body.neo #zm button.on{background:#00e5ff}
 .thx-l{display:flex;flex-direction:column;gap:8px;margin-top:10px}
 .thx-r{display:flex;align-items:center;gap:12px;width:100%;text-align:left;padding:10px 12px;border-radius:14px;background:var(--card2);border:2px solid transparent;min-height:64px}
 .thx-r.on{border-color:#00e5ff;box-shadow:0 0 0 3px #00e5ff22}
 .thx-sw{width:46px;height:46px;border-radius:12px;flex:none;position:relative;overflow:hidden;box-shadow:inset 0 0 0 1px #ffffff22}
 .thx-sw i{position:absolute;left:-6px;top:14px;width:36px;height:26px;border-radius:40% 55% 45% 50%;transform:rotate(-12deg)}
 .thx-sw b{position:absolute;right:7px;top:8px;width:9px;height:9px;border-radius:50%}
 .thx-n{flex:1;font-weight:800}
 .thx-k{font:800 12px Poppins,sans-serif;opacity:.9}
 `;document.head.appendChild(css);
 const SEA0=COL.sea;
 const SW={neo:['linear-gradient(160deg,#141c4d,#05071a)','#3c4278','#ff3dbb'],classic:['linear-gradient(160deg,#2463b8,#0c3570)','#f5ecd6','#ffffff'],bright:['#3a6fd3','#f6c56b','#ffffff']};
 function thGet(){let t='neo';try{t=localStorage.getItem('pd-theme')||'neo'}catch(e){}if(t==='bright'&&!OWN.mapw)t='neo';return t}
 function thApply(){const t=thGet();document.body.classList.toggle('neo',t==='neo');COL.sea=t==='neo'?'#ff3dbb':SEA0;bxMapApply()}
 bxMapOn=function(){return thGet()==='bright'&&!!OWN.mapw};
 function thSet(t){if(t==='bright'&&!OWN.mapw){closeM();bxItem('mapw');return}
  try{localStorage.setItem('pd-theme',t);localStorage.setItem('pd-mapw',t==='bright'?'1':'0')}catch(e){}
  thApply();try{render()}catch(e){};if($('#modal').style.display==='flex'&&$('.thx-l'))thSheet()}
 const _ms=bxMapSet;bxMapSet=function(on){if(!OWN.mapw)return;thSet(on?'bright':'classic');const b=$('.bx-mapp');if(b)b.outerHTML=bxMapPick()};
 {const _g=bxGrant;bxGrant=function(k,silent){const had=!!OWN[k];_g(k,silent);if(k==='mapw'&&!had&&OWN.mapw){try{localStorage.setItem('pd-theme','bright')}catch(e){}thApply()}}}
 function thSheet(){const t=thGet();
  const row=(k,n)=>{const c=SW[k],lock=k==='bright'&&!OWN.mapw;
   return `<button class="thx-r ${t===k?'on':''}" onclick="IA.thSet('${k}')"><span class="thx-sw" style="background:${c[0]}"><i style="background:${c[1]}"></i><b style="background:${c[2]}"></b></span><span class="thx-n">${n}</span><span class="thx-k">${t===k?'✓':lock?'🔒 '+(BXI.mapw.price||'$0.99'):''}</span></button>`};
  modal(`<div class="row sp" style="flex-wrap:nowrap;align-items:center"><h2>🎨 Map colour</h2><button class="sm" onclick="IA.closeM()">✕</button></div>
   <div class="thx-l">${row('neo','Neon night')}${row('classic','Classic')}${row('bright','Bright')}</div>`)}
 function thBtn(){const z=document.querySelector('.m6-t');if(!z||z.querySelector('.thxB'))return;const b=document.createElement('button');b.className='thxB';b.textContent='🎨';b.setAttribute('aria-label','Map colour');b.onclick=e=>{e.stopPropagation();thSheet()};z.appendChild(b)}
 thApply();thBtn();setInterval(thBtn,500);
 Object.assign(window.IA,{thSet,thSheet,bxGrant,bxMapSet});
})();

/* ===== 1.9.0 Italy Gift: first-run gift + guided trade (Italy -> USA) ===== */
(function(){
 const IMG=__ITIMG__;
 const css=document.createElement('style');css.textContent=`
 #itx{position:fixed;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;background:radial-gradient(120% 80% at 50% 40%,#141a4a,#05071a);animation:itFi .35s both}
 body.itgift #mapBox,body.itgift #app{visibility:hidden}
 #itx .c{position:relative;will-change:transform,opacity;contain:layout paint;width:min(358px,calc(100vw - 32px));height:min(704px,calc(100vh - 140px));border-radius:26px;overflow:hidden;border:2px solid #f2c230;box-shadow:0 0 50px #f2c23066;animation:itPop .7s cubic-bezier(.2,1.4,.4,1) .15s both}
 #itx .ph{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;animation:itSl 9s linear infinite;will-change:opacity,transform;backface-visibility:hidden;transform:translateZ(0)}
 #itx .ph:nth-child(2){animation-delay:3s}#itx .ph:nth-child(3){animation-delay:6s}
 @keyframes itSl{0%{opacity:0;transform:scale(1.18)}6%{opacity:1}33%{opacity:1}40%{opacity:0;transform:scale(1.02)}100%{opacity:0}}
 #itx .gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,10,32,.15),rgba(7,10,32,0) 30%,rgba(7,10,32,.93) 70%)}
 #itx .ch{position:absolute;top:18px;left:0;right:0;text-align:center;animation:itFi .5s .6s both}
 #itx .ch span{background:#f2c230;color:#0b1630;border-radius:20px;padding:6px 14px;font:800 12.5px Montserrat,Poppins,sans-serif;letter-spacing:.05em}
 #itx .gf{position:absolute;left:50%;top:20%;font-size:84px;line-height:1;animation:itDrop 1s cubic-bezier(.3,1.6,.5,1) .8s both,itBob 2.4s ease-in-out 1.9s infinite;filter:drop-shadow(0 10px 18px #0009)}
 @keyframes itDrop{0%{transform:translate(-50%,-260px) rotate(-20deg);opacity:0}100%{transform:translate(-50%,0);opacity:1}}
 @keyframes itBob{0%,100%{transform:translate(-50%,0)}50%{transform:translate(-50%,-10px) rotate(4deg)}}
 #itx .sp{position:absolute;width:8px;height:8px;border-radius:50%;background:#ffe9a0;box-shadow:0 0 10px #ffd76a;opacity:0;animation:itTw 1.8s ease-in-out infinite}
 @keyframes itTw{0%,100%{opacity:0;transform:scale(.3)}50%{opacity:1;transform:scale(1.2)}}
 #itx .tx{position:absolute;left:20px;right:20px;bottom:22px;text-align:center;color:#f4efe3}
 #itx .u{animation:itUp .6s both}
 @keyframes itUp{0%{opacity:0;transform:translateY(18px)}100%{opacity:1;transform:none}}
 @keyframes itFi{0%{opacity:0}100%{opacity:1}}
 @keyframes itPop{0%{opacity:0;transform:scale(.6)}100%{opacity:1;transform:none}}
 .itfl{display:inline-flex;width:34px;height:23px;border-radius:4px;overflow:hidden;box-shadow:0 2px 6px #0006}.itfl i{flex:1}
 .itb{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;width:100%;border:0;border-radius:16px;min-height:54px;font:800 17px Montserrat,Poppins,sans-serif;background:#f2c230;color:#0b1630;box-shadow:0 4px 0 #a37f12;margin-top:16px;cursor:pointer}
 .itb::after{content:'';position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(90deg,transparent,#fff9,transparent);transform:skewX(-20deg);animation:itSh 2.2s ease-in-out 2.4s infinite}
 @keyframes itSh{0%{left:-60%}60%,100%{left:130%}}
 .itg{display:inline-block;background:#2ecc8f22;border:1px solid #2ecc8f;color:#5fe3ad;border-radius:9px;padding:3px 9px;font:800 11px Montserrat,Poppins,sans-serif;letter-spacing:.04em}
 .itr{display:inline-block;background:#f2c23022;border:1px solid #f2c230;color:#f2c230;border-radius:9px;padding:3px 9px;font:800 11px Montserrat,Poppins,sans-serif;letter-spacing:.04em}
 #itS{position:fixed;left:10px;right:10px;bottom:calc(env(safe-area-inset-bottom) + 70px);z-index:55;background:rgba(18,22,58,.96);border:1.5px solid #00e5ff;border-radius:20px;padding:12px;color:#f4efe3;box-shadow:0 10px 30px #0008;animation:itUp .4s both;max-width:420px;margin:0 auto}
 #itS .st{display:inline-flex;align-items:center;gap:5px;background:#00e5ff;color:#070a20;border-radius:20px;padding:3px 10px;font:800 11px Montserrat,Poppins,sans-serif}
 #itS .row{display:flex;gap:12px;align-items:center;margin-top:9px}
 #itS .th{width:58px;height:48px;border-radius:12px;background-size:cover;background-position:center;flex:none}
 #itS .big{font:800 15.5px Montserrat,Poppins,sans-serif}
 #itS .bar{height:7px;border-radius:7px;background:#ffffff22;margin-top:9px;overflow:hidden}#itS .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#00e5ff,#ff3dbb);border-radius:7px;transition:width .2s linear}
 #itS .dots{display:flex;gap:5px}#itS .dots i{width:22px;height:4px;border-radius:4px;background:#ffffff33}#itS .dots i.on{background:#00e5ff}
 #itS .sk{position:absolute;right:10px;top:10px;background:none;border:0;color:#9aa3d6;font:700 12px Poppins,sans-serif;min-height:0;padding:4px 6px;cursor:pointer}
 #itS.win{border-color:#2ecc8f;text-align:center}
 #itO{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#12163a;border-radius:24px 24px 0 0;border-top:2px solid #f2c230;padding:16px 16px calc(16px + env(safe-area-inset-bottom));color:#f4efe3;animation:itUp .45s both;max-width:520px;margin:0 auto}
 #itO .gd{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
 #itO .tl{position:relative;height:84px;border-radius:14px;overflow:hidden;background-size:cover;background-position:center}
 #itO .tl b{position:absolute;left:8px;bottom:6px;font:800 12px Montserrat,Poppins,sans-serif;text-shadow:0 1px 4px #000}
 #itO .tl:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(7,10,32,.85))}
 #itO .tl b{z-index:1}
 #itO .ite{background:linear-gradient(135deg,#1b2050,#2c3274)}#itO .ite i{position:absolute;left:0;right:0;top:12px;text-align:center;font-size:34px;font-style:normal}
 #itP{position:fixed;inset:0;z-index:62;background:#05071a;color:#f4efe3;overflow:auto;animation:itFi .3s both}
 #itP .hd{position:relative;height:38vh;min-height:220px;overflow:hidden}#itP .hd .ph{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;animation:itSl 9s linear infinite;will-change:opacity,transform}#itP .hd .ph:nth-child(2){animation-delay:3s}#itP .hd .ph:nth-child(3){animation-delay:6s}
 #itP .hd:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,7,26,.1),#05071a)}
 #itP .pr{display:flex;align-items:center;gap:12px;background:#12163a;border:1px solid #2c3274;border-radius:16px;padding:10px 12px;margin-top:8px}
 #itP .pr .e{width:46px;height:46px;border-radius:12px;background:#1b2050;display:grid;place-items:center;font-size:26px;flex:none}
 #itO .nn{display:block;width:100%;background:none;border:0;color:#9aa3d6;font:700 13px Montserrat,Poppins,sans-serif;margin-top:8px;min-height:36px;cursor:pointer}
 body.ittour #app{transform:translateY(110%)!important;transition:transform .55s ease!important;pointer-events:none}
 body.ittour #toasts .toast{display:none!important}
 #app{transition:transform .55s ease}
 .itcf{position:fixed;top:-20px;width:9px;height:14px;z-index:70;animation:itCf 1.8s linear forwards;border-radius:2px}
 @keyframes itCf{to{transform:translateY(110vh) rotate(720deg)}}
 `;document.head.appendChild(css);
 const FLAG='<span class="itfl"><i style="background:#009246"></i><i style="background:#fff"></i><i style="background:#ce2b37"></i></span>';
 const sleep=ms=>new Promise(r=>setTimeout(r,ms));
 let shown=false,busy=false,skip=false,stable=0;
 const done=()=>{try{return localStorage.getItem('pd-itgift')==='1'}catch(e){return false}};
 const tx=el=>{try{txRun(el)}catch(e){}};
 function ready(){if(!S||!mapEl)return false;const t=$('#title');if(t&&t.style.display!=='none')return false;const m=$('#modal');if(m&&m.style.display==='flex')return false;
  const cb=$('#coachBox');if(cb&&cb.offsetParent)return false;if($('#evOf.on')||$('#itx')||$('#itS')||$('#itO'))return false;return true}
 setInterval(()=>{if(shown||busy)return;if(native()&&done())return;if(ready()){if(++stable>=2){shown=true;giftCard()}}else stable=0},1000);
 function giftCard(){const d=document.createElement('div');d.id='itx';
  const sp=[[18,22],[76,18],[24,42],[70,40],[48,14],[84,31],[12,33]].map((p,i)=>`<i class="sp" style="left:${p[0]}%;top:${p[1]}%;animation-delay:${1.1+i*.25}s"></i>`).join('');
  d.innerHTML=`<div class="c"><div style="position:absolute;inset:0"><div class="ph" style="background-image:url(${IMG.POS})"></div><div class="ph" style="background-image:url(${IMG.ROM})"></div><div class="ph" style="background-image:url(${IMG.VEN})"></div></div>
  <div class="gr"></div><div class="ch"><span>🎁 <span>YOUR ITALY GIFT</span></span></div><div class="gf">🎁</div>${sp}
  <div class="tx"><div class="u" style="animation-delay:1.4s;font-size:0">${FLAG}</div>
  <div class="u" style="animation-delay:1.6s;font:800 34px Montserrat,Poppins,sans-serif;margin-top:10px;line-height:1.05">Italy is yours</div>
  <div class="u" style="animation-delay:1.8s;margin-top:9px"><span class="itg">FREE · NO PAYMENT</span></div>
  <div class="u" style="animation-delay:2s"><button class="itb" onclick="IA.itTake()"><span>TAKE IT</span>&nbsp;🎁</button></div></div></div>`;
  document.body.classList.add('itgift');try{cancelAnimationFrame(anim)}catch(e){}document.body.appendChild(d);tx(d)}
 function card(h,cls){let s=$('#itS');if(!s){s=document.createElement('div');s.id='itS';document.body.appendChild(s)}s.className=cls||'';s.innerHTML=h+`<button class="sk" onclick="IA.itSkip()">Skip ›</button>`;tx(s);return s}
 const dots=n=>`<div class="dots">${[1,2,3,4].map(i=>`<i class="${i<=n?'on':''}"></i>`).join('')}</div>`;
 function layer(){let g=mapEl.querySelector('#itG');if(!g){g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='itG';mapEl.appendChild(g)}return g}
 const P=(lon,lat)=>PJ(lon,lat);
 async function bar(el,ms){const b=el.querySelector('.bar i');const t0=performance.now();while(!skip){const k=Math.min(1,(performance.now()-t0)/ms);if(b)b.style.width=(k*100)+'%';if(k>=1)break;await sleep(50)}}
 function confetti(){const C=['#00e5ff','#ff3dbb','#f2c230','#2ecc8f','#fff'];for(let i=0;i<40;i++){const c=document.createElement('i');c.className='itcf';c.style.left=Math.random()*100+'vw';c.style.background=C[i%5];c.style.animationDelay=(Math.random()*.6)+'s';c.style.animationDuration=(1.4+Math.random())+'s';document.body.appendChild(c);setTimeout(()=>c.remove(),3200)}}
 let camT=null,tourOn=false;
 function camGo(lon,lat,w,ms){const c=P(lon,lat);camT={a:{x:vb.x+vb.w/2,y:vb.y+vb.h/2,w:vb.w},b:{x:c[0],y:c[1],w},t0:performance.now(),D:ms||1500}}
 function camLoop(){if(!tourOn)return;if(camT&&!ptrs.size){const t=Math.min(1,(performance.now()-camT.t0)/camT.D),e=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,A=camT.a,B=camT.b;
   cancelAnimationFrame(anim);cam.mode=null;const w=A.w+(B.w-A.w)*e,cx=A.x+(B.x-A.x)*e,cy=A.y+(B.y-A.y)*e;vb.w=w;vb.h=w*mH/mW;vb.x=cx-w/2;vb.y=cy-vb.h/2;setVB();if(t>=1)camT=null}requestAnimationFrame(camLoop)}
 async function itTake(){if(busy)return;busy=true;skip=false;tourOn=true;document.body.classList.add('ittour');requestAnimationFrame(camLoop);try{localStorage.setItem('pd-itgift','1')}catch(e){}
  try{if(!OWN.mk_fit)bxGrant('mk_fit',true)}catch(e){}
  const x=$('#itx');document.body.classList.remove('itgift');if(x){x.style.transition='opacity .35s';x.style.opacity='0';setTimeout(()=>x.remove(),380)}
  try{toast('🇮🇹 Italy unlocked')}catch(e){}
  await tour();busy=false}
 async function tour(){try{if(view!=='home')go('home');window.scrollTo(0,0)}catch(e){}const g=layer();g.innerHTML='';
  // 1 · BUY in Florence
  const f=P(...ORIG.IT.fac);await sleep(650);camGo(ORIG.IT.fac[0],ORIG.IT.fac[1]-1.2,90,1900);
  g.innerHTML=`<circle cx="${f[0]}" cy="${f[1]}" r="3" fill="#ff3dbb"><animate attributeName="r" values="2;6;2" dur="1.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.3;1" dur="1.4s" repeatCount="indefinite"/></circle><circle cx="${f[0]}" cy="${f[1]}" r="1.4" fill="#fff"/>`;
  let s=card(`<div style="display:flex;justify-content:space-between;align-items:center;padding-right:46px"><span class="st">1/4 · <span>Buy</span></span>${dots(1)}</div>
   <div class="row"><div class="th" style="background-image:url(${IMG.BAG})"></div><div style="flex:1"><div class="big">${FLAG.replace('34px','22px').replace('23px','15px')} <span>Florence leather bags</span></div>
   <div style="margin-top:6px;font:700 13px Poppins,sans-serif">200 × 🎮 $18 <span class="itg" style="margin-left:4px">GAME MONEY</span></div></div></div><div class="bar"><i></i></div>`);
  await sleep(1200);await bar(s,2400);if(skip)return finish();
  // 2 · SHIP to New York
  const pts=[ORIG.IT.port,...(SEA_EU_US.IT||[]),DEST.USE.port].map(p=>P(p[0],p[1]));
  const d='M'+pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join('L');
  g.innerHTML+=`<path id="itR" d="${d}" fill="none" stroke="#ff3dbb" stroke-width="2.5" stroke-dasharray="6 5" vector-effect="non-scaling-stroke" stroke-linejoin="round" opacity=".9"/><text id="itShip" font-size="14" text-anchor="middle" dominant-baseline="middle">🚢</text>`;
  camGo(-32,40,370,1700);
  s=card(`<div style="display:flex;justify-content:space-between;align-items:center;padding-right:46px"><span class="st">2/4 · <span>Ship</span></span>${dots(2)}</div>
   <div class="row"><div style="font-size:34px">🚢</div><div style="flex:1"><div class="big">🇮🇹 → 🇺🇸 <span>New York</span></div><div style="margin-top:4px;font:700 13px Poppins,sans-serif"><span id="itD">1</span>/18 · <span>days</span></div></div></div><div class="bar"><i></i></div>`);
  await sleep(900);
  const path=mapEl.querySelector('#itR'),sh=mapEl.querySelector('#itShip'),L=path.getTotalLength(),T=4200,t0=performance.now();
  while(!skip){const k=Math.min(1,(performance.now()-t0)/T),pt=path.getPointAtLength(L*k);sh.setAttribute('x',pt.x);sh.setAttribute('y',pt.y);sh.setAttribute('font-size',Math.max(5,vb.w/26));
   const dd=$('#itD');if(dd)dd.textContent=Math.max(1,Math.round(k*18));const b=s.querySelector('.bar i');if(b)b.style.width=(k*100)+'%';if(k>=1)break;await sleep(30)}
  if(sh)sh.remove();
  if(skip)return finish();
  // 3 · CUSTOMS in the USA
  camGo(DEST.USE.port[0],DEST.USE.port[1]-1,100,1500);
  s=card(`<div style="display:flex;justify-content:space-between;align-items:center;padding-right:46px"><span class="st">3/4 · <span>Customs</span></span>${dots(3)}</div>
   <div class="row"><div style="font-size:34px">🛃</div><div style="flex:1"><div class="big">🇺🇸 <span>Duty paid</span> ✓</div><div style="margin-top:4px;font:700 13px Poppins,sans-serif">🎮 $360 <span class="itg" style="margin-left:4px">GAME MONEY</span></div></div></div><div class="bar"><i></i></div>`);
  await sleep(600);await bar(s,1800);if(skip)return finish();
  // 4 · SELL across the USA (~15 s)
  await sales(g);
  return finish(true)}
 function popStep(pops,now){for(let i=pops.length-1;i>=0;i--){const p=pops[i],k=(now-p.s)/1800;if(k>=1){p.el.remove();pops.splice(i,1);continue}
   p.c.setAttribute('r',2+k*14);p.c.setAttribute('opacity',Math.max(0,1-k*1.6));p.t.setAttribute('y',p.y-k*22);p.t.setAttribute('opacity',k<.65?1:Math.max(0,1-(k-.65)/.35))}}
 async function sales(g){const R=mapEl.querySelector('#itR');if(R)R.remove();
  camGo(-92,37,235,1800);
  const s=card(`<div style="display:flex;justify-content:space-between;align-items:center;padding-right:46px"><span class="st" style="background:#2ecc8f">4/4 · <span>Sell</span></span>${dots(4)}</div>
   <div class="row"><div style="font-size:30px">🛍️</div><div style="flex:1"><div class="big">🇺🇸 <span>Selling across the USA</span></div>
   <div style="margin-top:4px;font:700 13px Poppins,sans-serif">👜 <span id="itN">0</span>/200 · <span style="color:#5fe3ad">🎮 $<span id="itM">0</span></span> <span class="itg" style="margin-left:4px">GAME MONEY</span></div></div></div><div class="bar"><i></i></div>`);
  await sleep(1500);
  const W=P(...DEST.USE.fc),US=CITY.filter(c=>c[1]<-67&&c[1]>-125&&c[2]>25&&c[2]<49&&Math.hypot(c[1]-DEST.USE.fc[0],c[2]-DEST.USE.fc[1])>3);
  const NS='http://www.w3.org/2000/svg';const live=[],pops=[];let sold=0,spawned=0;const TOTAL=50,T=13500,t0=performance.now();
  g.insertAdjacentHTML('beforeend',`<circle cx="${W[0]}" cy="${W[1]}" r="3.5" fill="#00e5ff"><animate attributeName="r" values="3;6;3" dur="1.2s" repeatCount="indefinite"/></circle><text x="${W[0]}" y="${W[1]-6}" font-size="9" text-anchor="middle">🏬</text>`);
  while(!skip){const now=performance.now(),el=now-t0;
   while(spawned<TOTAL&&spawned<el/T*TOTAL){const c=US[Math.floor(Math.random()*US.length)],E=P(c[1],c[2]);const t=document.createElementNS(NS,'text');t.textContent='📦';t.setAttribute('font-size','11');t.setAttribute('text-anchor','middle');g.appendChild(t);
    const mx=(W[0]+E[0])/2,my=Math.min(W[1],E[1])-25-Math.random()*15;live.push({t,E,mx,my,s:now,d:1100+Math.random()*500,c:c[0]});spawned++}
   for(let i=live.length-1;i>=0;i--){const L=live[i],k=Math.min(1,(now-L.s)/L.d),u=1-k,x=u*u*W[0]+2*u*k*L.mx+k*k*L.E[0],y=u*u*W[1]+2*u*k*L.my+k*k*L.E[1];L.t.setAttribute('x',x);L.t.setAttribute('y',y);
    if(k>=1){L.t.remove();live.splice(i,1);sold=Math.min(200,sold+4);
     const pop=document.createElementNS(NS,'g');pop.innerHTML=`<circle cx="${L.E[0]}" cy="${L.E[1]}" r="2" fill="none" stroke="#2ecc8f" stroke-width="1.8"/><text class="itp" x="${L.E[0]}" y="${L.E[1]-5}" font-size="12" font-weight="800" fill="#5fe3ad" stroke="#05071a" stroke-width="2.6" paint-order="stroke" text-anchor="middle" font-family="Montserrat,Poppins,sans-serif">+🎮$180</text>`;
     g.appendChild(pop);pops.push({el:pop,c:pop.firstChild,t:pop.lastChild,y:L.E[1]-5,s:now});
     const n=$('#itN'),m=$('#itM');if(n)n.textContent=sold;if(m)m.textContent=(sold*45).toLocaleString('en-US');const b=s.querySelector('.bar i');if(b)b.style.width=(sold/2)+'%'}}
   popStep(pops,now);
   if(spawned>=TOTAL&&!live.length&&!pops.length)break;await sleep(30)}
  live.forEach(L=>L.t.remove());pops.forEach(p=>p.el.remove());await sleep(skip?0:700)}
 async function finish(real){skip=false;
  try{S.cash=(S.cash||0)+4800;save();render()}catch(e){}
  card(`<div style="display:flex;justify-content:center;margin-bottom:2px">${dots(4)}</div><span class="st" style="background:#2ecc8f">4/4 · <span>Sell</span></span>
   <div style="display:flex;align-items:center;justify-content:center;gap:10px;margin-top:6px"><span style="font-size:30px">🎉</span><span style="font:800 26px Montserrat,Poppins,sans-serif;color:#5fe3ad">+🎮 $4,800</span></div>
   <div style="margin-top:4px"><span class="itg">GAME MONEY</span> <span style="font:600 12.5px Poppins,sans-serif;opacity:.85;margin-left:4px"><span>Sold in New York</span> 👜</span></div>
   <button class="itb" style="margin-top:10px;min-height:46px;font-size:16px" onclick="IA.itNext()"><span>Next</span>&nbsp;→</button>`,'win');
  confetti();const sk=$('#itS .sk');if(sk)sk.remove()}
 function itNext(){const s=$('#itS');if(s)s.remove();offer()}
 function offer(){if(OWN.it_all){showcase();return}const o=document.createElement('div');o.id='itO';
  o.innerHTML=`<div style="text-align:center"><div style="font-size:0">${FLAG}</div><div style="font:800 25px Montserrat,Poppins,sans-serif;margin-top:8px">All of Italy</div>
   <div style="font:600 13px Poppins,sans-serif;opacity:.8;margin-top:2px"><span>Italian products for the USA</span></div></div>
   <div class="gd"><div class="tl" style="background-image:url(${IMG.BAG})"><b>👜 <span>Florence fashion</span>${OWN.mk_fit?' ✓':''}</b></div><div class="tl ite"><i>☕</i><b><span>Espresso machines</span></b></div><div class="tl ite"><i>💼</i><b><span>Handmade wallets</span></b></div><div class="tl" style="background-image:url(${IMG.VEN})"><b>🚢 <span>Italy → USA route</span></b></div></div>
   <div style="text-align:center;margin-top:14px"><span class="itr">💳 <span>REAL MONEY · APPLE</span></span></div>
   <button class="itb" style="margin-top:8px" onclick="IA.itBuy()">💳 ${bxPrice('it_all')}&nbsp;·&nbsp;<span>GET ALL ITALY</span></button>
   <button class="nn" onclick="IA.itClose()">Not now</button>
   <div style="text-align:center;font:500 11px Poppins,sans-serif;opacity:.55;margin-top:4px">One-time payment, charged by Apple</div>`;
  document.body.appendChild(o);tx(o)}
 function cleanup(){tourOn=false;camT=null;document.body.classList.remove('ittour');const g=mapEl&&mapEl.querySelector('#itG');if(g)g.remove();['#itS','#itO'].forEach(k=>{const e=$(k);if(e)e.remove()});try{const h=P(...(S.home||ORIG.US.fac));goTo(h[0],h[1],260,1400)}catch(e){}}
 function itClose(){cleanup()}
 function itBuy(){if(OWN.it_all){itDone();return}if(native()){bxBuy('it_all');return}bxGrant('it_all')}
 function itDone(){const o=$('#itO');if(o)o.remove();const s=$('#itS');if(s)s.remove();showcase()}
 /* "All of Italy" — real IAP pd_italy_all ($1.99): Florence fashion + Italian espresso machines without waiting for Level 4 */
 BXI.it_all={id:'pd_italy_all',price:'$1.99',ic:'🇮🇹'};
 const _ibg=bxGrant;bxGrant=function(k,silent){if(k!=='it_all')return _ibg.apply(this,arguments);
  if(!OWN.it_all){OWN.it_all=true;saveOwn()}try{if(!OWN.mk_fit)_ibg('mk_fit',true)}catch(e){}
  if(silent)return;try{$('#modal').style.display='none'}catch(e){}
  if($('#itO')){itDone();return}try{toast('🇮🇹 Italy unlocked')}catch(e){}if(S&&!titleOn())render()};
 const _inl4=needL4;needL4=function(p){if(OWN.it_all&&p&&p.src&&p.src.IT)return false;return _inl4(p)};
 function showcase(){const pr=PRODUCTS.filter(p=>p.src&&(p.src.IT||p.src.FI)).map(p=>{const c=p.src.IT||p.src.FI,gift=p.mk==='mk_fit';
   return `<div class="pr"><div class="e">${p.e}</div><div style="flex:1;min-width:0"><div style="font:800 14px Montserrat,Poppins,sans-serif">${esc(p.n)}</div>
   <div style="font:600 12px Poppins,sans-serif;opacity:.85;margin-top:2px"><span>Buy</span> 🎮 $${c} → <span>Sell</span> <span style="color:#5fe3ad">🎮 $${p.p}</span></div></div>${gift?'<span class="itg">🎁</span>':'<span class="itg">✓</span>'}</div>`}).join('');
  const d=document.createElement('div');d.id='itP';
  d.innerHTML=`<div class="hd"><div class="ph" style="background-image:url(${IMG.POS})"></div><div class="ph" style="background-image:url(${IMG.ROM})"></div><div class="ph" style="background-image:url(${IMG.VEN})"></div>
   <div style="position:absolute;left:16px;right:16px;bottom:14px;z-index:1"><div style="font-size:0">${FLAG}</div><div style="font:800 30px Montserrat,Poppins,sans-serif;margin-top:8px"><span>Italy is open</span> ✓</div>
   <div style="margin-top:6px"><span class="itg">GAME MONEY</span></div></div></div>
   <div style="padding:6px 14px calc(18px + env(safe-area-inset-bottom))">${pr}
   <button class="itb" onclick="IA.itGoItaly()"><span>Start trading</span>&nbsp;🇮🇹 →</button></div>`;
  document.body.appendChild(d);tx(d);confetti()}
 function itGoItaly(){const d=$('#itP');if(d){d.style.transition='opacity .3s';d.style.opacity='0';setTimeout(()=>d.remove(),320)}
  tourOn=false;camT=null;document.body.classList.remove('ittour');const g=mapEl&&mapEl.querySelector('#itG');if(g)g.remove();
  try{if(view!=='home')go('home');const f=P(...ORIG.IT.fac);goTo(f[0],f[1]-4,110,1800)}catch(e){}}
 function itSkip(){skip=true}
 function itOffer(){if(OWN.it_all){showcase();return}offer()}
 Object.assign(window.IA,{itTake,itSkip,itNext,itClose,itBuy,itGoItaly,itOffer,bxGrant});
})();

/* Exit icon: ⏻ is missing on many Android fonts -> draw it */
(function(){const SV='<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" style="display:block;margin:0 auto 2px"><path d="M12 3v8"/><path d="M6.3 6.6a8 8 0 1 0 11.4 0"/></svg>';
 const _nav=nav;nav=function(){_nav();const i=document.querySelector('#nav .ex i');if(i&&!i.querySelector('svg'))i.innerHTML=SV};try{nav()}catch(e){}})();
