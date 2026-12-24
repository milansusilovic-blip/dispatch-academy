/* ===== 1.8.2: reminders the player chooses · "While you were away" (slower sales) · achievements · Your 2026 ===== */
const RTX={};/* filled by ret_tr.js: RTX[lang][key] */
const RTE={
 nt_t:'Want a heads-up?',nt_d:'Choose what we may tell you. Nothing else is ever sent.',
 nt_arr:'When goods arrive or reach customs',nt_fac:'When a factory finishes your order',nt_pts:'When trading points are ready',nt_back:'A gentle reminder after a few days away',
 nt_note:'At most 1 a day · never at night · change it anytime under ⭐ Levels',nt_on:'Save my choice',nt_no:'No thanks',
 nt_btn:'🔔 Reminders',nt_saved:'🔔 Saved — we’ll only tell you what you picked',nt_off:'🔕 No reminders',nt_deny:'Notifications are off in your phone settings — you can allow them there anytime.',
 n_arr_t:'🚢 Your goods arrived',n_arr_b:'#1 is in your warehouse — time to sell.',n_cus_t:'🛃 Your shipment reached US customs',n_cus_b:'#1 is waiting — pay the duty to release it.',
 n_fac_t:'🏭 Your factory finished the order',n_fac_b:'#1 is ready — choose ship or plane.',n_pts_t:'⭐ Trading points are ready',n_pts_b:'Trade a little today to move closer to your next country.',
 n_back_t:'📦 Your trade company is waiting',n_back_b:'Your warehouse and orders are just as you left them.',
 aw_t:'While you were away',aw_sub:'Your business kept going — a little slower than when you play.',aw_sold:'sold',aw_money:'game money earned',aw_todo:'Your next steps',
 tk_fac:'🏭 #1 is ready — choose ship or plane',tk_cus:'🛃 #1 is at customs — pay to release it',tk_arr:'📦 #1 arrived — it is on sale now',tk_oos:'⚠️ #1 sold out — reorder',tk_new:'➕ Order a new product to keep sales going',aw_go:'Continue',
 ac_t:'🏆 Achievements',ac_n:'#1 of #2',ac_unl:'Achievement unlocked',ac_btn:'🏆 Achievements',
 a1:'First import',a1d:'Finish your first import',a2:'First sale',a2d:'Sell your first product',a3:'100 sold',a3d:'Sell 100 products',a4:'1,000 sold',a4d:'Sell 1,000 products',
 a5:'First container',a5d:'Ship an order by sea',a6:'Fast lane',a6d:'Ship an order by plane',a7:'Made in China',a7d:'Finish 5 imports from China',a8:'Five countries',a8d:'Import from 5 countries',
 a9:'Around the world',a9d:'Import from 10 countries',a10:'Customs pro',a10d:'Finish 10 imports',a11:'Perfect papers',a11d:'Finish 5 imports with every document ready',a12:'Growing fast',a12d:'Reach $50,000 net worth',
 a13:'Trade tycoon',a13d:'Reach $250,000 net worth',a14:'My own brand',a14d:'Register your own brand',a15:'Company abroad',a15d:'Open your first company in another country',a16:'Country Pro',a16d:'Unlock your first Country Pro',
 a17:'Cold chain master',a17d:'Bring in 3 seafood orders',a18:'Hello Africa',a18d:'Import from an African country',a19:'A year in business',a19d:'Play 52 weeks in the game',a20:'Real profit',a20d:'Earn $10,000 game profit',
 yr_btn:'🎉 Your 2026',yr_t:'Your 2026 in Panonia Dropshipping',yr_d:'Your year in one Story card — share it with friends.',yr_share:'📸 Share to Instagram Story',yr_no:'Not now',
 yr_k:'MY 2026 IN PANONIA DROPSHIPPING',yr_h1:'My year',yr_h2:'as an importer',yr_o:'orders',yr_c:'countries',yr_s:'products sold',yr_p:'game profit',yr_best:'BEST PRODUCT',yr_fine:'Learning game · game money only'};
function rt(k,a){const d=RTX[LANG]||{};let s=d[k]||RTE[k]||k;if(a!=null)s=s.replace('#1',a);return s}
function rt2(k,a,b){return rt(k).replace('#1',a).replace('#2',b)}
const R_AWAY_MIN=10;/* one game day while away = 10 real minutes (playing: under a second) */
const R_CAP_DAYS=72;/* at most 12 hours are counted */
/* ---------- reminders the player picks ---------- */
const NT_K='pd-notif',NT_IDS=[8201,8202,8203,8204,8205];
function ntGet(){try{return JSON.parse(localStorage.getItem(NT_K)||'{}')}catch(e){return {}}}
function ntSave(o){try{localStorage.setItem(NT_K,JSON.stringify(o))}catch(e){}}
function ntLN(){try{if(!CAP||!(CAP.isNativePlatform&&CAP.isNativePlatform()))return null;return CAP.Plugins.LocalNotifications||(CAP.registerPlugin&&CAP.registerPlugin('LocalNotifications'))||null}catch(e){return null}}
function ntAsk(){const o=ntGet(),on=o.on||{arr:1,fac:1,pts:0,back:0};const row=k=>`<label class="nt-r"><input type="checkbox" id="nt_${k}" ${on[k]?'checked':''}><span>${esc(rt('nt_'+k))}</span></label>`;
 modal(`<div class="nt"><div class="nt-i">🔔</div><h2>${esc(rt('nt_t'))}</h2><p class="mut">${esc(rt('nt_d'))}</p><div class="nt-l">${['arr','fac','pts','back'].map(row).join('')}</div>
 <p class="nt-note">${esc(rt('nt_note'))}</p><button class="pri" style="width:100%;margin-top:10px" onclick="pdNtSave(1)">${esc(rt('nt_on'))}</button><button style="width:100%;margin-top:8px" onclick="pdNtSave(0)">${esc(rt('nt_no'))}</button></div>`)}
window.pdNtSave=async function(yes){const on={};['arr','fac','pts','back'].forEach(k=>{const e=document.getElementById('nt_'+k);on[k]=yes&&e&&e.checked?1:0});
 const any=Object.values(on).some(Boolean);ntSave({asked:1,on});closeM();try{pdTrack('reminders_choice',{arr:on.arr,fac:on.fac,pts:on.pts,back:on.back})}catch(e){}
 if(!any){toast(rt('nt_off'));return}const LN=ntLN();
 if(LN){try{let p=await LN.checkPermissions();if(p.display!=='granted')p=await LN.requestPermissions();if(p.display!=='granted'){modal(`<p>${esc(rt('nt_deny'))}</p><button class="pri" style="width:100%;margin-top:10px" onclick="IA.closeM()">OK</button>`);return}}catch(e){}}
 toast(rt('nt_saved'))};
/* asked once, after the first order is placed, never in the middle of another window */
{const _po=placeOrder;placeOrder=function(){const r=_po.apply(this,arguments);try{if(!ntGet().asked&&S&&S.orders.some(o=>o.stage!=='live')){const iv=setInterval(()=>{if(!S||open()||fxOn()||titleOn())return;clearInterval(iv);if(!ntGet().asked)ntAsk()},1500)}}catch(e){}return r}}
function ntQuiet(t){const d=new Date(t),h=d.getHours();if(h>=22){d.setDate(d.getDate()+1);d.setHours(9,0,0,0)}else if(h<8)d.setHours(9,0,0,0);return d.getTime()}
function ntPlan(){const o=ntGet(),on=o.on||{},ev=[],now=Date.now(),M=R_AWAY_MIN*60000;if(!S)return ev;
 S.orders.forEach(x=>{const p=P(x.pid)||{n:'Your order'},nm=p.n;
  if(x.stage==='prod'&&on.fac)ev.push({t:now+Math.max(1,x.prodEnd-S.day)*M,k:'fac',n:nm});
  else if(x.stage==='transit'&&on.arr){const ca=Math.ceil(x.custAt*x.days);if(!x.cust&&x.el<ca)ev.push({t:now+(ca-x.el)*M,k:'cus',n:nm});else if(x.cust)ev.push({t:now+Math.max(1,x.days-x.el)*M,k:'arr',n:nm})}});
 if(on.pts){const d=new Date(now);d.setDate(d.getDate()+1);d.setHours(10,0,0,0);ev.push({t:d.getTime(),k:'pts'})}
 if(on.back){const d=new Date(now);d.setDate(d.getDate()+3);d.setHours(18,0,0,0);ev.push({t:d.getTime(),k:'back'})}
 ev.forEach(e=>e.t=ntQuiet(e.t));ev.sort((a,b)=>a.t-b.t);const days=new Set(),out=[];
 for(const e of ev){const dk=new Date(e.t).toDateString();if(days.has(dk))continue;days.add(dk);out.push(e);if(out.length>=NT_IDS.length)break}return out}
async function ntSchedule(){const LN=ntLN();if(!LN)return;try{await LN.cancel({notifications:NT_IDS.map(id=>({id}))})}catch(e){}
 const ev=ntPlan();if(!ev.length)return;try{const p=await LN.checkPermissions();if(p.display!=='granted')return}catch(e){return}
 const T={fac:['n_fac_t','n_fac_b'],cus:['n_cus_t','n_cus_b'],arr:['n_arr_t','n_arr_b'],pts:['n_pts_t','n_pts_b'],back:['n_back_t','n_back_b']};
 try{await LN.schedule({notifications:ev.map((e,i)=>({id:NT_IDS[i],title:rt(T[e.k][0]),body:rt(T[e.k][1],e.n||''),schedule:{at:new Date(e.t),allowWhileIdle:false}}))})}catch(e){}}
async function ntCancel(){const LN=ntLN();if(!LN)return;try{await LN.cancel({notifications:NT_IDS.map(id=>({id}))})}catch(e){}}
/* ---------- While you were away ---------- */
const AW_K='pd-seen';let awBusy=false;
function awMark(){try{localStorage.setItem(AW_K,String(Date.now()))}catch(e){}}
function awSim(days){const q0=Q.length;const S0={sales:S.sales||0,profit:S.profit||0,cash:S.cash},ev={fac:[],cus:[],arr:[]},hold=new Set(),_t=toast;toast=function(){};
 try{for(let d=0;d<days;d++){S.day++;
   S.orders.forEach(o=>{if(hold.has(o.id))return;
    if(o.stage==='prod'){if(S.day>=o.prodEnd){o.stage='ready';ev.fac.push(o);hold.add(o.id);Q.push(()=>readyPopup(o))}}
    else if(o.stage==='transit'){o.el++;const t=o.el/o.days;
     if(!o.cust&&t>=o.custAt){o.cust=true;o.el=Math.ceil(o.custAt*o.days);ev.cus.push(o);hold.add(o.id);Q.push(()=>customsPopup(o));return}
     if(o.el>=o.days&&o.cust){o.stage='arrived';ev.arr.push(o);hold.add(o.id);Q.push(()=>arrivePopup(o))}}});
   if(d%2===1){try{daySales()}catch(e){}try{abTick()}catch(e){}}}}
 finally{toast=_t}
 const oos=Object.keys(S.list||{}).filter(id=>{const L=S.list[id];return !L.drop&&L.sold&&(!S.stock[id]||S.stock[id].qty<=0)});
 const later=Q.splice(q0);return {sold:(S.sales||0)-S0.sales,money:(S.profit||0)-S0.profit,ev,oos,later}}
function awShow(r){const nm=o=>esc((P(o.pid)||{}).n||'');const tk=[];
 r.ev.fac.forEach(o=>tk.push(rt('tk_fac',nm(o))));r.ev.cus.forEach(o=>tk.push(rt('tk_cus',nm(o))));r.ev.arr.forEach(o=>tk.push(rt('tk_arr',nm(o))));r.oos.forEach(id=>tk.push(rt('tk_oos',esc((P(id)||{}).n||''))));
 if(!tk.length)tk.push(rt('tk_new'));
 modal(`<div class="aw"><div class="aw-h"><span>🌙</span><div><h2>${esc(rt('aw_t'))}</h2><p class="mut">${esc(rt('aw_sub'))}</p></div></div>
 <div class="aw-g"><div><b>${r.sold}</b><small>${esc(rt('aw_sold'))}</small></div><div><b>${m(Math.max(0,r.money))}</b><small>${esc(rt('aw_money'))}</small></div></div>
 <p class="aw-l">${esc(rt('aw_todo'))}</p><ul class="aw-t">${tk.slice(0,3).map(x=>`<li>${x}</li>`).join('')}</ul>
 <button class="pri" style="width:100%;margin-top:12px" onclick="pdAwGo()">${esc(rt('aw_go'))}</button>
 <p class="mut bx-disc">${esc(rt('yr_fine'))}</p></div>`);try{pdTrack('away_card',{sold:r.sold})}catch(e){}}
let awLater=[];window.pdAwGo=function(){closeM();Q.push(...awLater);awLater=[];try{nextQ()}catch(e){}};
function awCheck(){if(awBusy||!S)return;let seen=0;try{seen=+(localStorage.getItem(AW_K)||0)}catch(e){}awMark();if(!seen)return;
 const days=Math.min(R_CAP_DAYS,Math.floor((Date.now()-seen)/60000/R_AWAY_MIN));if(days<1)return;
 const live=S.orders.some(o=>['prod','transit'].includes(o.stage))||Object.keys(S.list||{}).some(id=>{const L=S.list[id];return L.drop||(S.stock[id]&&S.stock[id].qty>0)});if(!live)return;
 awBusy=true;const r=awSim(days);awLater=r.later||[];save();try{refresh()}catch(e){}
 const iv=setInterval(()=>{if(open()||fxOn()||titleOn())return;clearInterval(iv);awBusy=false;if(r.sold>0||r.ev.fac.length||r.ev.cus.length||r.ev.arr.length)awShow(r);else{Q.push(...awLater);awLater=[];nextQ()}},700)}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden'){awMark();try{save()}catch(e){}ntSchedule()}else{ntCancel();awCheck()}});
window.addEventListener('pagehide',()=>{awMark();ntSchedule()});
setInterval(()=>{if(document.visibilityState==='visible')awMark()},20000);
setTimeout(()=>{awCheck();ntCancel()},1200);
/* ---------- achievements ---------- */
const AC_K='pd-ach';function acGet(){try{return JSON.parse(localStorage.getItem(AC_K)||'{}')}catch(e){return {}}}
const acDone=()=>S?S.orders.filter(o=>o.stage==='done'&&o.qty>0):[];
const acOrig=()=>new Set(acDone().map(o=>o.origin));
const AF_O=['ZA','NG','KE','EG','MA','GH','ET','CI','TZ','MG','UG','RW','TN','LS'];
const ACH=[
 ['a1','port',()=>[acDone().length,1]],['a2','earbuds',()=>[S.sales||0,1]],['a3','bags',()=>[S.sales||0,100]],['a4','keyb',()=>[S.sales||0,1000]],
 ['a5','sf_port',()=>[S.orders.some(o=>o.mode&&['lcl','fcl'].includes(o.mode.k))?1:0,1]],['a6','fl_plane',()=>[S.orders.some(o=>o.mode&&['air','exp'].includes(o.mode.k))?1:0,1]],
 ['a7','cn_hero',()=>[acDone().filter(o=>['CN','FC','CV'].includes(o.origin)).length,5]],['a8','kr_hero',()=>[acOrig().size,5]],['a9','jp_hero',()=>[acOrig().size,10]],
 ['a10','chi',()=>[acDone().length,10]],['a11','office',()=>[acDone().filter(o=>!(o.missing||[]).length).length,5]],['a12','alps',()=>[Math.max(0,Math.round(netWorth())),50000]],
 ['a13','ch_hero',()=>[Math.max(0,Math.round(netWorth())),250000]],['a14','fs_store',()=>[S.own?1:0,1]],
 ['a15','london2',()=>{let n=0;try{n=abList().length}catch(e){}return [n?1:0,1]}],
 ['a16','au_hero',()=>{let n=0;try{n=(bxHas('usa')||cnHas()||ukHas()||auHas())?1:0}catch(e){}return [n,1]}],
 ['a17','sf_hero',()=>[acDone().filter(o=>(P(o.pid)||{}).mk==='mk_sea').length,3]],['a18','af_capetown',()=>[acDone().some(o=>AF_O.includes(o.origin)||/^af_/.test(o.pid))?1:0,1]],
 ['a19','br_hero',()=>[S.day||0,364]],['a20','coffee',()=>[Math.max(0,Math.round(S.profit||0)),10000]]];
function acCheck(){if(!S||awBusy)return;const g=acGet();let nw=[];for(const [id,,f] of ACH){if(g[id])continue;let v=[0,1];try{v=f()}catch(e){}if(v[0]>=v[1]){g[id]=Date.now();nw.push(id)}}
 if(nw.length){try{localStorage.setItem(AC_K,JSON.stringify(g))}catch(e){}nw.forEach((id,i)=>setTimeout(()=>acBanner(id),i*3200));try{nw.forEach(id=>pdTrack('achievement',{id}))}catch(e){}}}
function acBanner(id){const d=document.createElement('div');d.className='ac-ban';const ph=PWCP[ACH.find(a=>a[0]===id)[1]];
 d.innerHTML=`<i style="${ph?`background-image:url('${ph}')`:''}"></i><div><b>${esc(rt('ac_unl'))}</b><span>${esc(rt(id))}</span></div>`;d.onclick=()=>{d.remove();acOpen()};
 document.body.appendChild(d);requestAnimationFrame(()=>requestAnimationFrame(()=>d.classList.add('on')));setTimeout(()=>{d.classList.remove('on');setTimeout(()=>d.remove(),400)},2800)}
function acOpen(){const g=acGet(),n=ACH.filter(a=>g[a[0]]).length;
 const row=([id,ph,f])=>{const own=!!g[id];let v=[0,1];try{v=f()}catch(e){}const pct=Math.min(100,Math.round(v[0]/v[1]*100));const pr=!own&&v[1]>1&&v[0]>0?`<div class="ac-bar"><u style="width:${pct}%"></u></div>`:'';
  return `<div class="ac-it ${own?'':'lk'}"><i style="${PWCP[ph]?`background-image:url('${PWCP[ph]}')`:''}"></i><div><b>${esc(rt(id))}</b><small>${esc(rt(id+'d'))}</small>${pr}</div>${own?'<span class="ac-ok">✓</span>':''}</div>`};
 modal(`<div class="ac"><div class="row sp"><h2>${esc(rt('ac_t'))}</h2><button class="sm" onclick="IA.closeM()">✕</button></div><p class="mut">${esc(rt2('ac_n',n,ACH.length))}</p>
 ${ACH.filter(a=>g[a[0]]).map(row).join('')}${ACH.filter(a=>!g[a[0]]).map(row).join('')}</div>`)}
window.pdAch=acOpen;window.pdRem=ntAsk;
{const _ds=daySales;daySales=function(){const r=_ds.apply(this,arguments);try{acCheck()}catch(e){}return r}}
{const _po2=placeOrder;placeOrder=function(){const r=_po2.apply(this,arguments);try{setTimeout(acCheck,600)}catch(e){}return r}}
setTimeout(acCheck,4000);
function r182Inf(root){try{const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(n.nodeValue.includes('1000000000'))n.nodeValue=n.nodeValue.replace(/1000000000/g,'∞')}catch(e){}}
{const _bl=bxLvl;bxLvl=function(){const r=_bl.apply(this,arguments);r182Inf($('#modal'));return r}}
/* buttons under ⭐ Levels: Achievements · Reminders · Your 2026 */
{const _lv=levels;levels=function(){const r=_lv.apply(this,arguments);r182Inf($('#modal'));try{const b=document.querySelector('#modal .box');if(b&&!b.querySelector('.r182')){const g=acGet(),n=ACH.filter(a=>g[a[0]]).length;
 b.insertAdjacentHTML('beforeend',`<div class="r182">${yrOn()?`<button class="r182-y" onclick="pdYear()">${esc(rt('yr_btn'))}</button>`:''}<div class="row" style="gap:8px"><button style="flex:1" onclick="pdAch()">${esc(rt('ac_btn'))} · ${n}/${ACH.length}</button><button style="flex:1" onclick="pdRem()">${esc(rt('nt_btn'))}</button></div></div>`)}}catch(e){}return r}}
/* ---------- Your 2026 Story card (26 Dec – 10 Jan) ---------- */
function yrOn(){const d=new Date(),y=d.getFullYear(),mo=d.getMonth(),dd=d.getDate();return (y===2026&&mo===11&&dd>=26)||(y===2027&&mo===0&&dd<=10)||window.__yrTest}
const ISOM={SE:'EC',SV:'VN',SC:'CL',SN:'NO',SI:'IS',ST:'TH',IY:'IT',UA:'US',JC:'JP',CV:'CN',FC:'CN',FI:'IT',FT:'TR',FF:'FR',FE:'ES',FP:'PT'};
function yrFlag(o){const c=ISOM[o]||o;if(!/^[A-Z]{2}$/.test(c))return '';return String.fromCodePoint(...[...c].map(ch=>0x1F1E6+ch.charCodeAt(0)-65))}
function yrStats(){const done=acDone(),orig=[...new Set(done.map(o=>o.origin))];let best=null,bs=0;for(const id in S.list||{}){const s=S.list[id].sold||0;if(s>bs){bs=s;best=id}}
 return {orders:done.length,countries:orig.length,flags:orig.map(yrFlag).filter(Boolean).slice(0,10),sold:S.sales||0,profit:Math.max(0,Math.round(S.profit||0)),best:best?P(best):null,bs}}
async function yrRender(){const st=yrStats(),W=1080,H=1920,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
 let g=x.createRadialGradient(200,200,50,200,200,1100);g.addColorStop(0,'#4a2a9e');g.addColorStop(1,'#1a1240');x.fillStyle=g;x.fillRect(0,0,W,H);
 g=x.createRadialGradient(980,1750,40,980,1750,800);g.addColorStop(0,'rgba(60,40,170,.8)');g.addColorStop(1,'rgba(26,18,64,0)');x.fillStyle=g;x.fillRect(0,0,W,H);
 x.fillStyle='rgba(201,184,255,.55)';x.font='44px Poppins,Arial';[[90,140],[930,260],[860,820],[120,1500]].forEach(([a,b])=>x.fillText('✦',a,b));
 const F='Poppins,Montserrat,Arial,sans-serif';x.fillStyle='#c9b8ff';x.font=`800 34px ${F}`;x.fillText(rt('yr_k').slice(0,40),80,300);
 x.fillStyle='#fff';x.font=`900 120px ${F}`;x.fillText(rt('yr_h1'),80,440);x.fillStyle='#d6ff3d';x.font=`900 96px ${F}`;x.fillText(rt('yr_h2'),80,550);
 const box=(bx,by,big,small)=>{x.fillStyle='rgba(255,255,255,.09)';x.beginPath();x.roundRect(bx,by,440,230,40);x.fill();x.fillStyle='#d6ff3d';x.font=`900 104px ${F}`;x.fillText(big,bx+40,by+130);x.fillStyle='#e2dcff';x.font=`600 38px ${F}`;x.fillText(small,bx+40,by+195)};
 const k=v=>v>=1e6?(v/1e6).toFixed(1)+'M':v>=1e4?Math.round(v/1e3)+'k':v.toLocaleString('en-US');
 box(80,640,String(st.orders),rt('yr_o'));box(560,640,String(st.countries),rt('yr_c'));box(80,900,k(st.sold),rt('yr_s'));box(560,900,'$'+k(st.profit),rt('yr_p'));
 x.fillStyle='rgba(255,255,255,.09)';x.beginPath();x.roundRect(80,1170,920,300,40);x.fill();x.fillStyle='#d6ff3d';x.beginPath();x.roundRect(120,1205,300,60,30);x.fill();x.fillStyle='#1a1240';x.font=`800 32px ${F}`;x.fillText(rt('yr_best').slice(0,18),140,1247);
 if(st.best){x.font=`110px ${F}`;x.fillText(st.best.e||'📦',120,1410);x.fillStyle='#fff';x.font=`800 46px ${F}`;const nm=(st.best.n||'').slice(0,26);x.fillText(nm,270,1370);x.fillStyle='#e2dcff';x.font=`600 38px ${F}`;x.fillText(st.bs+' ×',270,1430)}
 x.font=`70px ${F}`;x.textAlign='center';x.fillText(st.flags.join(' '),W/2,1600);x.fillStyle='#fff';x.font=`800 50px ${F}`;x.fillText('Panonia Dropshipping',W/2,1720);x.fillStyle='#b9b0e6';x.font=`500 32px ${F}`;x.fillText(rt('yr_fine'),W/2,1820);x.textAlign='left';
 return c.toDataURL('image/jpeg',.9)}
window.pdYear=async function(){try{SHURL=await yrRender()}catch(e){SHURL=''}
 modal(`<div class="sh"><h2>${esc(rt('yr_t'))}</h2><p class="mut">${esc(rt('yr_d'))}</p>${SHURL?`<img class="sh-prev" src="${SHURL}" alt="">`:''}
 <button class="pri" style="width:100%;margin-top:12px" onclick="IA.shShare()">${esc(rt('yr_share'))}</button><button style="width:100%;margin-top:8px" onclick="IA.closeM()">${esc(rt('yr_no'))}</button></div>`);try{pdTrack('year_card_open')}catch(e){}};
/* offered once in the window, after a sale, in a quiet moment */
setInterval(()=>{try{if(!yrOn()||!S||(S.sales||0)<1||localStorage.getItem('pd-yr26')||open()||fxOn()||titleOn()||awBusy)return;localStorage.setItem('pd-yr26','1');pdYear()}catch(e){}},15000);
