/* ===== 1.5.0: Pro country plan — after Unlock the cards ARE the steps (one screen each, no quiz, no Next chains) ===== */
const HUB={
 usa:{n:'USA Pro',f:'🇺🇸',hero:'@chi',office:'@chi',b:10000,co:'LLC',forms:[['LLC','$150 state fee']],city:'Chicago, IL',
  cities:['Chicago, IL','Miami, FL','Austin, TX','Los Angeles, CA'],fee:150,
  nina:'Most small US sellers open an <b>LLC</b>: cheap to start, your own money stays separate. Register it in your state, get an EIN (free from the IRS) and a sales tax permit.',
  cost:[['State filing fee','≈ $150'],['EIN from the IRS','free']],
  cards:[['co','office','🏢 Open your company','LLC + EIN + sales tax'],['rules','@hwy','📋 What matters','Rules · not allowed · benefits'],['prod','@box','📦 Your first product','Order it, sell it on Panonia'],['map','@chi','🗺️ Sell to 50 states','Live orders on the US map'],['life','@house','🏡 Private Life','Homes, cars, boats'],['cash',2,'💵 +$10,000','Pro starting money']],
  need:['An LLC (or other business) + EIN number','Sales tax permit in states where you must collect','Bookkeeping + yearly tax return'],
  no:['Selling under someone else’s brand or logo','Fake reviews or fake “Made in USA”','Mixing business and private money'],
  plus:['330M buyers, one currency','LLC keeps your private money safe','Sell online from any US city']},
 cn:{n:'China Pro',f:'🇨🇳',hero:'cn_hero_b',office:'cn_hero',b:5000,brand:1,fee:150,
  cities:[['shenzhen','Shenzhen'],['yiwu','Yiwu'],['baiyun','Guangzhou'],['jinjiang','Jinjiang']],
  nina:'You buy straight from Chinese factories with your own brand on the box (private label). The factory adds your logo – setup about <b>$150</b>.',
  cost:[['Logo + box setup','≈ $150'],['Order size','MOQ from the factory']],
  cards:[['co','cn_hero','🏷️ Your own brand','Name + logo on every box'],['rules','port','📋 What matters','Rules · not allowed · benefits'],['fac','cn_hero','🏭 Factory direct','Buy where it is made'],['fash','bags','👗 Fashion line','Dresses, bags, sneakers'],['cash',2,'💵 +$5,000','Pro starting money']],
  need:['A clear product spec + sample before the big order','Right HTS code and US tariffs for the product','US labels: country of origin “Made in China”'],
  no:['Copies of famous brands (counterfeits)','Paying 100% before production','Hiding the real origin of the goods'],
  plus:['Lowest price per piece','Your own brand sells ~18% higher','Thousands of factories to choose from']},
 uk:{n:'UK Pro',f:'🇬🇧',hero:'london2_b',office:'office',b:5000,co:'Ltd',forms:[['Ltd','£100 · Companies House']],fee:130,
  cities:['London','Birmingham','Manchester','Edinburgh'],
  nina:'A UK <b>private limited company (Ltd)</b> is registered online at Companies House for <b>£100</b>. You can be the director from abroad after an identity check; the company needs a UK address.',
  cost:[['Companies House','£100 ≈ $130'],['UK address service','≈ £15 / month']],
  cards:[['co','office','🏢 Open your company','Ltd in your UK city'],['rules','uk_hero','📋 What matters','Rules · not allowed · benefits'],['vat','port','🧾 VAT + EORI','Numbers for tax and customs'],['prod','@box','📦 Your own brand','UK plug + UKCA ready'],['map','london2','🛍️ Sell to 68M Brits','Prices with VAT'],['cash',2,'💷 +$5,000','Pro starting money']],
  need:['Identity check for every director','A UK registered office address','VAT number before the first sale (goods in a UK warehouse)','EORI number (GB…) for imports'],
  no:['A foreign address as registered office','European or US plugs on electrical goods','Refusing returns within 14 days'],
  plus:['68 million online shoppers','Ltd looks local to buyers and banks','Open from anywhere in the world']},
 au:{n:'Australia Pro',f:'🇦🇺',hero:'au_hero2',office:'office',b:5000,co:'Pty Ltd',forms:[['Pty Ltd','≈ A$611 · ASIC']],fee:400,
  cities:['Sydney','Melbourne','Brisbane','Perth'],
  nina:'An Australian <b>Pty Ltd</b> is registered with ASIC (about <b>A$611</b>). Rule for foreigners: at least <b>one director must live in Australia</b> – a trusted partner. You can be the second director.',
  cost:[['ASIC registration','A$611 ≈ $400'],['Resident director','a trusted partner']],
  cards:[['co','office','🏢 Open your company','Pty Ltd + local director'],['rules','au_hero','📋 What matters','Rules · not allowed · benefits'],['vat','port','🧾 ABN + GST','0% duty China → Sydney'],['prod','@box','🔌 Type I plug + RCM','Products ready to sell'],['map','outback','🚚 Coast to coast','Ship to every state'],['cash',2,'💵 +$5,000','Pro starting money']],
  need:['One director who lives in Australia + Director ID','ABN; GST registration from A$75,000 sales','Certificate of origin for 0% duty from China'],
  no:['A fake Australian address','Electrical goods without RCM mark and Type I plug','“No refunds” on faulty goods'],
  plus:['0% duty on most goods from China (ChAFTA)','Rich market, high prices','English-speaking customers']},
 ae:{n:'Dubai Pro',f:'🇦🇪',hero:'ae_hero2',office:'office',b:5000,co:'FZ-LLC',forms:[['Free zone','≈ AED 12,500 licence']],fee:3400,
  cities:['Dubai','Abu Dhabi','Sharjah','Ras Al Khaimah'],
  nina:'A <b>free zone company</b> lets foreigners own 100%. You get an e-commerce licence (example package <b>AED 12,500</b>) and a flexi-desk in the free zone.',
  cost:[['E-commerce licence','AED 12,500 ≈ $3,400'],['Flexi-desk office','in the package']],
  cards:[['co','office','🏢 Open your company','Free zone · 100% yours'],['rules','ae_hero','📋 What matters','Rules · not allowed · benefits'],['vat','port','🛃 VAT 5% + customs 5%','Coach does the math'],['prod','@box','🔥 Summer best-sellers','Fans + sunshades sell out'],['map','ae_port','⚓ Jebel Ali port','Gateway to the Gulf'],['cash',2,'💵 +$5,000','Pro starting money']],
  need:['A trade licence for e-commerce','VAT registration from AED 375,000 sales','Arabic + English invoices for shoppers'],
  no:['Selling without a licence','An “offshore” company with no office','English-only invoice without VAT'],
  plus:['100% foreign ownership in free zones','0% corporate tax up to AED 375,000','Gateway to the whole Gulf']},
 ch:{n:'Swiss Pro',f:'🇨🇭',hero:'alps',office:'office',b:10000,co:'GmbH',forms:[['GmbH','CHF 20,000 capital'],['AG','CHF 100,000 capital']],fee:1700,
  cities:['Zurich','Geneva','Zug','Lugano'],
  nina:'A <b>GmbH</b> needs CHF 20,000 capital, an <b>AG</b> CHF 100,000. You pay it into a bank, a notary signs, and the company goes into the commercial register. The capital stays your company’s money.',
  cost:[['Capital (stays your money)','CHF 20,000'],['Notary + register','≈ CHF 1,500']],
  cards:[['co','office','🏢 Open your company','GmbH or AG'],['rules','alps','📋 What matters','Rules · not allowed · benefits'],['bank','ch_hero','🏦 Swiss bank account','Capital + deposit protection'],['desk',3,'💱 Currency coach','Fix rates for big payments'],['made','@watch','⌚ Swiss Made','Premium products'],['cash',2,'💵 +$10,000','Pro starting money']],
  need:['A Swiss address + one manager living in Switzerland','Bank KYC: show where your money comes from','VAT 8.1% once sales pass CHF 100,000'],
  no:['“Swiss Made” on goods made elsewhere','Hiding money behind banking secrecy','Spending the capital before registration'],
  plus:['Strong, stable franc · policy rate 0%','Cheap bank loans (≈3.5%)','Deposits protected up to CHF 100,000']},
 mk_kr:{n:'South Korea',f:'🇰🇷',hero:'kr_hero2',b:1000,mk:1,
  cards:[['rules','kr_hero','📋 What matters','Rules · not allowed · benefits'],['prod','mask','🧖 K-beauty line','Masks, serum, toner pads'],['cash',2,'💵 +$1,000','Starting money']],
  need:['English label: ingredients + warnings','FDA cosmetic rules (MOCRA): register + list products','Safety documents from the factory'],
  no:['Medical claims like “cures acne”','Labels only in Korean','Fake brand copies'],
  plus:['K-beauty is hot in the USA','Small, light products · cheap shipping','Busan is a huge port']},
 mk_jp:{n:'Japan',f:'🇯🇵',hero:'jp_hero2',b:1000,mk:1,
  cards:[['rules','jp_hero','📋 What matters','Rules · not allowed · benefits'],['prod','earbuds','🎧 Earbuds','Top seller in the USA'],['cash',2,'💵 +$1,000','Starting money']],
  need:['FCC approval for anything with a radio (Bluetooth)','Battery shipping rules (UN 38.3)','US plug + English manual'],
  no:['Gadgets without FCC approval','Hiding lithium batteries in shipments','Grey-market copies of brands'],
  plus:['Premium quality, happy buyers','Higher prices are accepted','Gamers buy again and again']},
 mk_br:{n:'Brazil',f:'🇧🇷',hero:'br_hero',b:1000,mk:1,
  cards:[['rules','br_hero','📋 What matters','Rules · not allowed · benefits'],['prod','beans','☕ Specialty coffee','Beans from the farm'],['cash',2,'💵 +$1,000','Starting money']],
  need:['FDA food facility registration + Prior Notice','English label with nutrition facts','Clean, dry storage for coffee'],
  no:['Health claims on food','Unlabelled food products','Skipping FDA Prior Notice'],
  plus:['Brazil is the world’s biggest coffee grower','Short trip to the US East Coast','Coffee buyers come back every month']}};
const HUBG=['','linear-gradient(135deg,#14244a,#0e3b2c)','linear-gradient(135deg,#14244a,#0e3b2c)','linear-gradient(135deg,#2a1d4f,#14244a)'];
const hubImg=n=>typeof n==='number'?HUBG[n]:n[0]==='@'?`url(${PLPH[n.slice(1)]})`:`url(${PWCP[n]})`;
function hubS(k){S.hub=S.hub||{};const H=HUB[k];let h=S.hub[k];
 if(!h){h=S.hub[k]={d:H.cards.map(c=>c[0]==='cash'),nm:'',city:0,form:0};
  /* players who already opened the company the old way */
  const old=k==='uk'?(S.uk||{}).step>=8:k==='au'?(S.au||{}).step>=8:(k==='ae'||k==='ch')?((S.cp||{})[k]||{}).step>=8:k==='usa'?!!(S.usa&&S.usa.done):false;
  if(old)H.cards.forEach((c,i)=>{if(['co','rules','vat','bank'].includes(c[0]))h.d[i]=true})}
 return h}
const hubN=k=>hubS(k).d.filter(Boolean).length;
const hubDone=k=>HUB[k]&&S&&S.hub&&S.hub[k]&&S.hub[k].d.every(Boolean);
function hubBonus(k){const H=HUB[k];if(k==='usa'){S.usa=S.usa||{step:0,sc:{}};if(!S.usa.bonus){S.usa.bonus=1;S.cash+=H.b;log('🎁 USA Pro bonus +'+m(H.b));save()}return}
 S.pwc=S.pwc||{};if(!S.pwc[k]){S.pwc[k]=1;S.cash+=H.b;log(`🎁 ${H.n} bonus +${m(H.b)}`);save()}}
let HUBK='',HUBNEW=0;
function hubOpen(k,fresh){const H=HUB[k];if(!S||!H)return;HUBK=k;hubBonus(k);const h=hubS(k),n=hubN(k),T=H.cards.length;HUBNEW=fresh?1:0;
 const nx=h.d.findIndex(x=>!x);
 const card=(c,i)=>{const st=h.d[i]?'ok':i===nx?'go':'lk';return `<div class="hub-c ${st==='go'?'next':''} ${st==='lk'?'lock':''}" style="background-image:${hubImg(c[1])}" onclick="IA.hubGo(${i})"><span class="hub-n">${i+1}</span><span class="hub-st ${st}">${st==='ok'?'✓ DONE':st==='go'?'START':'🔒'}</span><div><b>${c[2]}</b><small>${c[3]}</small></div></div>`};
 modal(`<div class="hub"><div class="hub-hero" style="background-image:linear-gradient(180deg,#0b163022,#0b1630f0),${hubImg(H.hero)}">${fresh?`<div class="pw-conf">${pwConf()}</div>`:''}<button class="sm hub-x" onclick="IA.hubClose()">✕</button>
 <div class="hub-t"><small>${H.f} <span>${fresh?'✓ PURCHASE COMPLETE':'YOUR PLAN'}</span></small><h2>${fresh?'<div>Welcome to</div>':''}<div><em>${H.n}</em></div></h2></div></div>
 <div class="hub-pr"><span>${n}/${T}</span><div class="hub-bar"><i style="width:${n/T*100}%"></i></div><span>🏁</span></div>
 <div class="hub-g">${H.cards.map(card).join('')}</div>
 ${nx<0?`<p class="hub-ok">🏆 All steps done – keep growing!</p><button class="pri hub-cta" onclick="IA.hubClose()">▶ Back to my game</button>`
 :`<button class="pri hub-cta" onclick="IA.hubGo(${nx})">${n<=1?'🚀':'▶'} <span>${H.cards[nx][2]}</span></button>`}
 ${PWQ.length&&nx>=0?'':PWQ.length?`<button class="hub-q" onclick="IA.hubNextPack()">${PWQ.map(q=>HUB[q].f+' '+HUB[q].n).join(' · ')} →</button>`:''}</div>`);
 const md=$('#modal');if(md){md.classList.add('pw-md');md.style.zIndex=60}}
function hubNextPack(){const n=PWQ.shift();if(n)hubOpen(n,true)}
function hubClose(){closeM();const md=$('#modal');if(md){md.style.zIndex=''}if(PWQ.length)setTimeout(hubNextPack,250)}
function hubMark(i){const h=hubS(HUBK);h.d[i]=true;save()}
function hubGo(i){const k=HUBK,H=HUB[k],h=hubS(k),c=H.cards[i],nx=h.d.findIndex(x=>!x);
 if(!h.d[i]&&i!==nx){toast('🔒 First: '+H.cards[nx][2]);return}
 const a=c[0];
 if(a==='co')return hubCo(i);if(a==='rules')return hubRules(i);if(['vat','bank','made'].includes(a))return hubInfo(i);if(a==='cash'){hubMark(i);return hubOpen(k)}
 hubMark(i);closeM();const md=$('#modal');if(md)md.style.zIndex='';const go2=f=>setTimeout(()=>{try{f()}catch(e){}},120);
 if(k==='uk')return go2(()=>{ukOpen();if(a==='prod')ukImport()});
 if(k==='au')return go2(()=>{auOpen();if(a==='prod')auImport()});
 if(k==='ae')return go2(()=>{cpOpen('ae');CPK='ae';if(a==='prod')aeImport()});
 if(k==='ch')return go2(()=>{cpOpen('ch');CPK='ch';if(a==='desk')chDesk()});
 if(k==='cn')return go2(()=>{cnOpen();cnTap(a==='fash'?'baiyun':H.cities[h.city][0])});
 if(k==='usa'){if(a==='life')return go2(()=>plOpen('home'));if(a==='map')return go2(()=>{if(sbHasStock())salesView(true);else{go('home');toast('🛒 Sell a product first – then orders fly across the map')}});
  return go2(()=>{go('source');pwCoach('g','First step: order a product. When it arrives, list it on Panonia and US orders start coming in!')})}
 if(H.mk){const p=PRODUCTS.filter(x=>x.mk===k)[0];if(p){S.pwcPref={pid:p.id,qty:300,ship:'sea'};save();go2(()=>{try{bxShopClose()}catch(e){}go('source');startOrder(p.id)})}}}
function hubBack(){hubOpen(HUBK)}
const hubTop=(img,step,t)=>`<div class="hub-hero sm" style="background-image:linear-gradient(180deg,#0b163000,#0b1630f0),${img}"><div class="hub-top"><button class="sm" onclick="IA.hubBack()">← <span>${HUB[HUBK].n}</span></button><span>${step} / ${HUB[HUBK].cards.length}</span></div><div class="hub-t"><h2>${t}</h2></div></div>`;
function hubKeep(){const e=$('#hubNm');if(e)hubS(HUBK).nm=e.value.trim().slice(0,22)}
function hubSet(f,v){hubKeep();hubS(HUBK)[f]=v;hubCo(hubS(HUBK)._i)}
function hubCo(i){const k=HUBK,H=HUB[k],h=hubS(k);h._i=i;const c=H.cards[i];
 const nm=h.nm||(k==='cn'?(S.cnBrand||S.brand||''):(S.brand||''));const cl=H.cities.map(x=>Array.isArray(x)?x[1]:x);
 modal(`<div class="hub">${hubTop(hubImg(c[1]==='office'?H.office:c[1]),i+1,c[2])}
 <div class="hub-nina"><i>👩‍💼</i><span><em class="hub-nm">Nina</em><span>${H.nina}</span></span></div>
 <div class="hub-l">${H.brand?'Brand name':'Company name'}</div><div class="hub-in"><input id="hubNm" maxlength="22" value="${esc(nm)}" placeholder="e.g. Sunny Trade">${H.co?`<span>${H.forms[h.form][0]==='AG'?'AG':H.co}</span>`:''}</div>
 ${H.forms&&H.forms.length>1?`<div class="hub-l">Type</div><div class="hub-ch">${H.forms.map((f,j)=>`<b class="${h.form===j?'on':''}" onclick="IA.hubSet('form',${j})">${f[0]}<small>${f[1]}</small></b>`).join('')}</div>`:''}
 <div class="hub-l">${H.brand?'Factory city':'City'}</div><div class="hub-ch">${cl.map((n,j)=>`<b class="${h.city===j?'on':''}" onclick="IA.hubSet('city',${j})">${n}</b>`).join('')}</div>
 <div class="hub-cost">${H.cost.map(([a,b])=>`<div><span>${a}</span><b>${b}</b></div>`).join('')}<div class="hub-gm"><span>Paid with game money</span><b>−${m(H.fee)}</b></div></div>
 <button class="pri hub-cta" onclick="IA.hubCoGo()">✍️ ${H.brand?'Create my brand':'Open my company'}</button></div>`)}
function hubCoGo(){hubKeep();const k=HUBK,H=HUB[k],h=hubS(k),i=h._i;const nm=(h.nm||'').replace(/\s+(ltd|limited|gmbh|ag|pty\.?\s*ltd|pty|llc|fz-?llc)\.?$/i,'').trim();
 if(nm.length<2){toast('✍️ Type a name first');const e=$('#hubNm');if(e)e.focus();return}
 if(S.cash<H.fee){toast('Not enough money');return}
 S.cash-=H.fee;S.profit-=H.fee;const cl=H.cities.map(x=>Array.isArray(x)?x[1]:x),city=cl[h.city];h.nm=nm;
 if(k==='uk'||k==='au'){const u=k==='uk'?ukS():auS();u.co=nm;u.city=city;if(u.step<8)u.step=8}
 else if(k==='ae'||k==='ch'){CPK=k;const u=cpS();u.co=nm;u.city=city;if(k==='ch')u.form=H.forms[h.form][0];if(u.step<8)u.step=8}
 else if(k==='usa'){S.brand=nm;const U=S.usa=S.usa||{step:0,sc:{}};const c=PW_C.find(x=>x[0]===city)||PW_C[0];U.city=c[0];U.ll=[c[1],c[2]];U.quick=1;U.sc={2:10,3:30,4:20,5:10,6:15,7:15};bxUsaDone()}
 else if(k==='cn'){S.cnBrand=nm;cnS().intro=1}
 h.d[i]=true;save();try{log(`${H.f} ${nm} ${H.brand?'brand created':'opened in '+city}`)}catch(e){}
 const full=H.brand?nm:nm+' '+(k==='ch'?H.forms[h.form][0]:H.co);
 modal(`<div class="hub hub-cert"><div class="pw-conf">${pwConf()}</div><div class="hub-cc"><div class="hub-ph" style="background-image:${hubImg(H.office||H.hero)}"></div>
 <div class="hub-k">✓ ${H.brand?'BRAND READY':'COMPANY OPENED'}</div><h3><span>${esc(nm)}</span> ${H.brand?'':`<span>${k==='ch'?H.forms[h.form][0]:H.co}</span>`}</h3><p>${esc(city)}</p><div class="hub-stamp">${H.f} <span>${H.brand?'PRIVATE LABEL':'REGISTERED'}</span></div></div>
 <button class="pri hub-cta" onclick="IA.hubBack()"><span>✓ Back to my plan</span> · ${hubN(k)}/${H.cards.length}</button></div>`);try{render()}catch(e){}}
function hubRules(i){const H=HUB[HUBK],c=H.cards[i];hubMark(i);
 const L=(cls,t,a)=>`<div class="hub-r ${cls}"><div class="h">${t}</div><ul>${a.map(x=>`<li>${x}</li>`).join('')}</ul></div>`;
 modal(`<div class="hub">${hubTop(hubImg(c[1]),i+1,'📋 What matters')}<div class="hub-nina"><i>👩‍💼</i><span><em class="hub-nm">Nina</em><span>Here is everything important in one place – no test.</span></span></div>
 ${L('r1','✅ YOU NEED',H.need)}${L('r2','⛔ NOT ALLOWED',H.no)}${L('r3','⭐ BENEFITS',H.plus)}
 <p class="hub-sm">Rules simplified (Dec 2026). Game money only · Not legal, tax or financial advice.</p>
 <button class="pri hub-cta" onclick="IA.hubBack()">✓ Got it · back to my plan</button></div>`)}
const HUBI={
 uk_vat:{nina:'Goods in a UK warehouse = register for <b>VAT (20%)</b> before the first sale – no threshold for overseas sellers. For imports you also need a free <b>EORI</b> number starting with GB.',rows:[['VAT number','HMRC · free'],['EORI number','HMRC · free']],btn:'🧾 Get my VAT + EORI numbers',fee:0},
 au_vat:{nina:'Get an <b>ABN</b> (free). Register for <b>GST 10%</b> once sales reach A$75,000. Ask the factory for a <b>certificate of origin</b> – goods from China then pay 0% duty.',rows:[['ABN','free'],['Certificate of origin','0% duty instead of 5%']],btn:'🧾 Get my ABN + certificate',fee:0},
 ae_vat:{nina:'The UAE adds <b>VAT 5%</b> on sales and <b>customs 5%</b> on the value of imported goods (CIF). Register for VAT once sales pass AED 375,000.',rows:[['VAT','5%'],['Customs duty','5% of CIF value']],btn:'🛃 Got it',fee:0},
 ch_bank:{nina:'Open a Swiss business account. The bank checks where your money comes from (KYC). Deposits are protected up to <b>CHF 100,000</b> per bank.',rows:[['Account opening','KYC check'],['Deposit protection','CHF 100,000']],btn:'🏦 Open my bank account',fee:0},
 ch_made:{nina:'“<b>Swiss Made</b>” is allowed only if at least 60% of the manufacturing cost is in Switzerland and the key step happens there. It lets you sell at premium prices.',rows:[['Swiss costs','60% or more'],['Key manufacturing step','in Switzerland']],btn:'⌚ Got it',fee:0}};
function hubInfo(i){const k=HUBK,H=HUB[k],c=H.cards[i],I=HUBI[k+'_'+c[0]];if(!I){hubMark(i);return hubOpen(k)}
 modal(`<div class="hub">${hubTop(hubImg(c[1]),i+1,c[2])}<div class="hub-nina"><i>👩‍💼</i><span><em class="hub-nm">Nina</em><span>${I.nina}</span></span></div>
 <div class="hub-cost">${I.rows.map(([a,b])=>`<div><span>${a}</span><b>${b}</b></div>`).join('')}</div>
 <button class="pri hub-cta" onclick="IA.hubInfoGo(${i})">${I.btn}</button></div>`)}
function hubInfoGo(i){hubMark(i);toast('✅ '+HUB[HUBK].cards[i][2].replace(/^\S+\s/,''));hubOpen(HUBK)}
/* purchases open the plan instead of the old celebration / step chains */
pwcWelcome=function(k){hubOpen(k,true)};
pwWelcome=function(){hubOpen('usa',!(S&&S.hub&&S.hub.usa))};
const HUBMAP={usa:'usa',cn:'cn',uk:'uk',au:'au',ae:'ae',ch:'ch',mk_kr:'mk_kr',mk_jp:'mk_jp',mk_br:'mk_br'};
{const _t=bxStarTap;bxStarTap=function(k){if(HUB[k]&&S&&(k==='usa'?bxHas('usa'):OWN[k])&&!hubDone(k))return hubOpen(k);return _t.apply(this,arguments)}}
/* inside the country views: a "My plan" button while steps are left */
function hubBtn(k){if(!S||!HUB[k]||hubDone(k))return '';return `<button class="hub-pl" onclick="IA.hubOpen('${k}')">📋 My plan · ${hubN(k)}/${HUB[k].cards.length}</button>`}
{const _h=ukHome;ukHome=function(){const r=_h.apply(this,arguments);const s=$('#ukSheet');if(s&&!s.querySelector('.hub-pl'))s.insertAdjacentHTML('afterbegin',hubBtn('uk'));return r}}
{const _h=auHome;auHome=function(){const r=_h.apply(this,arguments);const s=$('#auSheet');if(s&&!s.querySelector('.hub-pl'))s.insertAdjacentHTML('afterbegin',hubBtn('au'));return r}}
{const _h=cpHome;cpHome=function(){const r=_h.apply(this,arguments);const s=$('#cpSheet');if(s&&!s.querySelector('.hub-pl'))s.insertAdjacentHTML('afterbegin',hubBtn(CPK));return r}}
{const _h=cnHome;cnHome=function(){const r=_h.apply(this,arguments);const s=$('#cnSheet');if(s&&!s.querySelector('.hub-pl'))s.insertAdjacentHTML('afterbegin',hubBtn('cn'));return r}}
/* old step chains: if a player lands there before opening the company, send them to the plan */
{const _s=ukStep;ukStep=function(){if(ukS().step<8&&HUB.uk&&OWN.uk)return hubOpen('uk');return _s.apply(this,arguments)}}
{const _s=auStep;auStep=function(){if(auS().step<8&&OWN.au)return hubOpen('au');return _s.apply(this,arguments)}}
{const _s=cpStep;cpStep=function(){if(cpS().step<8&&OWN[CPK])return hubOpen(CPK);return _s.apply(this,arguments)}}
/* offer screens for Pro packs: Buy at the top + sticky, photo cards = the plan you'll get */
{const _r=roOffer;roOffer=function(o){const k=o&&o.buy;const hk=k&&(HUB[k]?k:k==='usaup'?'usa':null);
 if(!hk)return _r.apply(this,arguments);const H=HUB[hk];try{if(PWCD[k])o=Object.assign({},o,{ban:pwcBan(k)})}catch(e){}
 const buyBtn=`<button class="bx-gold ro-buy" onclick="IA.buy('${k}')">🔓 <span>Unlock for</span> ${o.price}<small class="bx-bt">one-time · no subscription</small></button>`;
 modal(`<div class="ro ro-hub"><div class="ro-ban">${o.ban}<div class="ro-badge">${o.ic} ${o.t}</div><div class="ro-price">${o.price}</div></div>
 ${buyBtn}
 <h3 class="ro-h">📋 Your plan after unlock</h3>
 <div class="hub-g ro-g">${H.cards.map((c,i)=>`<div class="hub-c" style="background-image:${hubImg(c[1]==='office'?H.office:c[1])}"><span class="hub-n">${i+1}</span><div><b>${c[2]}</b><small>${c[3]}</small></div></div>`).join('')}</div>
 ${o.note?`<p class="bx-cs" style="margin-top:8px">${o.note}</p>`:''}
 <div class="ro-sticky">${buyBtn}<button class="ro-not" onclick="IA.closeM()">Not now</button></div>
 <p class="mut bx-disc">A learning game. Game money only. No income guaranteed.</p></div>`)}}
