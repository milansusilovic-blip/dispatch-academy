/* ===== 1.9.0 Challenges (calm, game-days, ★ rewards) ===== */
const CHL=[
 {id:'c_mug',pid:'mug',o:'PT',q:300,b:4200,r:5,i:'☕',t:'Mugs from Portugal',d:'Order 300 ceramic mugs from Portugal and keep the total cost under $4,200.'},
 {id:'c_tote',pid:'tote',q:500,b:2600,r:5,i:'👜',t:'Tote bags on a budget',d:'Bring 500 cotton tote bags for under $2,600 in total.'},
 {id:'c_yoga',pid:'yoga',o:'IN',q:300,mk:['lcl','fcl'],r:5,i:'🧘',t:'Yoga mats by sea',d:'Ship 300 yoga mats from India by sea, not by plane.'},
 {id:'c_lamp',pid:'lamp',o:'VN',q:200,b:3100,r:5,i:'💡',t:'Lamps from Vietnam',d:'Order 200 LED desk lamps from Vietnam for under $3,100 in total.'},
 {id:'c_soap',pid:'soap',o:'RS',q:200,b:2500,r:5,i:'🧼',t:'Handmade soap from Serbia',d:'Bring 200 boxes of handmade soap from Serbia for under $2,500.'},
 {id:'c_sell',sell:30,r:3,i:'🛒',t:'Quick task: 30 sales',d:'Sell 30 items in Panonia. Every sale counts, also while you are away.'}
];
function chGet(){let o;try{o=JSON.parse(localStorage.getItem('pd-ch')||'null')}catch(e){}return o||{done:{},act:{}}}
function chSet(o){try{localStorage.setItem('pd-ch',JSON.stringify(o))}catch(e){}}
function chSold(){let n=0;try{for(const k in S.list)n+=+(S.list[k].sold||0)}catch(e){}return n}
function chWeek(){return Math.floor((Date.now()/864e5+3)/7)}
function chList(){const w=chWeek(),g=chGet(),a=[CHL[(w*2)%5],CHL[(w*2+1)%5]];CHL.forEach(c=>{if(!c.sell&&!a.includes(c)&&g.act[c.id]&&g.act[c.id].oid&&!g.done[c.id])a.unshift(c)});return [...a,Object.assign({},CHL[5],{id:'c_sell'+w})]}
function chStart(c,g){if(c.sell&&!g.act[c.id]){g.act[c.id]={base:chSold(),w:chWeek()}}}
{const _po=placeOrder;placeOrder=function(){const d=draft;let info=null;try{info={pid:d.pid,o:d.origin,q:+d.qty,tot:d.calc&&d.calc.total,mk:d.calc&&d.calc.mode&&d.calc.mode.k}}catch(e){}
 const n0=S.orders.length;const r=_po.apply(this,arguments);
 try{if(info&&S.orders.length>n0){const ord=S.orders[S.orders.length-1],g=chGet();let ch=0;
  chList().forEach(c=>{if(c.sell||g.done[c.id]||(g.act[c.id]&&g.act[c.id].oid))return;
   if(c.pid!==info.pid||(c.o&&c.o!==info.o)||info.q<c.q)return;
   if(c.mk&&!c.mk.includes(info.mk)){g.act[c.id]={miss:'mode'};ch=1;return}
   if(c.b&&info.tot>c.b){g.act[c.id]={miss:'b',tot:Math.round(info.tot)};ch=1;return}
   g.act[c.id]={oid:ord.id,tot:Math.round(info.tot||0)};ch=1;setTimeout(()=>{try{toast('🎯 Challenge: 2 of 3 steps done')}catch(e){}},900)});
  if(ch)chSet(g)}}catch(e){}return r}}
function chEval(silent){if(!S)return;const g=chGet();let ch=0;
 chList().forEach(c=>{if(g.done[c.id])return;chStart(c,g);const a=g.act[c.id];if(!a)return;
  let ok=false;if(c.sell)ok=chSold()-a.base>=c.sell;else if(a.oid){const o=S.orders.find(x=>x.id===a.oid);ok=!o||!['prod','ready','transit'].includes(o.stage)}
  if(ok){g.done[c.id]=Date.now();ch=1;const t=tpGet();t.p+=c.r;t.t=(t.t||0)+c.r;tpSet(t);try{window.pdTrack&&pdTrack('ch_done',{id:c.id})}catch(e){}
   if(!silent)Q.push(()=>chDone(c))}});
 if(ch||1)chSet(g)}
{const _ap2=arrivePopup;arrivePopup=function(){const r=_ap2.apply(this,arguments);try{chEval()}catch(e){}return r}}
{const _ds=daySales;daySales=function(){const r=_ds.apply(this,arguments);try{chEval()}catch(e){}return r}}
function chSteps(c,g){const a=g.act[c.id]||{},dn=!!g.done[c.id];
 if(c.sell){const s=a.base!=null?Math.max(0,chSold()-a.base):0;return {pct:dn?100:Math.min(100,Math.round(s/c.sell*100)),rows:[[dn||s>=c.sell,'Sold: #1 of #2'.replace('#1',Math.min(s,c.sell)).replace('#2',c.sell)]]}}
 const o1=!!a.oid,o=a.oid&&S.orders.find(x=>x.id===a.oid),arr=dn||(o1&&(!o||!['prod','ready','transit'].includes(o.stage)));
 const rows=[[o1,'Order placed'],[o1,c.b?'Total under $'+c.b.toLocaleString('en-US'):'Shipped by sea'],[arr,arr?'Goods arrived':o?'On the way · arrives in about #1 days'.replace('#1',Math.max(1,Math.ceil((o.days||0)-(o.el||0)+(o.stage==='prod'?(o.prodEnd-S.day):0)))):'Goods arrived']];
 if(a.miss==='b')rows[1]=[false,'Last try: $#1 – over the budget. Try a cheaper ship or supplier.'.replace('#1',a.tot.toLocaleString('en-US'))];
 if(a.miss==='mode')rows[1]=[false,'Last try went by plane. Pick a ship this time.'];
 return {pct:Math.round(rows.filter(x=>x[0]).length/3*100),rows}}
function chOpen(){chEval(true);const g=chGet(),L=chList();
 (f=>f())(()=>{modal(`<div class="chx"><div class="row sp"><h2>🎯 Challenges</h2><button class="sm" onclick="IA.closeM()">✕</button></div>
 <p class="mut">New challenges every week. Calm, no timers – they also move forward while you are away.</p>
 ${L.map(c=>{const st=chSteps(c,g),dn=!!g.done[c.id];return `<div class="ch-c${dn?' dn':''}"><div class="ch-h"><span class="ch-i">${c.i}</span><div><b>${esc(c.t)}</b><small>${esc(c.d)}</small></div><em>${dn?'✓':'+'+c.r+' ★'}</em></div>
 <div class="ch-bar"><i style="width:${st.pct}%"></i></div><ul>${st.rows.map(x=>`<li class="${x[0]?'ok':''}"><i>${x[0]?'✓':'○'}</i> <span>${esc(x[1])}</span></li>`).join('')}</ul>
 ${!dn&&c.pid&&!(g.act[c.id]&&g.act[c.id].oid)?`<button class="sm ch-go" onclick="IA.chGo('${c.id}')">Start this order</button>`:''}</div>`}).join('')}
 <p class="mut bx-disc">A learning game. Game money only. No income guaranteed.</p></div>`)})}
function chGo(id){const c=CHL.find(x=>x.id===id);if(!c)return;try{startOrder(c.pid)}catch(e){}}
function chDone(c){modal(`<div class="chx chd"><div class="ch-big">${c.i}</div><h2>Challenge done</h2><p><b>${esc(c.t)}</b></p><p class="ch-st">+${c.r} ★</p><p class="mut">Use your stars to unlock countries and markets on your trading path.</p>
 <button class="pri" style="width:100%;margin-top:10px" onclick="IA.closeM()">Nice</button></div>`)}
/* 🎯 button under ⭐ Levels, next to Achievements / Reminders */
{const _lv2=levels;levels=function(){const r=_lv2.apply(this,arguments);try{const b=document.querySelector('#modal .r182');if(b&&!b.querySelector('.ch-btn')){const g=chGet(),L=chList(),n=L.filter(c=>g.done[c.id]).length;
 b.insertAdjacentHTML('beforeend',`<button class="ch-btn" onclick="IA.chOpen()">🎯 Challenges · ${n}/${L.length}</button>`)}}catch(e){}return r}}
setTimeout(()=>{try{Object.assign(window.IA,{chOpen,chGo})}catch(e){}},0);
/* translate the new 1.8.3/1.9 screens too */
{let q=0;const R='#e3Sheet,#e3News,#modal:has(.chx),#modal:has(.e3n-v),#modal:has(.e3tp),.ch-btn';new MutationObserver(()=>{if(q)return;q=1;setTimeout(()=>{q=0;try{if(LANG!=='en'||window.__txHarvest)document.querySelectorAll(R).forEach(r=>txRun(r))}catch(e){}},30)}).observe(document.documentElement,{childList:true,subtree:true,characterData:true})}

/* challenge note on the phone: replaces the plain "goods arrived" reminder for a challenge order (only if the player turned on arrival reminders) */
function chTx(k,a,b){let t=k;try{const D=TXD[LANG];if(D&&D[k])t=D[k]}catch(e){}return t.replace('#1',a==null?'':a).replace('#2',b==null?'':b)}
{const _np=ntPlan;ntPlan=function(){const ev=_np.apply(this,arguments);try{const g=chGet(),LN=ntLN();const live=CHL.filter(c=>!c.sell&&!g.done[c.id]&&g.act[c.id]&&g.act[c.id].oid);
 const mine=[];live.forEach(c=>{const o=S.orders.find(x=>x.id===g.act[c.id].oid);if(!o)return;const nm=(P(o.pid)||{}).n;const j=ev.findIndex(e=>e.k==='arr'&&e.n===nm);if(j>=0){mine.push({t:ev[j].t,c,nm});ev.splice(j,1)}});
 if(LN){LN.cancel({notifications:[{id:8209}]}).catch(()=>{}).then(()=>{if(!mine.length)return;const m=mine[0];return LN.schedule({notifications:[{id:8209,title:chTx('🎯 Challenge almost done'),body:chTx('Your goods for “#1” arrive now. Open the game to collect +#2 ★.',m.c.t&&chTx(m.c.t),m.c.r),schedule:{at:new Date(m.t),allowWhileIdle:false}}]})}).catch(()=>{})}}catch(e){}return ev}}
/* restore + prices for every pack added after the shop's first native check (Seafood, Iberia, Central Europe, Outdoor, Everything) */
function chNativeSync(show){try{if(typeof BXNP==='undefined'||!BXNP)return;const all=Object.values(BXI).filter(x=>x&&x.id),ids=all.map(x=>x.id),nonc=all.filter(x=>!x.c).map(x=>x.id);
 BXNP.getProducts({productIdentifiers:ids,productType:'inapp'}).then(r=>{(r&&r.products||[]).forEach(p=>{try{if(p.priceString&&typeof BXPR!=='undefined')BXPR[p.identifier]=p.priceString}catch(e){}})}).catch(()=>{});
 BXNP.getPurchases({productType:'inapp'}).then(r=>{(r&&r.purchases||[]).filter(p=>!p.revocationDate&&(p.purchaseState==null||p.purchaseState==='PURCHASED'||String(p.purchaseState)==='1')).map(p=>p.productIdentifier).filter(i=>nonc.includes(i)).forEach(i=>{try{window.PDUnlock(i)}catch(e){}})}).catch(()=>{})}catch(e){}}
setTimeout(()=>{chNativeSync();try{if(window.PDStore&&window.PDStore.restore){const _r=window.PDStore.restore;window.PDStore.restore=async function(){const x=await _r.apply(this,arguments);chNativeSync();return x}}}catch(e){}},2500);
