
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
