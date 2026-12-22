/* ===== 1.6.0: dispatcher points ★ — unlimited dry van loads, everything else earnable by playing; calm daily row; daily goal; driver messages; share ===== */
(function(){
const ST=store;const EQB=window.__daEQ.EQB,eqKey=window.__daEQ.eqKey;
const trk=(n,p)=>{try{track(n,p)}catch(e){}};
const dayKey=(o)=>{const d=new Date(Date.now()+(o||0)*864e5);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
/* ---------- points ---------- */
const TP_DAY=6;
function tpGet(){let o=ST.get('da-tp',null)||{p:0,t:0,d:'',n:0};if(o.d!==dayKey(0)){o.d=dayKey(0);o.n=0}return o}
function tpSet(o){ST.set('da-tp',o)}
const EXC=['cert','plus5','sc','sc5','dp','starter'];
function tpItems(){const L=[];
 EQB.forEach(k=>L.push({k:eqKey(k),n:EQ[k].i+' '+EQ[k].n,p:1.99,own:()=>!!FULL||DSV.has(eqKey(k)),give:()=>{DSV.give(eqKey(k))}}));
 Object.keys(DSP).forEach(k=>{if(EXC.includes(k))return;const d=DSP[k];const p=parseFloat(String(d[3]).replace(/[^0-9.]/g,''))||0;
  L.push({k,n:d[0]+' '+d[1],p,own:()=>DSV.has(k),need:/^ag\d/.test(k)?()=>DSV.has('agency'):null,give:()=>{DSV.give(k);try{if(k==='themes')dsTheme(ST.get('ds-theme','')||'night');if(k==='tz')dsTzBar()}catch(e){}}})});
 L.push({k:'pro',n:'⭐ PRO — every truck, trailer and region',p:9.99,own:()=>!!FULL,give:()=>{FULL=true;ST.set('haul-full',true);try{const t=$('#proTop');if(t)t.remove()}catch(e){}try{proSync()}catch(e){}try{genLoads()}catch(e){}}});
 return L}
const tpCost=p=>p<=1.99?15:p<=5.99?30:p<=9.99?50:80;
const tpFind=k=>tpItems().find(i=>i.k===k);
function tpDays(c){const o=tpGet(),need=Math.max(0,c-o.p);if(!need)return 0;const t=Math.max(0,TP_DAY-o.n);return need<=t?1:1+Math.ceil((need-t)/TP_DAY)}
function tpBox(it){const o=tpGet(),c=tpCost(it.p),ok=o.p>=c&&(!it.need||it.need());const w=Math.min(100,Math.round(o.p/c*100));
 return `<div class="tpb"><div class="tph"><div><b>★ ${o.p} / ${c}</b></div><div class="tpm">Today: ${o.n} / 6 ★</div></div><div class="tpbar"><i style="width:${w}%"></i></div>
 ${ok?`<button class="go tpgo" data-tpu="${it.k}">Unlock with ${c} ★</button>`:it.need&&!it.need()?`<p class="tps">Open Your Dispatch Agency first.</p>`:`<div class="tps"><div>About ${tpDays(c)} more days of dispatching</div><div>Every delivered load gives 1 ★ — up to 6 a day.</div></div>`}
 <button class="tpl" data-tpp="1">See your dispatcher path ›</button><p class="tps" style="margin-top:6px">Or unlock right away:</p></div>`}
function tpUnlock(k){const it=tpFind(k);if(!it||it.own())return;const o=tpGet(),c=tpCost(it.p);if(o.p<c||(it.need&&!it.need()))return;o.p-=c;o.u=o.u||{};o.u[k]=Date.now();tpSet(o);it.give();trk('tp_unlock',{item:k,cost:c});
 ['#eqSh','#ds','#pro','#tpPath'].forEach(s=>{try{const e=$(s);if(e)e.remove()}catch(e){}});try{dsToast('★ Unlocked with your dispatcher points · '+it.n)}catch(e){}try{pickScreen()}catch(e){}}
function tpPath(){trk('tp_path_open');const o=tpGet();const L=tpItems().sort((a,b)=>(a.own()-b.own())||(tpCost(a.p)-tpCost(b.p)));const w=document.createElement('div');w.id='tpPath';
 w.innerHTML=`<div class="tpbg"></div><div class="tpsh"><div class="tph"><div><h2>★ Your dispatcher path</h2></div><button class="tpx" aria-label="Close">✕</button></div>
 <p class="tps">Free forever: unlimited dry van loads across the USA. Everything else can be earned with ★ dispatcher points — or unlocked right away.</p>
 <div class="tpb"><div class="tph"><div><b>${o.p} ★ dispatcher points</b></div><div class="tpm">Today: ${o.n} / 6 ★</div></div><p class="tps">Every delivered load gives 1 ★ — up to 6 a day.</p></div>
 ${L.map(it=>{const c=tpCost(it.p),own=it.own(),ok=!own&&o.p>=c&&(!it.need||it.need());return `<div class="tpr${own?' own':''}"><div class="tph"><div><b>${esc(it.n)}</b></div><div class="tpm">${own?'✓ Unlocked':'★ '+c}</div></div>${own?'':`<div class="tpbar"><i style="width:${Math.min(100,Math.round(o.p/c*100))}%"></i></div>${ok?`<button class="go tpgo" data-tpu="${it.k}">Unlock with ${c} ★</button>`:''}`}</div>`}).join('')}
 <p class="tps" style="text-align:center">Training game · game money only · not real earnings</p></div>`;
 document.body.appendChild(w);w.querySelector('.tpx').onclick=()=>w.remove();w.querySelector('.tpbg').onclick=()=>w.remove()}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-tpu],[data-tpp]');if(!b)return;e.preventDefault();e.stopPropagation();if(b.dataset.tpu)tpUnlock(b.dataset.tpu);else tpPath()},true);
/* inject the points box next to every purchase of an earnable item */
function tpInject(){try{
 const sh=$('#eqSh');if(sh&&!sh.querySelector('.tpb')){const g=sh.querySelector('button.go');const k=Object.keys(EQ).find(x=>sh.innerHTML.includes(EQ[x].n));const it=k&&tpFind(eqKey(k));if(g&&it&&!it.own())g.insertAdjacentHTML('beforebegin',tpBox(it))}
 document.querySelectorAll('#ds button[data-zbuy]').forEach(b=>{const it=tpFind(b.dataset.zbuy);if(!it||it.own())return;const p=b.parentNode;if(p.querySelector('.tpb'))return;b.insertAdjacentHTML('beforebegin',tpBox(it))});
 const pb=$('#pro .pbot');if(pb&&!pb.querySelector('.tpb')){const it=tpFind('pro');if(it&&!it.own())pb.insertAdjacentHTML('afterbegin',tpBox(it))}
 document.querySelectorAll('#pro [data-buyd]').forEach(b=>b.style.display='none');
 document.querySelectorAll('#ds [data-zdsi="plus5"]').forEach(b=>b.style.display='none');
}catch(e){}}
new MutationObserver(()=>{if(document.querySelector('#eqSh:not(.tpd),#ds,#pro'))tpInject()}).observe(document.body,{childList:true});
/* ---------- calm daily row (replaces the 1.5.1 gift popup) ---------- */
const REW=[100,200,300,400,500,700,1000];
function dayClaim(){const s=ST.get('da-streak',{last:null,n:0});if(s.last===dayKey(0))return s;const n=s.last===dayKey(-1)?(s.n>=7?1:s.n+1):1;
 const m=REW[n-1];try{G.wk.net+=m}catch(e){}if(PAID()){try{const L=LIFE();L.net+=m;ST.set('haul-life',L)}catch(e){}}const o={last:dayKey(0),n,m};ST.set('da-streak',o);trk('streak_claim',{day:n});return o}
/* ---------- daily goal ---------- */
const GOALS=[{id:'d3',t:'Deliver 3 loads today',n:3},{id:'mi',t:'Deliver a load over 1,000 miles',n:1},{id:'hot',t:'Deliver the hot load of the day',n:1},{id:'pc',t:'Finish a load with a score of 80 or more',n:1}];
function goalGet(){let g=ST.get('da-goal',null);if(!g||g.d!==dayKey(0)){const i=Math.floor((Date.now()/864e5))%GOALS.length;g={d:dayKey(0),id:GOALS[i].id,c:0,done:0};ST.set('da-goal',g)}return g}
function goalStep(l,pc){const g=goalGet();if(g.done)return;const G0=GOALS.find(x=>x.id===g.id);let hit=0;
 if(g.id==='d3')hit=1;else if(g.id==='mi')hit=(l&&l.mi>=1000)?1:0;else if(g.id==='hot')hit=(l&&l.hot)?1:0;else if(g.id==='pc')hit=(pc!=null&&pc>=80)?1:0;
 if(!hit)return;g.c++;if(g.c>=G0.n){g.done=1;try{G.wk.net+=500}catch(e){}trk('goal_done',{goal:g.id});setTimeout(()=>{try{dsToast('🎯 Goal done · '+G0.t+' · +$500')}catch(e){}},2600)}ST.set('da-goal',g)}
/* ---------- awards after every delivered load ---------- */
window.__daLoadDone=function(l,pc){try{const t=tpGet();if(t.n<TP_DAY){t.n++;t.p++;t.t=(t.t||0)+1;tpSet(t);trk('tp_earn',{total:t.t});setTimeout(()=>{try{dsToast('★ +1 dispatcher point · '+t.p+' total')}catch(e){}},1800)}else setTimeout(()=>{try{dsToast('Today\'s 6 ★ are collected — more tomorrow')}catch(e){}},1800)}catch(e){}
 try{goalStep(l,pc)}catch(e){}
 try{ST.set('da-ldc',(ST.get('da-ldc',0)||0)+1)}catch(e){}
 setTimeout(()=>{try{doneExtras(l)}catch(e){}},400)};
/* ---------- driver messages + share on the delivered screen ---------- */
const DRV=[
 {q:'Boss, the receiver says my appointment is tomorrow, not today. What do I do?',a:['Check the rate confirmation','Tell him to just wait','Cancel the load'],ok:0,r:'Always check the rate confirmation first. If it says today, call the broker — the broker fixes it with the receiver, and you can ask for layover pay.'},
 {q:'I\'ve been waiting at the shipper for 3 hours and they still haven\'t loaded me.',a:['Ask the broker for detention pay','Leave without the load','Say nothing'],ok:0,r:'Most rate cons pay detention after 2 free hours. Tell the broker right away, with check-in and check-out times — that is how drivers get paid for waiting.'},
 {q:'There\'s heavy snow on I-80 in Wyoming. Should I keep driving?',a:['Park safely and tell the broker','Drive faster to be on time','Turn off the phone'],ok:0,r:'Safety first. A good dispatcher tells the driver to park safely and updates the broker with a new ETA. A late load is better than an accident.'},
 {q:'My check engine light is on, 80 miles from delivery.',a:['Find the nearest truck repair and update the broker','Ignore it and keep going','Drop the trailer on the road'],ok:0,r:'Send the driver to the nearest shop and tell the broker at once. Brokers can move the appointment if they know early.'}];
function doneExtras(l){const sh=$('#sheet');if(!sh||sh.querySelector('.drv,.shr'))return;const go=sh.querySelector('button.go[data-d="next"]');if(!go)return;
 const ldc=ST.get('da-ldc',0)||0;let h='';
 if(ldc>=3&&ldc%4===3){const d=DRV[Math.floor(ldc/4)%DRV.length];h+=`<div class="drv"><div class="drt"><div>📱 Driver</div><div>${esc(typeof TN==='function'?TN():'T101')}</div></div><p class="drq">${esc(d.q)}</p>${d.a.map((x,i)=>`<button class="dra" data-dra="${i}">${esc(x)}</button>`).join('')}<p class="drr" style="display:none"></p></div>`;
  setTimeout(()=>{const c=sh.querySelector('.drv');if(!c)return;c.querySelectorAll('[data-dra]').forEach(b=>b.onclick=ev=>{ev.stopPropagation();const i=+b.dataset.dra;c.querySelectorAll('[data-dra]').forEach(x=>{x.disabled=true;x.classList.toggle('ok',+x.dataset.dra===d.ok);x.classList.toggle('no',+x.dataset.dra===i&&i!==d.ok)});const r=c.querySelector('.drr');r.innerHTML='<div><b>🎧 Ray</b></div><div>'+esc(d.r)+'</div>';r.style.display='block';trk('driver_msg',{ok:i===d.ok?1:0})})},0)}
 h+=`<div class="shr"><div>${esc(l&&l.o?short(l.o)+' → '+short(l.d):'')}</div><button class="shb" data-shb="1">↗ Share</button></div>`;
 go.insertAdjacentHTML('beforebegin',h);
 const sb=sh.querySelector('[data-shb]');if(sb)sb.onclick=async ev=>{ev.stopPropagation();trk('share_tap');const t='I just dispatched '+(l&&l.o?short(l.o)+' → '+short(l.d):'a load')+' in Dispatch Academy 🚛 Can you beat my load? (training game, game money only)';
  try{if(navigator.share){await navigator.share({text:t});return}}catch(e){return}try{await navigator.clipboard.writeText(t);dsToast('Copied — paste it anywhere')}catch(e){}}}
/* ---------- pick screen: points chip, calm daily row, goal row, away note ---------- */
function awayNote(){const last=ST.get('da-last',0)||0;const h=(Date.now()-last)/36e5;if(!last||h<8)return '';const AGX=window.__daAG;if(!AGX||!AGX.on())return '';
 const k=ST.get('da-away-d','');if(k===dayKey(0))return '';ST.set('da-away-d',dayKey(0));const n=DSV.has('ag15')?15:DSV.has('ag10')?10:DSV.has('ag6')?6:3;const loads=Math.max(1,Math.floor(Math.min(12,h)/8*n));const fee=loads*140;
 try{const o=AGX.AS();o.tot=(o.tot||0)+fee;o.wk=(o.wk||0)+fee;ST.set(AGX.AGK,o)}catch(e){return ''}trk('away_note',{loads});
 return `<div class="cal"><div>🏢 Your dispatchers delivered ${loads} loads while you were away.</div><div>The fees are in Your agency.</div></div>`}
{const _p=pickScreen;pickScreen=async function(){const r=await _p.apply(this,arguments);try{const sh=$('#sheet');const lb=sh&&sh.querySelector('[data-lb]');if(lb&&!sh.querySelector('.tpchip')){
 const o=tpGet(),s=DONE>=1?dayClaim():null,g=goalGet(),G0=GOALS.find(x=>x.id===g.id);
 const h=`${awayNote()}<div class="tprow"><button class="tpchip" data-tpp="1">★ ${o.p} dispatcher points</button><div class="tpm">Today: ${o.n} / 6 ★</div></div>
 ${s?`<div class="cal">🔥 Day ${s.n} in a row · +${money(s.m||REW[s.n-1])} bonus added</div>`:''}
 <div class="cal gl"><div>🎯 Today's goal: ${esc(G0.t)}</div><div><b>${g.done?'✓ +$500':g.c+' / '+G0.n}</b></div></div>`;
 lb.insertAdjacentHTML('beforebegin',h)}}catch(e){}ST.set('da-last',Date.now());return r}}
document.addEventListener('visibilitychange',()=>{if(document.hidden)ST.set('da-last',Date.now())});
const st=document.createElement('style');st.textContent=`
.tpb{background:#f6f8fc;border:1px solid #dfe5ef;border-radius:14px;padding:11px 12px;margin:10px 0;color:#0b1630;text-align:left}
.tph{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:14px}.tph .tpm{color:#6b7790;font-size:12.5px;white-space:nowrap}.tph h2{margin:0;font-size:20px}
.tpbar{height:8px;background:#e6ebf3;border-radius:6px;overflow:hidden;margin:7px 0 4px}.tpbar i{display:block;height:100%;background:linear-gradient(90deg,#2ecc8f,#ffcc2e)}
.tps{font-size:12.5px;color:#5a6d8c;margin:4px 0 0}.tpgo{width:100%;margin-top:8px}.tpl{margin-top:8px;background:#fff;border:1px solid #cfd6e2;border-radius:10px;padding:7px 10px;font-size:13px;color:#0b1630}
.tprow{display:flex;justify-content:space-between;align-items:center;margin:0 0 8px}.tprow .tpm{font-size:12.5px;color:#6b7790}
.tpchip{background:#fff8e1;border:1px solid #f1d36b;border-radius:20px;padding:6px 12px;font-size:13px;font-weight:800;color:#0b1630}
.cal{background:#f6f8fc;border:1px solid #e4e8f0;border-radius:12px;padding:8px 11px;margin:0 0 8px;font-size:13.5px;color:#1d2a44}.cal.gl{display:flex;justify-content:space-between;gap:8px}.cal.gl b{white-space:nowrap}
#tpPath .tpbg{position:fixed;inset:0;background:#0b1630a6;z-index:9990}#tpPath .tpsh{position:fixed;left:0;right:0;bottom:0;max-height:86vh;overflow:auto;background:#fff;color:#0b1630;border-radius:22px 22px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom));z-index:9991;max-width:560px;margin:0 auto}
.tpx{background:#eef2f8;border:0;border-radius:10px;padding:6px 10px}.tpr{background:#f6f8fc;border:1px solid #e4e8f0;border-radius:12px;padding:10px 12px;margin:7px 0}.tpr.own{opacity:.6}
.drv{background:#f6f8fc;border:1px solid #dfe5ef;border-radius:14px;padding:11px 12px;margin:10px 0}.drt{font-size:12.5px;color:#6b7790;display:flex;gap:6px}.drq{margin:6px 0 8px;font-size:14.5px}
.dra{display:block;width:100%;text-align:left;margin:5px 0;background:#fff;border:1px solid #cfd6e2;border-radius:10px;padding:9px 11px;font-size:14px;color:#0b1630}.dra.ok{border-color:#2ecc8f;background:#eafaf2}.dra.no{border-color:#e2513c;background:#fdeeee}
.drr{font-size:13.5px;color:#1d2a44;background:#fff8e1;border-radius:10px;padding:8px 10px;margin:8px 0 0}
.shr{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:8px 0;font-size:13px;color:#6b7790}.shb{background:#fff;border:1px solid #cfd6e2;border-radius:10px;padding:6px 12px;font-size:13px;color:#0b1630}`;document.head.appendChild(st);
/* no flicker: skip rewriting identical SVG content on the map */
{const d=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');Object.defineProperty(Element.prototype,'innerHTML',{configurable:true,enumerable:d.enumerable,get(){return d.get.call(this)},
 set(v){if(this instanceof SVGElement){const sv=String(v);if(this.__ih===sv&&this.childNodes.length&&d.get.call(this)===this.__ihOut)return;d.set.call(this,v);this.__ih=sv;this.__ihOut=d.get.call(this);return}d.set.call(this,v)}})}
window.__tp={tpGet,tpSet,tpPath,tpUnlock,tpItems};
})();
