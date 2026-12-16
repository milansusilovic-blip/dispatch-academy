/* ===== 1.5.0: celebration + 3-tap quick start for every Pro country (same design as USA Pro) ===== */
const PWCP=/*PWCP*/{}/*PWCP_END*/;
const PWCM=/*PWCM*/{}/*PWCM_END*/;
const PWG1='linear-gradient(135deg,#2a1d4f,#14244a)',PWG2='linear-gradient(135deg,#14244a,#0e3b2c)',PWG3='linear-gradient(135deg,#4a1d2a,#14244a)';
const PWCD={
 cn:{m:'CN',n:'China Pro',f:'🇨🇳',h:'cn_hero_b',b:5000,ty:'cn',cta:'Find my first factory',
  c:[['cn_hero','🏭 Factory direct','Buy where it is made'],['port','🚢 Ship to the USA','Shanghai → Los Angeles'],['bags','👗 Fashion line','Dresses, bags, sneakers'],['@box','🏷️ Your own brand','Private label on every box'],[PWG1,'💬 Negotiate like a pro','Price, MOQ, FOB terms'],[PWG2,'💵 +$5,000','Pro starting money']],
  o:[['shenzhen','Shenzhen','Electronics','🔊','#1f4f8a'],['yiwu','Yiwu','Small goods + toys','🧸','#7a2a2a'],['baiyun','Guangzhou','Leather handbags','👜','#6a3d1a'],['jinjiang','Jinjiang','Running sneakers','👟','#1d5a44']]},
 uk:{m:'GB',n:'UK Pro',f:'🇬🇧',h:'london2_b',b:5000,ty:'co',cta:'Set up my UK shop',
  c:[['london2','🏢 Your own UK Ltd','Even if you live abroad'],['port','🛃 Import with EORI','Port of Felixstowe'],['@box','📦 Your own brand','UK plug + UKCA ready'],['uk_hero','🛍️ Sell to 68M Brits','Prices with VAT'],[PWG1,'🧾 VAT 20% made easy','Coach shows what you keep'],[PWG2,'💷 +$5,000','Pro starting money']],
  o:[['London','Capital + address service','🏙️','#1f3f7a'],['Birmingham','Next-day to most people','📦','#5a2a6a'],['Manchester','The North\'s big hub','🏭','#7a3a1a'],['Edinburgh','Scotland','🏰','#1d5a44']]},
 au:{m:'AU',n:'Australia Pro',f:'🇦🇺',h:'au_hero2',b:5000,ty:'co',cta:'Set up my AU shop',
  c:[['au_hero','🏢 Your own Pty Ltd','Sell to all of Australia'],['outback','🚚 Coast to coast','Ship to every state'],['port','🇨🇳 0% duty','China → Sydney (ChAFTA)'],['@box','🔌 Type I plug + RCM','Products ready to sell'],[PWG1,'🧾 GST 10%','Coach explains when'],[PWG2,'💵 +$5,000','Pro starting money']],
  o:[['Sydney','Biggest city','🌉','#1f3f7a'],['Melbourne','Huge market','☕','#5a2a6a'],['Brisbane','Fast-growing','🌴','#1d5a44'],['Perth','West coast','🌅','#7a3a1a']]},
 ae:{m:'AE',n:'Dubai Pro',f:'🇦🇪',h:'ae_hero2',b:5000,ty:'co',cta:'Set up my Dubai shop',
  c:[['ae_hero','🏢 Free zone company','100% foreign ownership'],['ae_port','⚓ Jebel Ali port','Gateway to the Gulf'],['@box','🔥 Summer best-sellers','Fans + sunshades sell out'],['port','🛃 Customs 5%','Coach does the math'],[PWG1,'🧾 0% tax to AED 375k','Then 9% corporate tax'],[PWG2,'💵 +$5,000','Pro starting money']],
  o:[['Dubai','Big shopping city','🏙️','#1f3f7a'],['Abu Dhabi','The capital','🕌','#5a2a6a'],['Sharjah','Lower costs','🏭','#7a3a1a'],['Ras Al Khaimah','Quiet free zone','⛰️','#1d5a44']]},
 ch:{m:'CH',n:'Swiss Pro',f:'🇨🇭',h:'alps',b:10000,ty:'co',cta:'Open my Swiss company',
  c:[['ch_hero','🏢 GmbH or AG','Your own Swiss company'],['alps','🏦 Swiss bank account','Stable franc'],['@watch','⌚ Swiss Made','Premium products'],[PWG3,'🛡️ CHF 100,000','Deposit protection'],[PWG1,'💱 Currency coach','Fix rates for big payments'],[PWG2,'💵 +$10,000','Pro starting money']],
  o:[['Zurich','Banks + business','🏦','#1f3f7a'],['Geneva','International city','⛲','#5a2a6a'],['Zug','Low-tax canton','💼','#1d5a44'],['Lugano','Swiss-Italian south','🌄','#7a3a1a']]},
 mk_kr:{m:'KR',n:'South Korea',f:'🇰🇷',h:'kr_hero2',b:1000,ty:'mk',cta:'Order my first K-beauty',
  c:[['kr_hero','🏭 Factory in Busan','Korea\'s port city'],['mask','🧖 K-beauty line','Masks, serum, toner pads'],['port','🚢 Busan → USA','Sea freight'],['@box','🏷️ English label','Ingredients + warnings'],[PWG1,'🇺🇸 FDA / MOCRA coach','Rules for cosmetics'],[PWG2,'💵 +$1,000','Starting money']]},
 mk_jp:{m:'JP',n:'Japan',f:'🇯🇵',h:'jp_hero2',b:1000,ty:'mk',cta:'Order my first gadgets',
  c:[['jp_hero','🏭 Factory in Osaka','Japan\'s trade city'],['earbuds','🎧 Earbuds','Top seller in the USA'],['keyb','⌨️ Keyboards','Loyal gamer buyers'],['castle','⭐ Premium quality','Higher price, happy buyers'],[PWG1,'📡 FCC + batteries','Coach explains labels'],[PWG2,'💵 +$1,000','Starting money']]},
 mk_br:{m:'BR',n:'Brazil',f:'🇧🇷',h:'br_hero',b:1000,ty:'mk',cta:'Order my first coffee',
  c:[['br_hero','🌱 Farm near São Paulo','Coffee country'],['beans','☕ Specialty coffee','Beans from the farm'],['coffee','🫐 Superfoods','Açaí + fresh harvest'],['port','⚓ Port of Santos','Short trip to the US East Coast'],[PWG1,'🇺🇸 FDA food rules','Coach shows each step'],[PWG2,'💵 +$1,000','Starting money']]}};
const pwcImg=n=>n[0]==='@'?PLPH[n.slice(1)]:PWCP[n];
const pwcBg=n=>/^linear/.test(n)?n:`url(${pwcImg(n)})`;
function pwcMap(c){const M=PWCM[c.m];if(!M)return '';const x=M.x,y=M.y;
 return `<svg class="pwc-map" width="250" height="165" viewBox="0 0 250 165"><path d="${M.d}" class="pwc-glow"/><path d="${M.d}" class="pwc-ln"/>
 <path d="M${x},${y} Q${(x+310)/2},${Math.min(y,33)-40} 305,58" class="pwc-rt"/><circle cx="${x}" cy="${y}" r="9" class="pwc-d1"/><circle cx="${x}" cy="${y}" r="4.5" class="pwc-d2"/><text x="290" y="50" font-size="20">🇺🇸</text></svg>`}
let PWQ=[],PWK='',PWT={},PWALL=0;
function pwcWelcome(k){const c=PWCD[k];if(!S||!c)return;PWK=k;S.pwc=S.pwc||{};
 if(!S.pwc[k]){S.pwc[k]=1;S.cash+=c.b;log(`🎁 ${c.n} bonus +${m(c.b)}`);save()}
 PWT={i:0,ship:'sea',form:'GmbH',qty:300,nm:''};
 const card=([img,t,d])=>`<div class="pw-gc" style="background${/^linear/.test(img)?':'+img:'-image:url('+pwcImg(img)+')'}"><span class="pw-ok">✓</span><div><b>${t}</b><small>${d}</small></div></div>`;
 modal(`<div class="pw"><div class="pw-hero pwc-hero" style="background-image:url(${PWCP[c.h]})">${pwcMap(c)}<div class="pw-fade"></div><div class="pw-conf">${pwConf()}</div>
 <div class="pw-ttl"><div class="k">✓ PURCHASE COMPLETE</div><h2>Welcome to<br><em>${c.n}</em> ${c.f}</h2></div></div>
 <p class="pw-s">Everything below is now yours:</p><div class="pw-grid">${c.c.map(card).join('')}</div>
 ${PWQ.length?`<button class="pri pw-cta" onclick="IA.pwcNext()">Next: ${PWQ.map(q=>PWCD[q].f+' '+PWCD[q].n).join(' · ')} →</button>`:`<button class="pri pw-cta" onclick="IA.pwcSetup()">🚀 ${PWALL?'Order my first product':c.cta} · 3 taps</button>`}</div>`);
 const md=$('#modal');if(md){md.classList.add('pw-md');md.style.zIndex=60}}
function pwcNext(){const n=PWQ.shift();if(n)pwcWelcome(n)}
function pwcOpts(){const c=PWCD[PWK];if(c.ty==='mk')return (PWALL?['mk_kr','mk_jp','mk_br','mk_kr'].map((k,i)=>PRODUCTS.filter(p=>p.mk===k)[i===3?1:0]).filter(Boolean):PRODUCTS.filter(p=>p.mk===PWK).slice(0,4)).map(p=>[p.id,p.n.replace(/\s*\(.*\)$/,''),m(p.p,2)+' in the USA',p.e,'#1f3f7a']);
 return c.ty==='cn'?c.o:c.o.map(o=>[o[0]].concat(o))}
function pwcKeep(){const i=$('#pwcName');if(i)PWT.nm=i.value.trim().slice(0,22)}
function pwcSetup(){const c=PWCD[PWK],o=pwcOpts(),ty=c.ty;
 const q1=ty==='mk'?'1 · Pick your first product 🛍️':ty==='cn'?'1 · Pick your factory city 🏭':'1 · Pick your city 📍';
 const s1=ty==='mk'?'You can add more products later.':ty==='cn'?'Each city is famous for something different.':'Your company base will be here.';
 const cur=ty==='cn'?(S.cnBrand||S.brand||''):ty==='co'?(pwcSt().co||S.brand||''):'';
 const q2=ty==='mk'?'2 · How many to order? 📦':ty==='cn'?'2 · Name your brand ✍️':'2 · Name your company ✍️';
 const q3=ty==='cn'?'3 · Where do you start? 🎪':PWK==='ch'?'3 · Which company type? 🏢':'3 · How do you ship? 🚚';
 const opt3=ty==='cn'?[['factory','🏭 Straight to the factory'],['fair','🎪 Trade fair first']]:PWK==='ch'?[['GmbH','GmbH · CHF 20,000'],['AG','AG · CHF 100,000']]:[['sea','🚢 Sea · cheaper'],['air','✈️ Air · faster']];
 const v3=ty==='cn'?(PWT.start||'factory'):PWK==='ch'?PWT.form:PWT.ship;
 modal(`<div class="pw2"><div class="pw-st"><i class="on"></i><i class="on"></i><i class="on"></i></div>
 <h3>${q1}</h3><p class="mut">${s1}</p>
 <div class="pw-cities">${o.map((x,i)=>`<div class="pw-city pwc-ec ${i===PWT.i?'sel':''}" style="background:linear-gradient(135deg,${x[4]},#0b1630)" onclick="IA.pwcPick(${i})"><em>${x[3]}</em><span>${esc(x[1])}<small>${esc(x[2])}</small></span></div>`).join('')}</div>
 <h3 style="margin-top:12px">${q2}</h3>${ty==='mk'?`<div class="pw-sel">${[[100,'100 · test'],[300,'300 · normal'],[500,'500 · big']].map(([q,l])=>`<button class="${PWT.qty===q?'on':''}" onclick="IA.pwcSet('qty',${q})">${l}</button>`).join('')}</div>`
 :`<input id="pwcName" maxlength="22" value="${esc(PWT.nm||cur)}" placeholder="${ty==='cn'?'e.g. Sunny Home':'e.g. Sunny Trade'}">`}
 <h3 style="margin-top:12px">${q3}</h3><div class="pw-sel">${opt3.map(([v,l])=>`<button class="${v3===v?'on':''}" onclick="IA.pwcSet('${ty==='cn'?'start':PWK==='ch'?'form':'ship'}','${v}')">${l}</button>`).join('')}</div>
 <button class="pri pw-cta" onclick="IA.pwcGo()">▶ ${ty==='mk'?'Order now':ty==='cn'?'Open China':'Start my company'}</button></div>`);
 const md=$('#modal');if(md){md.classList.add('pw-md');md.style.zIndex=60}}
function pwcPick(i){pwcKeep();PWT.i=i;pwcSetup()}
function pwcSet(f,v){pwcKeep();PWT[f]=f==='qty'?+v:v;pwcSetup()}
function pwcSt(){if(PWK==='uk')return ukS();if(PWK==='au')return auS();if(PWK==='ae'||PWK==='ch'){CPK=PWK;return cpS()}return {}}
function pwcGo(){pwcKeep();const c=PWCD[PWK],o=pwcOpts()[PWT.i]||pwcOpts()[0],k=PWK;const md=$('#modal');if(md){md.style.display='none';md.style.zIndex=''}
 if(c.ty==='co'){const u=pwcSt();if(PWT.nm&&!u.city)u.co=PWT.nm.replace(/\s+(ltd|limited|gmbh|ag|pty|llc)\.?$/i,'');u.pre=o[1];u.ship=PWT.ship;if(k==='ch')u.form=PWT.form;save();
  toast(c.f+' '+(u.co?esc(u.co)+' · ':'')+o[1]);if(k==='uk')ukOpen();else if(k==='au')auOpen();else cpOpen(k)}
 else if(c.ty==='cn'){if(PWT.nm)S.cnBrand=PWT.nm;cnS().intro=1;save();cnOpen();setTimeout(()=>{try{PWT.start==='fair'?cnFair():cnTap(o[0])}catch(e){}},80);toast('🇨🇳 '+(PWT.nm?esc(PWT.nm)+' · ':'')+o[1])}
 else{S.pwcPref={pid:o[0],qty:PWT.qty,ship:PWT.ship};save();try{bxShopClose()}catch(e){}go('source');setTimeout(()=>{try{startOrder(o[0])}catch(e){}},120)}
 PWALL=0}
/* hooks: after a NEW purchase show the celebration instead of jumping straight in */
{const _g=grant;grant=function(k,silent){const had=!!OWN[k];_g(k,silent);if(!silent&&!had&&PWCD[k]&&S&&!titleOn()){try{cnClose()}catch(e){}try{ukClose()}catch(e){}try{auClose()}catch(e){}try{cpClose()}catch(e){}setTimeout(()=>pwcWelcome(k),80)}}}
{const _b=bxGrant;bxGrant=function(k,silent){const was=['mk_kr','mk_jp','mk_br'].filter(x=>!bxOwn(x)),had=!!OWN[k];const r=_b(k,silent);
 if(!silent&&!had&&S&&!titleOn()&&(PWCD[k]||k==='mk_all')){const q=k==='mk_all'?was:[k];if(q.length){PWQ=q.slice(1);PWALL=q.length>1;setTimeout(()=>pwcWelcome(q[0]),80)}}return r}}
/* city chosen in the celebration → skip the city step once */
{const _s=ukStep;ukStep=function(){const u=ukS();if(u.step===4&&u.pre&&!u.city){u.city=u.pre;u.step=5;save();try{ukRef()}catch(e){}toast('📍 Base: '+u.city)}return _s()}}
{const _s=auStep;auStep=function(){const u=auS();if(u.step===4&&u.pre&&!u.city){u.city=u.pre;u.step=5;save();try{auRef()}catch(e){}toast('📍 Base: '+u.city)}return _s()}}
{const _s=cpStep;cpStep=function(){const u=cpS(),cs=CPK==='ae'?3:6;if(u.step===cs&&u.pre&&!u.city){u.city=u.pre;u.step=cs+1;save();try{cpRef()}catch(e){}toast('📍 Base: '+u.city)}return _s()}}
/* shipping choice → highlighted route */
function pwcMark(sel,rt,fn,pref){if(!pref)return;const j=rt.findIndex(r=>r[0]===pref);if(j<0)return;const el=[...document.querySelectorAll(sel+' .cn-opt')].find(e=>(e.getAttribute('onclick')||'').includes(fn+'('+j+')'));if(el&&!el.querySelector('.pwc-yc')){el.classList.add('pwc-pref');el.insertAdjacentHTML('beforeend','<span class="pwc-yc">⭐ your choice</span>')}}
{const _r=ukRoute;ukRoute=function(){const r=_r.apply(this,arguments);pwcMark('#ukSheet',UK_RT,'IA.ukGo',ukS().ship);return r}}
{const _r=auRoute;auRoute=function(){const r=_r.apply(this,arguments);pwcMark('#auSheet',AU_RT,'IA.auGo',auS().ship);return r}}
{const _r=aePick;aePick=function(){const r=_r.apply(this,arguments);CPK='ae';pwcMark('#cpSheet',CP.ae.routes,'IA.aeGo',cpS().ship);return r}}
{const _h=cpHome;cpHome=function(){const r=_h.apply(this,arguments);if(CPK==='ch'&&cpS().form==='AG'){const s=$('#cpSheet');if(s)s.innerHTML=s.innerHTML.replace(/ GmbH · /,' AG · ')}return r}}
/* market packs: quantity + shipping choice pre-filled in the order */
{const _o=orderModal;orderModal=function(){const P0=S&&S.pwcPref,d=draft;
 if(P0&&d&&d.pid===P0.pid){if(d.step==='qty'&&!d.qty)d.qty=Math.max(P0.qty,d.sup?d.sup.moq:0);
  if(d.step==='freight'&&d.mi==null&&d.qty){const p=P(d.pid);d.modes=d.modes||modesFor(d.origin,S.market,d.qty*p.v,d.qty*p.w);
   const want=P0.ship==='air'?['air','exp']:['lcl','sea','fcl'];let i=-1;for(const w of want){i=d.modes.findIndex(x=>x.k===w&&!(w==='fcl'&&!scaled()));if(i>=0)break}if(i>=0)d.mi=i;S.pwcPref=null;save()}}
 return _o()}}
/* offer screens: same photo + gold map banner as USA Pro */
const PWCT={cn:'Buy from the <em>factory</em><br>– ship to the USA',uk:'Your own <em>UK company</em><br>– sell to 68M Brits',au:'Your own <em>Pty Ltd</em><br>– sell across Australia',ae:'Your <em>Dubai</em> company<br>– gateway to the Gulf',ch:'Your <em>Swiss</em> company<br>+ Swiss bank account',mk_kr:'<em>K-beauty</em> from Busan<br>– sold in the USA',mk_jp:'<em>Electronics</em> from Osaka<br>– sold in the USA',mk_br:'<em>Coffee</em> from Brazil<br>– sold in the USA'};
function pwcBan(k){if(k==='mk_all')return `<div class="usb-ban pwc-tri">${['mk_kr','mk_jp','mk_br'].map(q=>`<div style="background-image:url(${PWCP[PWCD[q].h]})"><b>${PWCD[q].f}</b></div>`).join('')}<div class="pwc-trif"></div><div class="usb-h">#3 new markets<br>– <em>one price</em></div></div>`.replace('#3','3');
 const c=PWCD[k];return `<div class="usb-ban" style="background-image:linear-gradient(90deg,#0b1630b8 0%,#0b163040 42%,#0b163000 65%),url(${PWCP[c.h]})"><div class="usb-map">${pwcMap(c)}</div><span class="usb-pop" style="left:58%;top:30%">+$${k==='ch'?'250':'18'}</span><span class="usb-pop" style="left:78%;top:58%;animation-delay:1.3s">+$${k==='ch'?'90':'24'}</span><div class="usb-h">${PWCT[k]}</div></div>`}
{const _r=roOffer;roOffer=function(o){try{if(o&&(PWCD[o.buy]||o.buy==='mk_all'))o=Object.assign({},o,{ban:pwcBan(o.buy)})}catch(e){}return _r(o)}}
/* new game (game screen): after the welcome window closes, zoom into the chosen country, then out to the whole world */
let PWZ=0;
function pwZoom(){if(!PWZ||!S||!mapEl)return;PWZ=0;try{document.body.classList.add('pwz');setTimeout(()=>{try{mW=mapEl.clientWidth||mW;mH=mapEl.clientHeight||mH;goLL(S.home[0],S.home[1],150,1300)}catch(e){}},80);setTimeout(()=>{try{const w=FW*1.02;goTo(FW/2,FH*.5,w,2800)}catch(e){}setTimeout(()=>{document.body.classList.remove('pwz');setTimeout(()=>{try{mW=mapEl.clientWidth||mW;mH=mapEl.clientHeight||mH;const w=FW*1.02,asp=mH/mW;goTo(FW/2,FH*.5+w*asp*.12,w,600)}catch(e){}},120)},3300)},2600)}catch(e){document.body.classList.remove('pwz')}}
{const _s=start;start=function(){const r=_s.apply(this,arguments);PWZ=1;return r}}
{const _c=closeM;closeM=function(){const r=_c.apply(this,arguments);if(PWZ)setTimeout(pwZoom,250);return r}}
/* setup screen: big START GAME button, and scroll down to it after a country is picked */
const pwStartBtn=()=>[...document.querySelectorAll('button.pri')].find(x=>(x.getAttribute('onclick')||'')==='IA.start()');
{const _r=renderStart;renderStart=function(){const r=_r.apply(this,arguments);const b=pwStartBtn();if(b){b.innerHTML='▶ START GAME';b.classList.add('pw-startg')}return r}}
{const _p=pickCountry;pickCountry=function(){const r=_p.apply(this,arguments);[450,1100].forEach(t=>setTimeout(()=>{const b=pwStartBtn();if(b&&!S)b.scrollIntoView({behavior:'smooth',block:'center'})},t));return r}}
