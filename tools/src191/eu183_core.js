/* ---- trade logic for the new origins ---- */
{const _df=destFor;destFor=function(o,mk){if(E3MOD[o]){if(mk==='EU')return 'DE';if(o==='OC'||o==='OV')return 'USW';return 'USE'}return _df(o,mk)}}
{const _mf=modesFor;modesFor=function(o,mkt,vol,kg){if(!E3MOD[o])return _mf(o,mkt,vol,kg);
 const M=[],R=(a,b)=>Math.round(rnd(a,b)),eu=mkt==='EU',inEU=eu&&EU_ORIG.includes(o),asia=o==='OC'||o==='OV',land=['XA','XH','XK','XZ','OA'].includes(o),tr=land&&!eu?' · truck to Hamburg first':'';
 if(kg<=600)M.push({k:'exp',n:'Express courier',ic:'✈️',days:R(5,7),cost:Math.max(90,kg*9.5)});
 if(inEU){M.push({k:'truck',n:'Truck',ic:'🚚',days:R(2,5),cost:Math.max(180,kg*.38)+120,note:'Inside the EU: no customs'});return M}
 if(eu&&o==='ON'){M.push({k:'truck',n:'Truck',ic:'🚚',days:R(3,5),cost:Math.max(200,kg*.42)+160,note:'Norway → EU: customs at the border'});M.push({k:'air',n:'Air freight',ic:'✈️',days:R(2,4),cost:Math.max(250,kg*5)+180});return M}
 M.push({k:'air',n:'Air freight',ic:'✈️',days:R(asia?6:5,asia?9:8),cost:Math.max(250,kg*5.6)+180});
 const sd=asia?(eu?[30,38]:[18,26]):[12,18],ex=land&&!eu?2:0;
 M.push({k:'lcl',n:'Ship — shared container (LCL)'+tr,ic:'🚢',days:R(sd[0]+ex+6,sd[1]+ex+8),cost:Math.max(450,vol*95)+350+(ex?Math.max(120,kg*.2):0),note:'Cheapest for small orders'});
 M.push({k:'fcl',n:'Ship — full container (FCL)'+tr,ic:'🚢',days:R(sd[0]+ex,sd[1]+ex),cost:Math.ceil(Math.max(1,vol)/33)*(asia?4600:3900)+(ex?650:0)});
 return M}}
{const _dc=dutyCalc;dutyCalc=function(p,o,mkt,val,mk){if(!E3MOD[o])return _dc(p,o,mkt,val,mk);
 if(mkt==='US'&&E3EU15.includes(o)){const r=_dc({...p,mfn:0},'XX',mkt,val,mk),L=r.L.slice();const rate=Math.max(p.mfn||0,.15);
  L.splice(0,1,[o==='ON'?'Norway goods: about 15% in total (can change)':'EU goods: 15% in total (can change)',val*rate]);return {L,t:L.reduce((a,x)=>a+x[1],0)}}
 if(mkt!=='US'&&o==='ON'){return _dc(p,'XX',mkt,val,mk)}
 return _dc(p,E3MOD[o],mkt,val,mk)}}
{const _dh=dutyHint;dutyHint=function(p,k){if(!E3MOD[k])return _dh(p,k);if(S.market!=='EU'&&E3EU15.includes(k))return 'US tariff 15% total';if(S.market==='EU'&&k==='ON')return `EU duty ~${Math.round(p.eu*100)}%`;return _dh(p,E3MOD[k])}}
{const E3SUP={PB:['Porto Cork & Ceramics Lda','Aveiro Food Export','New Braga Trader'],EB:['Valencia Olive Co-op','La Mancha Saffron Farms','New Alicante Trader'],XA:['Vienna Glass Works','Styria Oil Mill','New Linz Trader'],XH:['Kalocsa Paprika Mill','Herend-area Porcelain Studio','New Pest Trader'],XK:['Bratislava Wood Toys','Tatra Glass Studio','New Nitra Workshop'],XZ:['Bohemia Glass Studio','Prague Crystal Co.','New Brno Trader'],XP:['Gdańsk Amber House','Bolesławiec Stoneware','New Kraków Lab'],OC:['Xiamen Outdoor Factory','Ningbo Gear Trading','New Fujian Workshop'],OV:['Saigon Outerwear Factory','Dong Nai Down Co.','New Binh Duong Workshop'],OI:['Montebelluna Boot Factory','Dolomites Leather Works','New Treviso Workshop'],OA:['Tyrol Ski Works','Innsbruck Helmet Lab','New Salzburg Trader'],ON:['Oslo Wool Mill','Bergen Knitwear','New Trondheim Studio']};
 const _sf=suppliersFor;suppliersFor=function(p,o){const N=E3SUP[o];if(!N)return _sf(p,o);const b=p.src[o],mq=p.moq||100,m2=Math.max(1,Math.round(mq*.5)),m3=Math.max(1,Math.round(mq*1.5));
 return [{n:N[0],tag:'Verified · 10 yrs',mult:1,q:.96,moq:mq,ver:true},{n:N[1],tag:'Trading company · 5 yrs',mult:1.06,q:.91,moq:m2},{n:N[2],tag:'New · no reviews',mult:.9,q:.74,moq:m3}].map(x=>({...x,price:r2(b*x.mult)}))}}
/* seasons: ski gear in winter, hiking gear in summer, ornaments before Christmas */
{const SK=['od_sboot','od_ski','od_helm','od_down','od_merino','od_sweat'],SU=['od_tent','od_pack','od_shell','od_mboot'];
 const _ds=daySales;daySales=function(){const keep=[];try{if(S&&S.day!=null){const mo=new Date(2027,0,1+(S.day||0)).getMonth();const win=[10,11,0,1].includes(mo),sum=[3,4,5,6,7,8].includes(mo),xm=[8,9,10,11].includes(mo);
  PRODUCTS.forEach(p=>{let f=1;if(SK.includes(p.id))f=win?1.8:.6;else if(SU.includes(p.id))f=sum?1.6:.7;else if(p.id==='ce_orn')f=xm?2:.5;if(f!==1){keep.push([p,p.d]);p.d=p.d*f}})}}catch(e){}
  try{return _ds.apply(this,arguments)}finally{keep.forEach(([p,d])=>p.d=d)}}}
/* bundles */
{const _b=bxGrant;bxGrant=function(k,silent){const g=Object.values(E3G).find(x=>x.all===k);if(!g)return _b(k,silent);
 const was=g.keys.filter(x=>!OWN[x]);g.keys.forEach(x=>OWN[x]=true);OWN[k]=true;saveOwn();try{bxStars()}catch(e){}
 if(silent)return;try{closeM()}catch(e){}try{bxShopClose()}catch(e){}try{e3Close()}catch(e){}toast('⭐ '+bxS(k));
 if(S&&!titleOn()){render();if(was.length){PWQ=was.slice(1);PWALL=false;setTimeout(()=>pwcWelcome(was[0]),120)}}}}
function e3AllOffer(gk){const g=E3G[gk],prods=PRODUCTS.filter(p=>g.keys.includes(p.mk));
 const prev=prods.slice(0,8).map(p=>{const src=Object.values(p.src)[0];return `<div class="ro-mini"><div class="ro-mt">${p.e} ${p.n}</div><div class="ro-mr"><span>Factory price</span><b>${m(src,2)}</b></div><div class="ro-mr good"><span>Sells for</span><b>${m(p.p,2)}</b></div></div>`}).join('');
 const img=PWCP[PWCD[g.keys[0]].h];
 roOffer({ban:`<div class="ro-ill"><div style="width:100%;height:100%;min-height:180px;background:url(${img}) center/cover"></div></div>`,ic:BXI[g.all].ic,t:bxS(g.all),price:bxPrice(g.all),buy:g.all,
  stats:[[String(g.keys.length),'countries'],[String(prods.length),'products'],[g.save.replace('Save ','−'),'save'],['∞','forever']],
  tiles:g.pins.map(([k,lo,la,f,n])=>[f,n,MKO[k].tiles[5][1]]),prev,note:bx(g.all+'_d')})}
/* ---- group map mode (like Fashion): Iberia · Central Europe · Outdoor & Ski ---- */
let E3ON=null;
function e3HideTags(){try{[...document.querySelectorAll('#ovl text')].filter(x=>/Seller/.test(x.textContent)).forEach(x=>{const g=x.parentElement;if(g)g.style.display=E3ON?'none':''})}catch(e){}}
{const _dg=drawGame;drawGame=function(){const r=_dg.apply(this,arguments);if(E3ON)e3HideTags();return r}}
const E3STAR=(c,c2)=>`<g class="e3-st"><path d="M0-11.5l3.4 7 7.6 1.1-5.5 5.4 1.3 7.6L0 7.1l-6.8 3.5 1.3-7.6-5.5-5.4 7.6-1.1z" fill="${c}" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/><circle r="2.6" fill="${c2}"/></g>`;
const E3SNO='<g class="e3-sn"><circle r="9" fill="#ffffff" stroke="#4cc9f0" stroke-width="2"/><path d="M0-6v12M-5.2-3l10.4 6M-5.2 3l10.4-6" stroke="#0a6f99" stroke-width="1.6" stroke-linecap="round"/></g>';
function e3Flag(fl){return (FL[fl]||'').replace('class="flg"','class="flg" width="20" height="13.3" x="-10" y="-6.65"')}
function e3Pins(){const g=$('#bxStars');if(!g)return;g.querySelectorAll('.e3p').forEach(e=>e.remove());
 g.querySelectorAll('.bx-star[data-k]').forEach(t=>{const i=t.querySelector('.bxs-i');if(i&&/^§G/.test(i.textContent)){const gk=i.textContent.slice(2),G=E3G[gk];i.textContent='';i.style.display='none';if(!t.querySelector('.e3-st'))i.insertAdjacentHTML('afterend',E3STAR(G.col,G.col2));t.classList.add('e3m')}});
 if(!E3ON)return;const G=E3G[E3ON];
 let h=G.pins.map(([k,lo,la,f,n,fl])=>{const [x,y]=cnP(lo,la),own=bxOwn(k);return `<g class="bx-star mk e3p${own?' own':''}" data-x="${x}" data-y="${y}" data-k="${k}"><circle r="13" class="bxs-c"/><svg x="-10" y="-6.65" width="20" height="13.3" viewBox="0 0 30 20">${(FL[fl]||'').replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'')}</svg>${own?'<g transform="translate(9,-9)"><circle r="5.5" fill="#2ecc8f"/><text y="2.6" text-anchor="middle" style="font-size:7px;fill:#fff;font-weight:800">✓</text></g>':''}</g>`}).join('');
 if(E3ON==='od')h=E3SNOW.map(([lo,la,n])=>{const [x,y]=cnP(lo,la);return `<g class="bx-star e3p e3s" data-x="${x}" data-y="${y}" style="pointer-events:none"><g transform="scale(.72)">${E3SNO}</g></g>`}).join('')+h;
 g.insertAdjacentHTML('beforeend',h);bxStarsScale()}
{const _bs=bxStars;bxStars=function(){const r=_bs.apply(this,arguments);try{e3Pins()}catch(e){}return r}}
function e3Sheet(){let el=$('#e3Sheet');if(!E3ON){if(el)el.remove();return}
 if(!el){document.body.insertAdjacentHTML('beforeend','<div id="e3Sheet"></div>');el=$('#e3Sheet')}
 const G=E3G[E3ON],all=G.keys.every(k=>bxOwn(k)),any=G.keys.some(k=>bxOwn(k));el.style.setProperty('--gc',G.col);
 el.innerHTML=`<div class="fs-h"><b>${G.n}</b><small>${G.sub}</small></div>
 <div class="fs-ch" style="grid-template-columns:repeat(${G.keys.length},1fr)">${G.pins.map(([k,lo,la,f,n,fl])=>{const own=bxOwn(k);return `<button class="fs-c${own?' own':''}" onclick="IA.e3Pick('${k}')"><span class="fs-f e3f">${e3FlagH(fl)}</span><span class="fs-n">${n}</span><b>${own?'✓ Yours':bxPrice(k)}</b>${own?'':`<em class="e3st">or ${tpCost(k)} ★</em>`}</button>`}).join('')}</div>
 ${all?'':`<button class="fs-all" onclick="IA.e3All('${E3ON}')"><span>👑 <span>${bxS(G.all)}</span></span><b>${bxPrice(G.all)}</b><small>${G.save} · or ${tpCost(G.all)} ★</small></button>${e3Tp(G.all)}`}
 ${any?`<button class="fs-go" onclick="IA.e3Go()">Order now</button>`:''}
 <button class="fs-no" onclick="IA.e3Close()">Not now</button><p class="fs-d">A learning game. Game money only. No income guaranteed.</p>`;try{txRun(el)}catch(e){}}
function e3Tp(k){const o=tpGet(),c=tpCost(k),ok=o.p>=c,w=Math.min(100,Math.round(o.p/c*100));
 return `<div class="e3tp"><div class="e3tp-h"><b>★ ${o.p} / ${c}</b><span>Earn stars by trading — free</span></div><div class="tp-bar"><i style="width:${w}%"></i></div>${ok?`<button class="e3tp-go" onclick="IA.tpUnlock('${k}');IA.e3Close()">Unlock all with ${c} ★</button>`:`<button class="e3tp-lnk" onclick="IA.e3Close();IA.tpPath()">See your trading path ›</button>`}</div>`}
function e3FlagH(fl){return (FL[fl]||'').replace('class="flg"','class="flg" style="width:24px;height:16px;border-radius:2px"')}
function e3Apply(){document.body.classList.toggle('e3-on',!!E3ON);['ib','ce','od'].forEach(g=>document.body.classList.toggle('e3-'+g,E3ON===g));
 const nm=E3ON?E3G[E3ON].names:[];document.querySelectorAll('#map path.cty').forEach(p=>p.classList.toggle('e3c',!!E3ON&&nm.includes(p.dataset.n)));
 e3HideTags();
 e3Sheet();try{bxStars()}catch(e){}if(E3ON){try{if(S)S.follow=false}catch(e){}try{fit(E3G[E3ON].fit)}catch(e){}}}
function e3Open(g){if(typeof FSON!=='undefined'&&FSON){try{fsToggle()}catch(e){}}E3ON=g;e3Apply()}
function e3Close(){if(!E3ON)return;E3ON=null;e3Apply()}
function e3Pick(k){e3Close();bxStarTap(k)}
function e3All(g){e3AllOffer(g)}
function e3Go(){const G=E3G[E3ON];e3Close();try{srch='';filt=PRODUCTS.find(p=>G.keys.includes(p.mk)&&bxOwn(p.mk)).cat}catch(e){}go('source')}
{const _t=bxStarTap;bxStarTap=function(k){const g=Object.keys(E3G).find(x=>E3G[x].all===k);if(g)return e3Open(g);return _t.apply(this,arguments)}}
{const _ft=typeof fsToggle==='function'?fsToggle:null;if(_ft){fsToggle=function(){if(E3ON)e3Close();return _ft.apply(this,arguments)}}}
/* ---- Brazil Pro: $4.99, more products, real 2026 rules ---- */
BXI.mk_br.price='$4.99';
try{BST.mk_br.en='Brazil Pro · coffee, leather, gems';BST.mk_br_d.en='São Paulo, Santos, Minas Gerais, Franca · 7 products';BST.mk_br_h.en='Coffee, açaí, leather shoes, gemstones, Brazil nuts, cachaça — Nina explains the 2026 US rules'}catch(e){}
PRODUCTS.push({id:'bshoe',n:'Leather shoes from Franca',e:'👞',src:{BR:24},w:1.1,v:.008,p:99.99,d:30,mfn:.085,c301:0,eu:.08,req:['LABEL'],fee:14,cat:'Fashion',mk:'mk_br',moq:150},
 {id:'bgem',n:'Amethyst geode · Minas Gerais',e:'💎',src:{BR:9},w:1.5,v:.003,p:49.99,d:25,mfn:0,c301:0,eu:0,req:['LABEL'],fee:7.5,cat:'Home & gifts',mk:'mk_br',moq:100},
 {id:'bnut',n:'Brazil nuts 500 g',e:'🌰',src:{BR:4.8},w:.55,v:.001,p:16.99,d:35,mfn:0,c301:0,eu:0,req:['FDAF','AFLA'],fee:2.6,cat:'Coffee & superfoods',mk:'mk_br',moq:400},
 {id:'bcach',n:'Cachaça 700 ml',e:'🥃',src:{BR:7.5},w:1.3,v:.002,p:32.99,d:20,mfn:.02,c301:0,eu:.05,req:['FDAF','TTB'],fee:5,cat:'Coffee & superfoods',mk:'mk_br',moq:200});
try{Object.assign(HUB.mk_br,{n:'Brazil Pro',b:4000,need:['FDA registration + Prior Notice for food','Aflatoxin test for Brazil nuts','TTB label + importer permit for cachaça','Material label on leather shoes'],no:['Health claims on food','Cachaça without TTB approval','Copies of famous shoe brands'],plus:['Coffee and beef: no extra US tariff','Brazil is the world’s biggest coffee grower','Santos → New Jersey in about 14 days']});HUB.mk_br.cards[2]=['cash',2,'💵 +$4,000','Starting money']}catch(e){}
try{PWCD.mk_br.b=4000;PWCD.mk_br.n='Brazil Pro'}catch(e){}
{const BR_FREE=['bcoffee','bacai'];const _dc=dutyCalc;dutyCalc=function(p,o,mkt,val,mk){const r=_dc(p,o,mkt,val,mk);if(o!=='BR'||mkt!=='US'||!p)return r;const L=r.L.slice();
 L.splice(1,0,BR_FREE.includes(p.id)?['Coffee and açaí: no extra US tariff in 2026',0]:['Extra US tariff 2026 (Sec. 301): 25% (can change)',val*.25]);return {L,t:L.reduce((a,x)=>a+x[1],0)}}}
{const _dh=dutyHint;dutyHint=function(p,k){if(k==='BR'&&S.market!=='EU'&&p)return ['bcoffee','bacai'].includes(p.id)?'0% extra tariff':`US duty ~${Math.round(((p.mfn||0)+.25)*100)}%`;return _dh(p,k)}}
/* ---- 📰 News button next to Nina ---- */
const E3VER='1.9.1';
const E3NEWS=[{v:'1.9.1',d:'January 2027',it:[['neo','🌃 Neon night map','Tap 🎨 next to the zoom buttons · Neon, Classic or Bright','th'],['fs_leather','🇮🇹 All of Italy','Florence fashion and Italian espresso machines, no Level 4 needed','it']]},
 {v:'1.9.0',d:'January 2027',it:[['e3_hikers','🎯 Challenges','Under ⭐ Levels · new goals every week, rewards in ★','ch'],['e3_pl_gdansk','🎁 Everything pack','Every level, country, market and style item in one purchase','ev'],['e3_hu_danube','💬 Replies inside the game','Custom Version: our answer now also appears in the game','cv'],['e3_ski_slope','🏔️ Outdoor & Ski industry','Tap the blue star on Greenland · skis, boots, jackets, tents','od'],['e3_pt_lisbon','🇵🇹 Iberia Pro','Portugal and Spain · olive oil, cork, sardines','ib'],['e3_cz_prague','🇪🇺 Central Europe','Austria, Hungary, Slovakia, Czechia, Poland','ce'],['br_hero','🇧🇷 Brazil Pro','São Paulo, Santos, Minas Gerais · real 2026 rules','br']]},
 {v:'1.8.2',d:'December 2026',it:[['sf_hero','🦐 Seafood Pro','Shrimp, salmon, cod and tuna for the USA',''],['ach','🏆 20 achievements','Under ⭐ Levels',''],['rem','🔔 Reminders you choose','Max one a day, only what you tick','']]}];
function e3NewsSeen(){try{return localStorage.getItem('pd-news')===E3VER}catch(e){return true}}
function e3NewsBtn(){if(!S||titleOn())return;const host=document.querySelector('#bxGrab'),zt=host&&host.querySelector('.m6-t');if(!host||!zt)return;let b=$('#e3News');
 if(!b||b.parentElement!==host){if(b)b.remove();host.insertAdjacentHTML('beforeend','<button id="e3News" onclick="event.stopPropagation();IA.e3News()"><span>📰 NEWS</span><i></i></button>');b=$('#e3News')}
 b.style.setProperty('display','inline-flex','important');const hr=host.getBoundingClientRect(),zr=zt.getBoundingClientRect();b.style.top=Math.round(zr.top-hr.top+(zr.height-b.offsetHeight)/2)+'px';
 b.classList.toggle('new',!e3NewsSeen())}
function e3News(){try{localStorage.setItem('pd-news',E3VER)}catch(e){}e3NewsBtn();
 const img=k=>k==='neo'?'linear-gradient(135deg,#0b1630 0%,#1b2a6b 55%,#ff3dbb 130%)':k==='ach'?'linear-gradient(135deg,#f5c242,#d9a441)':k==='rem'?'linear-gradient(135deg,#4a2a9e,#14244a)':`url(${PWCP[k]}) center/cover`;
 modal(`<div class="row sp"><h2>📰 News</h2><button class="sm" onclick="IA.closeM()">✕</button></div>`+E3NEWS.map((n,i)=>`<div class="e3n-v${i?' old':''}"><span>Version ${n.v}</span><small>${n.d}</small></div>`+n.it.map(([im,t,d,go])=>`<div class="e3n-c${i?' old':''}"${go?` onclick="IA.e3NewsGo('${go}')"`:''}><div class="e3n-i" style="background:${img(im)}"></div><div class="e3n-t"><b>${t}</b><small>${d}</small></div>${go?'<span class="e3n-b">Open</span>':''}</div>`).join('')).join('')+`<p class="mut" style="text-align:center;margin-top:10px;font-size:12px">A learning game. Game money only.</p>`);try{txRun($('#mbox'))}catch(e){}}
function e3NewsGo(g){if(g==='ch')return IA.chOpen();if(g==='th'&&IA.thSheet)return IA.thSheet();if(g==='it'&&IA.itOffer){closeM();return IA.itOffer()}closeM();setTimeout(()=>{if(g==='ch')return IA.chOpen();if(g==='ev'||g==='cv')return go('home');if(g==='br')return bxStarTap('mk_br');go('home');setTimeout(()=>e3Open(g),120)},180)}
{const _r=render;render=function(){const x=_r.apply(this,arguments);try{e3NewsBtn()}catch(e){}try{if(E3ON&&!$('#e3Sheet'))e3Sheet()}catch(e){}return x}}
setInterval(()=>{try{if(S&&!$('#e3News'))e3NewsBtn()}catch(e){}},1500);
Object.assign(window,{__e3:{e3Open,e3Close}});
setTimeout(()=>{try{Object.assign(window.IA,{e3Pick,e3All,e3Go,e3Close,e3Open,e3News,e3NewsGo})}catch(e){}},0);
