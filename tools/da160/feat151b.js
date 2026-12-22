/* ===== 1.5.1: come-back features — welcome back, 7-day streak, hot load of the day, reminders ===== */
(function(){
const ST=store;
const tr=(k,...a)=>{let v=k;try{if(TRON&&TR[TRL]&&TR[TRL][k])v=TR[TRL][k]}catch(e){}return v.replace(/\{(\d+)\}/g,(m,i)=>a[i]!=null?a[i]:m)};
const trk=(n,p)=>{try{track(n,p)}catch(e){}};
const dayKey=(o)=>{const d=new Date(Date.now()+(o||0)*864e5);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()};
const REW=[{l:1,m:100},{l:0,m:200},{l:1,m:300},{l:0,m:400},{l:1,m:500},{l:0,m:700},{l:3,m:1000}];
const C0=window.Capacitor;const NATIVE=(()=>{try{return C0&&C0.isNativePlatform&&C0.isNativePlatform()}catch(e){return false}})();
const LN=(()=>{try{if(!NATIVE)return null;return(C0.Plugins&&C0.Plugins.LocalNotifications)||(C0.registerPlugin&&C0.registerPlugin('LocalNotifications'))||null}catch(e){return null}})();
/* ---------- hot load of the day: one load on the board pays +25% until midnight ---------- */
const HOTX=1.25;
const msToMid=()=>{const d=new Date();const m=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1);return m-d};
const hhmm=ms=>{const h=Math.floor(ms/36e5),m=Math.floor(ms%36e5/6e4);return h+'h '+String(m).padStart(2,'0')+'m'};
{const _g=lbGen;lbGen=function(){const r=_g.apply(this,arguments);try{const L=LB.res||[];if(L.length&&!L.some(x=>x.hot)){let i=L.findIndex(x=>x.show&&x.eqOk&&x.o===LB.o);if(i<0)i=L.findIndex(x=>x.show&&x.eqOk);if(i<0)i=0;const l=L[i];
 l.hot=1;l.posted=r25(l.posted*HOTX);l.market=r25(l.market*HOTX);l.max=r25(l.max*HOTX);l.show=true;l.age=3;lbSort()}}catch(e){}return r}}
{const _r=rLB;rLB=function(){const r=_r.apply(this,arguments);try{(LB.res||[]).forEach((l,i)=>{if(!l.hot)return;
 document.querySelectorAll('#lb [data-row="'+i+'"]').forEach(el=>{if(el.querySelector('.dahotb'))return;el.classList.add('dahotrow');const t=el.tagName==='TR'?el.querySelector('td'):el.querySelector('.r1 span');if(t)t.insertAdjacentHTML('afterbegin','<span class="dahotb">🔥 HOT</span> ')})});
 if(LB.sel!=null&&LB.res[LB.sel]&&LB.res[LB.sel].hot){const h=document.querySelector('#lb .lbd .r1');if(h&&!document.querySelector('#lb .dahotd'))h.insertAdjacentHTML('afterend','<div class="dahotd">🔥 <b>Hot load of the day</b> · +25% rate · expires at midnight</div>')}
}catch(e){}return r}}
/* ---------- streak + welcome back (once a day) ---------- */
const SK=()=>ST.get('da-streak',{last:null,n:0});
function streakNext(){const s=SK();const t=dayKey(0),y=dayKey(-1);if(s.last===t)return null;let n=s.last===y?s.n+1:1;if(n>7)n=1;return n}
function giveReward(n){const r=REW[n-1];const free=!PAID();
 if(free&&r.l){const x=ST.get('ds-x',{});const cur=x.d===today()?x.n:0;ST.set('ds-x',{d:today(),n:cur+r.l})}
 try{G.wk.net+=r.m}catch(e){}if(PAID()){try{const L=LIFE();L.net+=r.m;ST.set('haul-life',L)}catch(e){}}
 ST.set('da-streak',{last:dayKey(0),n});trk('streak_claim',{day:n})}
function dayHtml(n){const away=Date.now()-(ST.get('da-last',0)||0)>12*36e5&&ST.get('da-last',0);const free=!PAID();
 const cells=REW.map((r,i)=>{const d=i+1;const cls=d<n?'ok':d===n?'now':d===7?'big':'';const g=d<n?'✓':(free&&r.l?(r.l>1?'+'+r.l+'🚛':'🚛'):'$'+(r.m>=1000?(r.m/1000)+'k':r.m));return `<div class="dad ${cls}"><small>${d}</small><b>${g}</b></div>`}).join('');
 const r=REW[n-1];const gift=(free&&r.l?`+${r.l} ${r.l>1?'free loads':'free load'} today · `:'')+`+${money(r.m)} bonus`;
 return `<div class="dabk"></div><div class="dash" role="dialog" aria-label="Daily gift">
 ${away?`<h2>👋 Welcome back, dispatcher!</h2><p class="sub">Truck ${esc(TN())} is empty in <b>${esc(G.city)}</b>. New loads are on the board.</p>`:''}
 <h2>🔥 Day ${n} on the job!</h2><p class="sub">Show up every day — like a real dispatcher.</p>
 <div class="dadays">${cells}</div>
 <p class="sub" style="margin:6px 0 2px">🎁 <b>Today: ${gift}</b></p>
 ${n<7?`<p class="sub" style="font-size:12px;margin:0">Day 7: +3 free loads and a $1,000 bonus</p>`:''}
 <div class="dahotl">🔥 <b>Hot load of the day</b> — one load on the board pays +25%. Expires in ${hhmm(msToMid())}.</div>
 <button class="y" id="daClaim" style="width:100%;margin-top:10px">Claim today's gift</button>
 <p class="dagm">Game money only — not real earnings. Missing a day just restarts the streak.</p></div>`}
function trIn(el){}
function showDay(){const n=streakNext();if(!n||$('#daDay'))return false;const w=document.createElement('div');w.id='daDay';w.innerHTML=dayHtml(n);document.body.appendChild(w);trIn(w);trk('streak_view',{day:n});
 w.addEventListener('click',e=>e.stopPropagation());
 w.querySelector('#daClaim').onclick=()=>{giveReward(n);try{if(typeof bubbleTxt!=='undefined')place()}catch(e){}
  if(LN&&ST.get('da-notif',null)===null){w.querySelector('.dash').innerHTML=`<h2>🔔 Remind me tomorrow?</h2><p class="sub">One short reminder a day when your gift and the hot load are ready. You can turn it off anytime in your phone settings.</p><button class="y" id="daNy" style="width:100%">Yes, remind me</button><button id="daNn" style="width:100%;margin-top:8px">No thanks</button>`;trIn(w);
   w.querySelector('#daNy').onclick=async()=>{let ok=false;try{const p=await LN.requestPermissions();ok=p&&p.display==='granted'}catch(e){}ST.set('da-notif',ok);trk('notif_opt',{ok:ok?1:0});w.remove();sched();rePick()};
   w.querySelector('#daNn').onclick=()=>{ST.set('da-notif',false);trk('notif_opt',{ok:0});w.remove();rePick()};return}
  w.remove();sched();rePick()};
 return true}
function rePick(){try{if($('#sheet')&&$('#sheet [data-lb]'))pickScreen()}catch(e){}}
/* ---------- reminder: max 1 per day, only if the player said yes ---------- */
async function sched(){if(!LN||ST.get('da-notif',null)!==true)return;try{await LN.cancel({notifications:[{id:151}]})}catch(e){}
 const s=SK();const n=s.last===dayKey(0)?(s.n>=7?1:s.n+1):1;const d=new Date();const at=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1,18,0,0);
 const body=tr('Your day {0} gift and today\'s hot load are waiting. Your truck is empty — book a load!',n);
 try{await LN.schedule({notifications:[{id:151,title:'🚛 Dispatch Academy',body,schedule:{at,allowWhileIdle:true}}]})}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(document.hidden){ST.set('da-last',Date.now());sched()}});
window.addEventListener('pagehide',()=>{ST.set('da-last',Date.now())});
/* ---------- hook into the "Pick a load" screen ---------- */
{const _p=pickScreen;pickScreen=async function(){const r=await _p.apply(this,arguments);try{
 const lb=$('#sheet [data-lb]');if(lb&&!$('#sheet .dahotbar')){lb.insertAdjacentHTML('beforebegin',`<button class="dahotbar" data-lb="1">🔥 <b>Hot load of the day</b> · +25% rate</button>`);trIn($('#sheet .dahotbar'))}
 if(lb&&LN&&DONE>=2&&ST.get('da-notif',null)===null&&!$('#sheet .dant')){lb.insertAdjacentHTML('afterend','<div class="cal dant"><div>🔔 A short reminder once a day when your bonus and the hot load are ready?</div><div style="display:flex;gap:8px;margin-top:6px"><button class="dany" style="flex:1">Yes, remind me</button><button class="dann" style="flex:1">No thanks</button></div></div>');const box=$('#sheet .dant');
  box.querySelector('.dany').onclick=async ev=>{ev.stopPropagation();let ok=false;try{const p=await LN.requestPermissions();ok=p&&p.display==='granted'}catch(e){}ST.set('da-notif',ok);trk('notif_opt',{ok:ok?1:0});box.remove();sched()};
  box.querySelector('.dann').onclick=ev=>{ev.stopPropagation();ST.set('da-notif',false);trk('notif_opt',{ok:0});box.remove()}}
}catch(e){}if(!ST.get('da-last',0))ST.set('da-last',Date.now());return r}}
const st=document.createElement('style');st.textContent=`
#daDay .dabk{position:fixed;inset:0;background:#0b1630b8;z-index:9990}
#daDay .dash{position:fixed;left:12px;right:12px;top:50%;transform:translateY(-50%);max-width:460px;margin:0 auto;background:#fff;color:#0b1630;border-radius:20px;padding:16px;z-index:9991;box-shadow:0 18px 50px #000a;animation:daIn .3s ease}
@keyframes daIn{from{opacity:0;transform:translateY(-44%)}to{opacity:1;transform:translateY(-50%)}}
#daDay h2{margin:2px 0 4px;font-size:20px}#daDay .sub{margin:0 0 6px}
.dadays{display:grid;grid-template-columns:repeat(7,1fr);gap:5px;margin:8px 0}
.dad{border-radius:10px;background:#eef2f8;text-align:center;padding:6px 0;color:#5a6d8c}.dad small{display:block;font-size:10px}.dad b{font-size:14px}
.dad.ok{background:#2ecc8f;color:#fff}.dad.now{background:#ffcc2e;color:#0b1630;outline:2px solid #d9a441}.dad.big{background:#ffe7f1;color:#c2185b}
.dahotl{background:#fff4e5;border:1px solid #ffb45c;border-radius:12px;padding:8px 10px;font-size:13px;margin-top:6px}
.dagm{font-size:11px;color:#8a9bb8;text-align:center;margin:8px 0 0}
.dahotbar{display:block;width:100%;text-align:left;font-family:inherit;background:#fff4e5;color:#7a3d00;border:1px solid #ffc98a;border-radius:12px;padding:9px 12px;margin:0 0 10px;font-size:14px;cursor:pointer}
.dahotbar span{opacity:.9;font-size:12.5px}
.dahotb{display:inline-block;background:#ff3d6e;color:#fff;border-radius:7px;padding:0 6px;font-size:11px;font-weight:700}
#lb .dahotrow{background:#fff8ef!important}
.dahotd{background:#fff4e5;border:1px solid #ffb45c;border-radius:10px;padding:7px 10px;margin:6px 0;font-size:13px;color:#0b1630}`;document.head.appendChild(st);
/* consent right after the language choice (first start), not after the first load */
{let had=false;new MutationObserver(()=>{const m=!!$('#trMenu');if(had&&!m){setTimeout(()=>{try{if(FA&&AOK===null&&!$('#intro')&&!$('#trMenu')&&!document.querySelector('#sheet [data-d="ev:y"]'))askAnalytics().then(pickScreen)}catch(e){}},400)}had=m}).observe(document.body,{childList:true})}
window.__daShowDay=showDay;
})();
