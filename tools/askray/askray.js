/*ASKRAY*/
/* ---------- "Stuck? Ask Ray" — always-on help button: where am I, quick answers, show me the next step ---------- */
var RAYW='home';
const RAYA={
 terms:{icon:'📖',title:'Load board words',li:[['💲','<b>$/mi</b> — pay per mile. Aim for $2.00 or more'],['↔️','<b>DH-O</b> — empty miles to the pickup. Nobody pays for them!'],['🟢','<b>CS</b> — broker credit score: 90+ pays on time, under 80 is risky'],['📅','<b>DTP</b> — days until you get paid']],cta:'Got it',skip:0},
 good:{icon:'✅',title:'How to pick a good load',li:[['💲','Pay of <b>$2.00 per mile</b> or more'],['↔️','<b>Short empty miles</b> to the pickup'],['🟢','Broker credit score <b>90+</b>'],['🚚','Your <b>equipment and weight</b> fit the load']],cta:'Got it',skip:0},
 bad:{icon:'🚫',title:'When a load is wrong for your truck',li:[['🚚','The load needs <b>other equipment</b> — a reefer load can’t go in a dry van'],['⚖️','The freight is <b>too heavy</b> for your truck'],['🔴','The broker’s <b>credit score is low</b> — you may wait long for your money'],['↔️','Too many <b>empty miles</b> to the pickup']],cta:'Got it',skip:0},
 start:{icon:'🎧',title:'What to do first',p:['Your truck is empty. Open the load board, find a load near you and call the broker.','Every hour the truck stands empty costs money.'],cta:'Got it',skip:0},
 say:{icon:'📞',title:'How to talk to a broker',li:[['1️⃣','Ask if the load is <b>still available</b>'],['2️⃣','Tell them <b>where your truck is</b> and check pickup, delivery and weight'],['3️⃣','Ask <b>what they pay</b>, then ask a bit more'],['4️⃣','Book it — or pass if the money is not good']],cta:'Got it',skip:0},
 more:{icon:'💰',title:'Should I ask for more money?',p:['Yes. Brokers post a lower price and leave room to go up. Asking +10% politely is normal — the worst answer is “no”, and you can still book at their price.'],cta:'Got it',skip:0},
 papers:{icon:'📄',title:'The paperwork',li:[['📝','<b>Rate con</b> — the contract: rate, pickup number, times and rules'],['📦','<b>BOL</b> — the receipt for the freight. Pallets and weight must match'],['✅','<b>POD</b> — the BOL signed at delivery. No POD, no payment']],cta:'Got it',skip:0},
 next:{icon:'🔎',title:'What next?',p:['Find the next load from the city where you delivered. Less empty miles = more money.'],cta:'Got it',skip:0}
};
function rayCtx(){
 if($('#lb')&&$('#lb').classList.contains('on'))return typeof LB!=='undefined'&&LB.sel!=null?'detail':'board';
 if($('#doc')&&$('#doc').classList.contains('on'))return /^(rc|bol:check|bol:pod)$/.test(RAYW)?RAYW:'rc';
 if(typeof CALL!=='undefined'&&CALL&&RAYW==='call')return CALL.pro?'pcall':'call';
 return RAYW==='lb'?'home':RAYW}
const RAYC={
 home:['Home screen',[['What do I do first?','start'],['What do $/mi, DH-O and CS mean?','terms']],'home'],
 board:['Load board',[['What do $/mi, DH-O and CS mean?','terms'],['How do I pick a good load?','good'],['Why is this load bad for my truck?','bad']],'board'],
 detail:['Load details',[['How do I pick a good load?','good'],['Why is this load bad for my truck?','bad'],['What do $/mi, DH-O and CS mean?','terms']],'detail'],
 call:['Call with the broker',[['What do I say to the broker?','say'],['Should I ask for more money?','more']],'call'],
 pcall:['Call with the broker',[['What do I say to the broker?','say'],['Should I ask for more money?','more']],'pcall'],
 rc:['Rate confirmation',[['What is in the paperwork?','papers']],'rc'],
 'bol:check':['Bill of lading (BOL)',[['What is in the paperwork?','papers']],'bol'],
 'bol:pod':['Proof of delivery (POD)',[['What is in the paperwork?','papers']],'pod'],
 drive:['On the road',[['What is in the paperwork?','papers']],'drive'],
 done:['Load delivered',[['What next?','next'],['How do I pick a good load?','good']],'done']
};
function rayNext(c){let id;
 if(c==='home')id='home';else if(c==='board')id=coachTarget('.lbc,tr[data-row]')?'row':'board';else if(c==='detail')id='detail';
 else if(c==='call')id={open:'c_open',ask:'c_ask',rate:'c_rate',final:'c_final',booked:'c_booked'}[CALL&&CALL.step];
 else if(c==='pcall')id=CALL&&CALL.step==='p_rate'?'p_offer':null;
 else id={rc:'rc','bol:check':'bol','bol:pod':'pod',drive:'drive',done:'done'}[c];
 const d=id&&TUS[id];
 if(d&&(!d.t||coachTarget(d.t)))return coachDef(Object.assign({},d,{skip:0}),id);
 coachDef({icon:'👆',title:'Your next step',p:['Look for the yellow button on the screen — it always moves the load forward.'],cta:'Got it',skip:0})}
function rayOpen(){coachClose();const c=rayCtx(),C=RAYC[c]||RAYC.home,k=whyKey($('#sheet')?$('#sheet').innerHTML:'');
 const o=document.createElement('div');o.id='cx';o.setAttribute('role','dialog');o.setAttribute('aria-label','Ask Ray');
 o.innerHTML=`<div class="cx-dim"></div><div class="cx-card ray-s"><div class="cx-h"><div class="cx-av">🎧</div><div class="cx-who"><b>Ray · your mentor</b></div><button class="ray-x" aria-label="Close">✕</button></div>
  <div class="cx-t">What do you need help with?</div><div class="ray-w">📍 You are here: ${C[0]}</div>
  ${k?`<button class="ray-q" data-rw="1">❓ Why did this happen?</button>`:''}
  ${C[1].map(([q,a])=>`<button class="ray-q" data-ra="${a}">${q}</button>`).join('')}
  <button class="ray-q" data-rg="1">📖 Open the dispatcher cheat sheet</button>
  <button class="cx-go ray-n" data-rn="1">👆 Show me the next step</button></div>`;
 document.body.appendChild(o);const s=o.querySelector('.cx-card');s.style.top='auto';s.style.bottom='calc(12px + env(safe-area-inset-bottom))';
 o.addEventListener('click',e=>{e.stopPropagation();const b=e.target.closest('button');
  if(!b){if(!e.target.closest('.cx-card'))coachClose();return}
  if(b.classList.contains('ray-x'))return coachClose();
  if(b.dataset.rw)return whyCard(k);
  if(b.dataset.ra){coachClose();return coachDef(RAYA[b.dataset.ra])}
  if(b.dataset.rg){coachClose();return openGL()}
  if(b.dataset.rn){coachClose();return rayNext(c)}},true)}
document.body.insertAdjacentHTML('beforeend','<button id="askRay" aria-label="Ask Ray for help"><span class="ar-av">🎧</span><span class="ar-t">Ask Ray</span></button>');
$('#askRay').addEventListener('click',e=>{e.stopPropagation();rayOpen()});
setInterval(()=>{const b=$('#askRay');if(!b)return;const hide=$('#cx')||$('#trMenu')||$('#intro')||$('#exitAsk')||$('#pro')||($('#gl')&&$('#gl').classList.contains('on'))||document.body.classList.contains('quizmode');b.style.display=hide?'none':''},500);
/*ASKRAYEND*/
