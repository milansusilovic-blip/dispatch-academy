/* ===== 1.5.0 TEST: Private Life (USA Pro) + Luxury Life $1.99 + Save slots ===== */
const PLPH=/*PLPH*/{}/*PLPH_END*/;
LVL.lux={id:'pd_luxury_life',price:'$1.99',name:'Luxury Life'};
const plLuxOwned=()=>!!OWN.lux;
// [id,tab,photo,name,place,short,long,price,mode,monthly[[icon,label,$]],lux]
// mode: 'rent' (monthly only) | 'home' (20% down + mortgage) | 'car' (buy or lease) | 'buy' (one time) | 'trip' (repeatable)
const PLI=[
['apt','home','apt','Studio with a view','Chicago, IL','Bright 1-bedroom high up, close to the river and trains.','Most people in big US cities rent first. You pay one month as a deposit and then rent every month. No down payment, and you can move out anytime.',1500,'rent',[['🔑','Rent',1500]],0],
['house','home','house','Family house','Austin, TX','4 bedrooms, garage, quiet street. No state income tax in Texas.','Buying a home in the USA: you pay about 20% as a down payment, the bank lends the rest (a mortgage, about 7% interest for 30 years). Every year you also pay property tax and home insurance.',350000,'home',[['🏦','Mortgage',1862],['🧾','Property tax',525],['🛡️','Insurance',200]],0],
['cabin','home','cabin','Ski chalet','Colorado','Wooden chalet near the ski slopes. Snow from November to April.','A weekend home in the mountains. Snow removal and heating cost more in winter, and many owners rent the chalet to tourists when they are away.',680000,'home',[['🏦','Mortgage',3618],['🧾','Property tax',283],['❄️','Snow + heating',400]],1],
['miami','home','miami','Penthouse with ocean view','Miami Beach, FL','Top floor, ocean view, pool and gym in the building.','Condo owners pay a monthly HOA fee for the pool, gym and building. In Florida, flood and storm insurance is a big extra cost.',1200000,'home',[['🏦','Mortgage',6384],['🏢','HOA fee',1500],['🌀','Flood insurance',600]],1],
['villa','home','villa','Villa with pool','Los Angeles, CA','Stone villa, infinity pool and a view over the hills.','The dream house. In California the property tax is about 1.1% of the price every year, plus pool care and a gardener.',3400000,'home',[['🏦','Mortgage',18088],['🧾','Property tax',3117],['🏊','Pool + garden',600]],1],
['ebike','car','ebike','City e-bike','Any city','Beat the traffic. Charge it at home overnight.','The cheapest way to get around a US city. No insurance or parking needed.',1200,'buy',[['⚡','Power',5]],0],
['sedan','car','sedan','Used sedan','Any city','A reliable car for everyday driving.','A used car costs less, but you still pay insurance and gas every month. In the USA almost everyone needs a car.',12500,'buy',[['🛡️','Insurance',150],['⛽','Gas',180]],0],
['pickup','car','pickup','Pickup truck','Any city','Tows your boat and hauls your boxes to the warehouse.','Pickups are the best-selling vehicles in the USA. Pay all at once, or lease and pay every month.',48000,'car',[['🛡️','Insurance',190],['⛽','Gas',250]],0],
['ev','car','ev','Electric SUV','Any city','Quiet, fast and cheap to run. Plug in at home.','Charging at home costs much less than gas. Leasing is popular for electric cars because the technology changes fast.',62000,'car',[['🛡️','Insurance',170],['⚡','Power',60]],0],
['sports','car','sports','Sports coupe','Any city','0–60 mph in 4 seconds. Fun, but insurance is high!','Fast cars cost much more to insure, especially for young drivers. Fun to drive – expensive to keep.',95000,'car',[['🛡️','Insurance',400],['⛽','Gas',300]],1],
['fishing','boat','fishing','Fishing boat','Tampa, FL','Weekend trips in the Gulf. Needs a dock or a trailer.','A boat needs a place to stay (a dock or a marina), fuel and some care every year.',38000,'buy',[['⚓','Dock',300],['⛽','Fuel',150]],0],
['sailboat','boat','sailboat','Sailboat 34 ft','San Diego, CA','Sail at sunset with the wind – almost no fuel.','Sailboats use the wind, so fuel is cheap. Marina fees and yearly care (about 10% of the price) are the big costs.',145000,'buy',[['⚓','Marina',650],['🔧','Upkeep',1200]],0],
['yacht','boat','yacht','Motor yacht 120 ft','Fort Lauderdale, FL','Crew, chef and five cabins. The final dream.','A superyacht needs a full crew, fuel and a big marina berth. Owners often spend 10% of the price every year just to keep it.',9500000,'buy',[['👨‍✈️','Crew',40000],['⚓','Marina',9000]],1],
['watch','life','watch','Classic watch','Gift to yourself','A steel chronograph for your first big month.','A one-time treat. Nina says: buy it when your business has a safety cushion, not before!',2400,'buy',[],0],
['hawaii','life','hawaii','Vacation in Hawaii','Waikiki, HI','One week of sun, surf and rest.','Rest is part of business too. Flights, hotel and food for one week.',6500,'trip',[],0],
['jet','life','jet','Private jet trip','Any US city','Fly anywhere in the USA on your own schedule.','Renting a private jet costs thousands of dollars per hour of flight. A real luxury!',25000,'trip',[],1]];
const plGet=id=>PLI.find(x=>x[0]===id);
let PLTAB='home';
function plS(){S.pl=S.pl||{own:{},next:null,trips:0};if(S.pl.next==null)S.pl.next=S.day+30;return S.pl}
function plMonthly(){const P=plS();let t=0;for(const id in P.own){const x=plGet(id),o=P.own[id];if(!x)continue;
 if(o.m==='trip')continue;x[9].forEach(c=>{t+=c[2]});if(o.m==='lease')t+=plLease(x)}return t}
const plLease=x=>Math.round(x[7]*0.0125/10)*10-1;
const plUp=x=>x[8]==='home'?Math.round(x[7]*0.2):x[8]==='rent'?x[7]:x[7];
const plCash=()=>S?S.cash-reserve():0;
function plCard(x){const P=plS(),o=P.own[x[0]],pro=bxUSA(),lux=x[10]&&!plLuxOwned();
 const sub=x[8]==='rent'?'per month':x[8]==='home'?'down '+m(plUp(x)):x[8]==='car'?'or lease '+m(plLease(x))+'/mo':x[8]==='trip'?'per trip':'one time';
 const need=x[8]==='rent'?x[7]:plUp(x);
 let bt;
 if(!pro)bt=`<button class="pl-bt l" onclick="event.stopPropagation();IA.plToUsa()">🔒 USA Pro</button>`;
 else if(o)bt=`<button class="pl-bt g" onclick="event.stopPropagation();IA.plItem('${x[0]}')">${o.m==='rent'?'Your home':'Owned'}</button>`;
 else if(lux)bt=`<button class="pl-bt x" onclick="event.stopPropagation();IA.plLux()">🔓 Luxury ${priceOf('lux')}</button>`;
 else if(plCash()<need)bt=`<button class="pl-bt l" onclick="event.stopPropagation();IA.plItem('${x[0]}')">🔒 Need ${m(need)}</button>`;
 else bt=`<button class="pl-bt" onclick="event.stopPropagation();IA.plItem('${x[0]}')">${x[8]==='rent'?'Rent':x[8]==='trip'?'Book':'Buy'}</button>`;
 return `<div class="pl-card" onclick="IA.plItem('${x[0]}')"><div class="pl-pic" style="background-image:url(${PLPH[x[2]]})"><span class="pl-chip">📍 ${x[4]}</span>${o?'<span class="pl-ok">✓ '+(o.m==='rent'?'RENTED':'OWNED')+'</span>':x[10]?'<span class="pl-lux">👑 LUXURY</span>':''}${lux&&pro?'<div class="pl-lock">🔒</div>':''}</div>
 <div class="pl-b"><div class="pl-n">${x[3]}</div><div class="pl-d">${x[5]}</div><div class="pl-mm">${x[9].map(c=>`<span>${c[0]} ${c[1]} ${m(c[2])}/mo</span>`).join('')}</div>
 <div class="pl-ft"><div class="pl-pr"><b>${m(x[7])}</b><i>${sub}</i></div>${bt}</div></div></div>`}
function plHead(){const P=plS(),n=Object.keys(P.own).length,mo=plMonthly();
 return `<div class="pl-hd"><div class="pl-t">🇺🇸 Private <em>Life</em></div><button class="pl-x" onclick="IA.plClose()">✕</button>
 <div class="pl-cash"><span>💵 ${m(S.cash)} game money</span><span>🏷️ ${n} owned</span><span>📆 ${mo?'−'+m(mo).replace('$','$')+'/mo':'no monthly costs'}</span></div></div>`}
function plTabs(){return `<div class="pl-tabs">${[['home','🏠 Homes'],['car','🚗 Cars'],['boat','⛵ Boats'],['life','✨ Life']].map(([k,l])=>`<b class="${PLTAB===k?'on':''}" onclick="IA.plTab('${k}')">${l}</b>`).join('')}</div>`}
function plBody(){const P=plS();
 let pre='';
 if(!bxUSA())pre=`<div class="pl-note">🇺🇸 Private Life is part of <b>USA Online Sale Pro</b>. Sell across the USA, then spend your game profit here.<button class="pl-bt" style="margin-top:8px;width:100%" onclick="IA.plToUsa()">See USA Pro</button></div>`;
 else if(!plLuxOwned())pre=`<div class="pl-luxbar" onclick="IA.plLux()"><span>👑</span><div><b>Luxury Life</b><small>Villa, penthouse, sports car, yacht, private jet</small></div><i>${priceOf('lux')}</i></div>`;
 const mo=plMonthly();const info=mo?`<div class="pl-note s">📆 Every 30 days <b>${m(mo)}</b> is paid automatically from your game money. Next payment: day ${P.next}.</div>`:'';
 const small=PLTAB==='life'?`<div class="pl-card sm" onclick="IA.plClose();IA.treat(1)"><div class="pl-b"><div class="pl-n">🛍️ Small treats</div><div class="pl-d">Phone, laptop, scooter, motorbike… (free for everyone)</div></div></div>`:'';
 return pre+info+PLI.filter(x=>x[1]===PLTAB).map(plCard).join('')+small+`<p class="pl-fine">Prices and costs are simplified US examples (Dec 2026). Game money only – no real-world value.</p>`}
function plRender(){const w=$('#plWrap');if(!w)return;$('#plMain').innerHTML=plHead()+plTabs()+`<div class="pl-list">${plBody()}</div>`}
function plOpen(tab){if(!S)return;if(tab)PLTAB=tab;if($('#modal'))$('#modal').style.display='none';
 let w=$('#plWrap');if(!w){w=document.createElement('div');w.id='plWrap';w.innerHTML='<div id="plMain"></div><div id="plBg" onclick="IA.plSheetClose()"></div><div id="plSheet"><div class="pl-grab"><i></i></div><div id="plSB"></div></div>';document.body.appendChild(w)}
 plRender();w.classList.add('show');requestAnimationFrame(()=>w.classList.add('on'))}
function plClose(){const w=$('#plWrap');if(!w)return;plSheetClose();w.classList.remove('on');setTimeout(()=>w.classList.remove('show'),280);try{refresh()}catch(e){}}
function plTab(k){PLTAB=k;plRender();$('#plMain').scrollTop=0}
function plSheet(html){$('#plSB').innerHTML=html;const w=$('#plWrap');w.classList.add('sh');$('#plSheet').scrollTop=0}
function plSheetClose(){const w=$('#plWrap');if(w)w.classList.remove('sh')}
function plItem(id){const x=plGet(id),P=plS(),o=P.own[id],pro=bxUSA(),lux=x[10]&&!plLuxOwned();
 const rows=[];
 if(x[8]==='home'){rows.push(['Price',m(x[7]),''],['Down payment (20%)',m(plUp(x)),'']);}
 else if(x[8]==='rent')rows.push(['Deposit (1 month)',m(x[7]),'']);
 else rows.push([x[8]==='trip'?'Price per trip':'Price',m(x[7]),'']);
 x[9].forEach(c=>rows.push([c[0]+' '+c[1],'−'+m(c[2])+' / month','r']));
 if(x[8]==='car')rows.push(['or 📝 Lease','−'+m(plLease(x))+' / month','r']);
 rows.push(['💵 Your game money',m(S.cash),'g']);
 let btns='';
 if(!pro)btns=`<button class="pl-bt big" onclick="IA.plToUsa()">🇺🇸 Unlock USA Pro</button>`;
 else if(o)btns=x[8]==='trip'?'':`<button class="pl-bt l big" onclick="IA.plSell('${id}')">${o.m==='rent'?'Move out':o.m==='lease'?'End the lease':'Sell for '+m(Math.round((o.paid||0)*0.75))}</button>`;
 else if(lux)btns=`<button class="pl-bt x big" onclick="IA.plLux()">👑 Unlock Luxury Life · ${priceOf('lux')}</button>`;
 else{const need=x[8]==='rent'?x[7]:plUp(x);
  btns=`<button class="pl-bt big" onclick="IA.plBuy('${id}','buy')">${x[8]==='rent'?'🔑 Rent for '+m(x[7])+' / month':x[8]==='home'?'🏦 Buy · pay '+m(need)+' down':x[8]==='trip'?'✈️ Book for '+m(x[7]):'💵 Buy for '+m(x[7])}</button>`+(x[8]==='car'?`<button class="pl-bt l big" onclick="IA.plBuy('${id}','lease')">📝 Lease · ${m(plLease(x))} / month</button>`:'')}
 const tip={home:'Keep at least 3 months of costs as a safety cushion before you buy a home.',car:'A car loses about 15% of its value every year. Leasing keeps more cash for your next import!',boat:'“The two happiest days of a boat owner: the day you buy it and the day you sell it.” Check the monthly costs first!',life:'Treat yourself – but only after your business has a safety cushion.'}[x[1]];
 plSheet(`<div class="pl-spic" style="background-image:url(${PLPH[x[2]]})"><span class="pl-chip">📍 ${x[4]}</span>${x[10]?'<span class="pl-lux">👑 LUXURY</span>':''}</div>
 <div class="pl-sb"><h2>${x[3]}</h2><div class="pl-loc">${x[5]}</div><p>${x[6]}</p>
 <div class="pl-tbl">${rows.map(r=>`<div><span>${r[0]}</span><b class="${r[2]}">${r[1]}</b></div>`).join('')}</div>
 ${btns}${x[8]==='trip'&&o?`<p class="pl-fine" style="text-align:left">✓ You have taken this trip ${o.n||1}×.</p>`:''}
 <div class="pl-nina"><span>👩‍💼</span><div><b>Nina:</b> ${tip}</div></div></div>`)}
function plBuy(id,mode){const x=plGet(id),P=plS();if(!bxUSA()||(x[10]&&!plLuxOwned()))return;
 const pay=mode==='lease'?plLease(x):x[8]==='home'?plUp(x):x[7];
 if(plCash()<pay){toast('💼 You need '+m(pay+reserve())+' – keep money for your orders too');return}
 S.cash-=pay;
 if(x[8]==='trip'){const o=P.own[id]||{m:'trip',n:0,paid:0};o.n=(o.n||0)+1;o.paid+=pay;P.own[id]=o;P.trips=(P.trips||0)+1}
 else P.own[id]={m:mode==='lease'?'lease':x[8]==='rent'?'rent':'buy',paid:pay,d:S.day};
 log(`🏡 ${x[3]} – ${m(pay)}`);save();plRender();
 plSheet(`<div class="pl-spic" style="background-image:url(${PLPH[x[2]]})"></div><div class="pl-sb" style="text-align:center"><div style="font-size:46px">🎉</div><h2>${x[8]==='rent'?'Welcome home!':x[8]==='trip'?'Enjoy the trip!':'It\'s yours!'}</h2>
 <p>${x[3]} · ${x[4]}</p>${x[9].length||mode==='lease'?`<div class="pl-tbl"><div><span>📆 New monthly costs</span><b class="r">−${m(x[9].reduce((a,c)=>a+c[2],0)+(mode==='lease'?plLease(x):0))}</b></div></div>`:''}
 <button class="pl-bt big" onclick="IA.plSheetClose()">Great!</button></div>`)}
function plSell(id){const x=plGet(id),P=plS(),o=P.own[id];if(!o)return;const back=o.m==='buy'?Math.round((o.paid||0)*0.75):0;
 S.cash+=back;delete P.own[id];log(`🏷️ ${x[3]} ${back?'sold +'+m(back):'– ended'}`);save();plSheetClose();plRender();toast(back?'💵 +'+m(back):'✓ Done')}
function plLux(){const im=k=>`<div style="background-image:url(${PLPH[k]})"></div>`;
 plSheet(`<div class="pl-col"><div class="w" style="background-image:url(${PLPH.villa})"></div>${im('yacht')}${im('sports')}${im('jet')}${im('miami')}</div>
 <div class="pl-sb lx"><h2>👑 Luxury Life</h2><p>Unlock the dream list. Then buy everything with the <b>money you earn in the game</b>.</p>
 <div class="pl-inc"><span>🌴 Villa with pool · LA</span><span>🏙️ Penthouse · Miami</span><span>🏔️ Ski chalet · Colorado</span><span>🏎️ Sports coupe</span><span>🛥️ Motor yacht 120 ft</span><span>✈️ Private jet trips</span></div>
 ${bxUSA()?`<button class="pl-bt x2 big" onclick="IA.plLuxBuy()">Unlock for ${priceOf('lux')}</button>`:`<button class="pl-bt big" onclick="IA.plToUsa()">First unlock USA Pro</button>`}
 <p class="pl-fine">One-time purchase · no subscription · Restore purchases in the Shop.<br>Items cost game money only – no real-world value.</p></div>`)}
function plLuxBuy(){if(native()){window.PDStore.buy(LVL.lux.id);return}plClose();buy('lux')}
/* monthly costs */
setInterval(()=>{if(!S||!S.pl||titleOn())return;const P=S.pl;if(P.next==null||S.day<P.next)return;
 const mo=plMonthly();P.next+=30;if(mo){S.cash-=mo;log(`📆 Private Life costs −${m(mo)}`);toast('📆 Monthly costs −'+m(mo)+(S.cash<0?' · ⚠️ sell something!':''))}save();try{refresh()}catch(e){}},1000);
/* map 🛍️ button + small-treats screen */
{const _t=treat;treat=function(direct){if(!direct){plOpen();return}_t();
 setTimeout(()=>{const md=$('#modal');if(!md)return;const c=[...md.querySelectorAll('.cc.b')].pop();if(c&&c.style.opacity)c.outerHTML=`<button class="pl-bt" style="width:100%;margin-top:8px" onclick="IA.closeM();IA.plOpen()">🇺🇸 Private Life – homes, cars, boats ›</button>`},0)}}
/* ===== Save slots (USA Pro) + safer New game ===== */
const SLK=n=>'pd-slot-'+n;
function slotMeta(n){try{const s=JSON.parse(localStorage.getItem(SLK(n))||'null');return s}catch(e){return null}}
function slots(from){const pro=bxUSA();if(from==='title')$('#title').style.display='none';const html=[1,2,3].map(n=>{const s=slotMeta(n);
 return `<div class="sl ${s?'':'em'}"><b>Slot ${n} · ${s?esc(s.brand||'My Brand'):'empty'}</b><small>${s?`${esc(s.city||'')} · Week ${Math.floor((s.day||0)/7)+1} · ${m(s.cash||0)} · saved ${s.when}`:'Save your current game here'}</small>
 <div class="sl-b">${s?`<button class="pri" onclick="IA.slotLoad(${n})">▶ Load</button>`:''}${S?`<button onclick="IA.slotSave(${n})">💾 ${s?'Overwrite':'Save here'}</button>`:''}</div></div>`}).join('');
 modal(`<div class="row sp pl-sl"><h2>💾 Saved games</h2><button class="sm" onclick="IA.closeM()${from==='title'?';IA.showTitle()':''}">✕</button></div>
 ${pro?html:`<p class="mut">Keep up to 3 games and go back anytime – included in <b>USA Online Sale Pro</b>.</p><button class="pri" style="width:100%;margin-top:10px" onclick="IA.closeM();IA.bxLvl('usa')">🇺🇸 See USA Pro</button>`}
 <p class="mut" style="font-size:12px;margin-top:10px">✅ Your current game is always saved automatically (free for everyone).</p>`)}
function slotSave(n){if(!S||!bxUSA())return;const d=JSON.parse(JSON.stringify(S));d.__meta=1;
 try{localStorage.setItem(SLK(n),JSON.stringify({brand:S.brand,city:S.city||S.country||'',day:S.day,cash:S.cash,when:new Date().toLocaleDateString('en-US',{month:'short',day:'numeric'}),S:d}))}catch(e){toast('⚠️ Not enough space to save');return}
 toast('💾 Saved to slot '+n);if(window.__ngAfter){const f=window.__ngAfter;window.__ngAfter=null;f();return}slots()}
function slotLoad(n){const s=slotMeta(n);if(!s||!s.S||!bxUSA())return;delete s.S.__meta;try{localStorage.setItem(KEY,JSON.stringify(s.S))}catch(e){}location.reload()}
{const _tg=titleGo;titleGo=function(a){if(a==='new'&&S){$('#title').style.display='none';
 const own=S.pl?Object.keys(S.pl.own||{}).length:0;
 modal(`<div class="ng"><h2>⚠️ Start a new game?</h2><p class="mut">Your current game will be <b>deleted</b>:<br>${esc(S.brand||'My Brand')} · Week ${Math.floor(S.day/7)+1} · ${m(S.cash)}${own?' · '+own+' things you own':''}</p><p class="mut">Purchased levels stay unlocked.</p>
 <button class="pri" style="width:100%;margin-top:10px" onclick="IA.ngSave()">💾 Save to a slot first</button>
 <button style="width:100%;margin-top:8px" onclick="IA.closeM();IA.showTitle()">Cancel</button>
 <button style="width:100%;margin-top:8px;background:#ff6b6b;color:#fff" onclick="IA.wipe()">Delete and start new</button></div>`);return}
 return _tg(a)}}
function ngSave(){if(!bxUSA()){slots('title');return}window.__ngAfter=()=>{modal(`<h2>💾 Saved!</h2><p class="mut">Now you can start a new game. Load the old one anytime from “Saved games”.</p><button class="pri" style="width:100%;margin-top:10px" onclick="IA.wipe()">Start new game</button><button style="width:100%;margin-top:8px" onclick="IA.closeM();IA.showTitle()">Cancel</button>`)};slots('title')}
/* buttons: title screen + exit menu */
{const _st=showTitle;showTitle=function(...a){const r=_st.apply(this,a);['nnFing','nnBub'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.display='none'});setTimeout(()=>{const t=$('#title');if(!t||t.querySelector('.pl-slbtn'))return;
 const b=[...t.querySelectorAll('button')].find(x=>/Levels/.test(x.textContent));if(b){const n=document.createElement('button');n.className=b.className+' pl-slbtn pl-tx';n.innerHTML=b.querySelector('i')?'<i>📂</i>Load game':'📂 Load game';n.onclick=()=>IA.slots('title');b.parentNode.insertBefore(n,b.nextSibling);const ic=b.closest('.tc-ico');if(ic)ic.style.gap='26px'}
 const cta=[...t.querySelectorAll('button')].find(x=>/Play again|Continue|Start/.test(x.textContent));
 if(cta){let after=(t.querySelector('.pl-ng')||[...t.querySelectorAll('button')].find(x=>/New game/.test(x.textContent)))||cta;const cls='tc-ng';
  if(S&&!t.querySelector('.pl-ng')&&![...t.querySelectorAll('button')].some(x=>/New game/.test(x.textContent))){const ng=document.createElement('button');ng.className=cls+' pl-tx pl-ng';ng.textContent='✨ New game';ng.onclick=()=>IA.titleGo('new');after.parentNode.insertBefore(ng,after.nextSibling);after=ng}
  if([1,2,3].some(k=>slotMeta(k))){const lg=document.createElement('button');lg.className=cls+' pl-tx';lg.textContent='📂 Load game';lg.onclick=()=>IA.slots('title');after.parentNode.insertBefore(lg,after.nextSibling)}}},0);return r}}
{const _em=exitMenu;exitMenu=function(){_em();setTimeout(()=>{const md=$('#modal .pri')||null;if(!md)return;const n=document.createElement('button');n.style.cssText='width:100%;margin-top:8px';n.className='pl-tx';n.textContent='💾 Save game';n.onclick=()=>IA.slots();md.parentNode.insertBefore(n,md.nextSibling)},0)}}

/* clear entry: gold Private Life button on the map + return here after USA Pro unlock */
function plToUsa(){window.__plRet=1;plClose();bxLvl('usa')}
{const _u=bxUnlocked;bxUnlocked=function(k){if(window.__plRet&&(k==='usa'||k==='usaup')){window.__plRet=0;$('#modal').style.display='none';toast('🇺🇸 USA Pro unlocked!');plOpen('home');return}return _u(k)}}
{const _ro=roClose;roClose=function(n){return _ro(n)}}
function plBtn(){const box=$('#mapBox');if(!box||$('#plBtn'))return;const b=document.createElement('button');b.id='plBtn';b.setAttribute('aria-label','Private Life');
 b.innerHTML='<span class="c">🏡</span><span class="l">Private Life</span>';b.onclick=()=>IA.plOpen();box.appendChild(b)}
setTimeout(plBtn,0);document.addEventListener('DOMContentLoaded',plBtn);setInterval(()=>{plBtn();const b=$('#plBtn');if(b)b.style.display=S&&!document.body.classList.contains('big')?'flex':'none'},800);
