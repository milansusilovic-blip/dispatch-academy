/* ---------- mentor tutorial (first load), PRO explanations and "Why did this happen?" help ---------- */
let TU=store.get('haul-tut',null)||{on:DONE===0,asked:DONE===0?1:0,seen:{}};TU.seen=TU.seen||{};const tuSave=()=>store.set('haul-tut',TU);
const TUORD=['home','board','row','detail','c_open','c_ask','c_rate','c_final','c_booked','rc','bol','drive','pod','done'];
const TUS={
 ask:{icon:'🎧',title:'Want a guided tour?',p:['Ray, a senior dispatcher, can walk you through one load step by step — every button explained.'],cta:'Yes, show me',alt:'No thanks',skip:0},
 home:{t:'[data-lb]',title:"Let's book your first load together",p:["Hi! I'm Ray, a senior dispatcher. Your truck is empty — every hour empty costs money. Let's find it a load.",'Tap Open the load board.'],cta:'Show me'},
 board:{t:'.lbsearch',title:'This is the load board',li:[['📍','<b>Origin</b> — where your truck is empty now'],['↔️','<b>DH-O</b> — max empty miles to the pickup. Nobody pays for them!'],['🚚','<b>Equipment</b> — must match your trailer']],cta:'Next',next:'row',dir:'up'},
 row:{t:'.lbc,tr[data-row]',title:'Read a load in 5 seconds',li:[['💲','<b>$/mi</b> — pay per mile. Aim for $2.00 or more'],['🟢','<b>CS</b> — broker credit score: 90+ pays on time, under 80 is risky'],['📅','<b>DTP</b> — days until you get paid']],cta:'Tap a load'},
 detail:{t:'[data-lbcall]',title:'Before you call',li:[['💬','Read the <b>comments</b> — appointment, tarps, special rules'],['🟢','Check the <b>credit score</b> — a weak payer can cost you the whole load'],['🚚','Make sure your <b>truck can haul it</b> — equipment and weight']],cta:'Call the broker'},
 c_open:{t:'[data-o="hi"]',title:'Start the call like a pro',p:['Brokers get dozens of calls. First ask if the load is still available — then they ask where your truck is.'],cta:'Ask now'},
 c_ask:{t:'[data-o="rate"]',title:'Now ask about the money',p:['The broker told you pickup, delivery and weight. Check that they fit your truck — then ask what they pay.'],cta:'Ask the rate'},
 c_rate:{t:'[data-o="up10"]',tag:'WHY THIS BUTTON?',title:'Ask for more — brokers expect it',p:['Brokers post a lower price and leave room to go up. Asking +10% politely is normal — the worst answer is “no”, and you can still book at their price.'],cta:'Try +10%'},
 c_final:{t:'[data-o="acc"]',title:'This is the final offer',p:['The broker will not go higher. Book it if the rate per mile works for you — or pass. There are always other loads.'],cta:'Got it'},
 c_booked:{t:'[data-o="rc"]',title:'Booked! Now the paperwork',p:['The rate confirmation (rate con) is the contract for this load: rate, pickup number, times and rules. Always read it before you sign.'],cta:'Open it'},
 rc:{t:'[data-d="signrc"]',title:'Read before you sign',li:[['💲','The <b>rate</b> is exactly what you agreed'],['📦','<b>Pickup number</b>, address and times'],['⏱️','<b>Detention, TONU and late fees</b> — your money if something goes wrong']],cta:'Sign it'},
 bol:{t:'[data-chk="pal"],[data-d="signbol"]',title:'Check the BOL before the driver signs',p:['The BOL (bill of lading) is the receipt for the freight. Pallets and weight must match the rate con — if they do not, never let the driver sign.'],cta:'Got it'},
 drive:{icon:'🛣️',title:'On the road',li:[['⏱️','<b>11 hours</b> of driving, then a <b>10-hour</b> break'],['☕','A <b>30-minute</b> break after 8 hours of driving'],['🚚','Empty (deadhead) miles are not paid — keep them short']],cta:'Got it'},
 pod:{t:'[data-d="sendpod"]',title:'Proof of delivery = your money',p:['The BOL signed at delivery is the POD. Send it to the broker right away — no POD, no payment.'],cta:'Send it'},
 done:{icon:'🎉',title:'Your first load is done!',p:['You found a load, negotiated, checked the paperwork and got paid. That is the whole job of a dispatcher.','Tip: open the Dispatcher cheat sheet any time to review the terms.'],cta:'Next load',skip:0},
 p_welcome:{icon:'⭐',title:'Welcome to PRO — I stay with you',p:['Now it gets real: problems happen on the road. Whenever something goes wrong, tap “Why did this happen?” or the yellow ? and I explain:'],li:[['❓','<b>Why</b> it happened'],['🛠️','<b>What a pro dispatcher does</b> now'],['⚖️','<b>The US rule</b> behind it']],cta:"Let's go",skip:0},
 p_offer:{t:'[data-o="offer"]',icon:'💬',tag:'MAKE THE OFFER',title:'What happens when you make an offer?',li:[['1️⃣','Pick your price with the buttons above, or type it'],['📊','Check <b>Lane avg</b> — offer at it or a bit above'],['🔁','Too high: the broker counters or says no. Too low: you lose money']],cta:'Next',next:'p_pass',skip:0,dir:'down'},
 p_pass:{t:'[data-o="pass"]',icon:'✋',tag:'PASS ON THIS LOAD',title:'Why would a dispatcher pass?',p:['Pros say no to most loads they call. Pass when:'],li:[['📉','the rate stays under the lane average'],['🛣️','too many empty (deadhead) miles'],['🔴','broker credit under 80 or slow pay'],['🚫','your truck or driver can’t do it legally']],cta:'Got it',skip:0,dir:'down'}
};
const WHY={
 'Before you book: check the broker':['Fake brokers copy the names and MC numbers of real brokers to steal freight or get trucking for free.','Look up the MC on FMCSA SAFER: active broker authority and bond. Call the phone number listed there — not the one in the email.','Every broker needs FMCSA broker authority and a $75,000 bond (BMC-84) or trust (BMC-85).'],
 'Broker email':['A broker cannot send a rate con to a carrier that is not set up in its system yet.','Keep a ready carrier packet: MC authority, W-9, insurance certificate with the broker as certificate holder, signed agreement (+ NOA if you factor).','Federal minimum auto liability for general freight trucks over 10,001 lb is $750,000. Most brokers ask for $1,000,000.'],
 'Load cancelled at the shipper':['The shipper had no freight ready, so the load was cancelled after your truck arrived.','Ask the broker for TONU (Truck Ordered, Not Used) pay right away, with proof of arrival, and get it confirmed in writing.','TONU is paid only if it is in the rate con and you ask for it.'],
 "Pre-trip on the shipper's trailer":["In power only, the trailer is not yours — but a defect found at a roadside inspection counts against your carrier.",'Inspect before hooking: tires, lights, brakes and the annual inspection sticker. Damage? Write it on the interchange report and ask for another trailer.','Every trailer needs a valid annual inspection. The carrier pulling it is responsible.'],
 'Reefer check':['The shipper’s BOL and the rate con do not agree on temperature or mode. If the food spoils, the carrier pays the claim.','Before leaving: confirm the setpoint with the broker and shipper, use continuous mode and write the pulp temperature on the BOL.','The FDA Sanitary Transportation rule (FSMA) requires food to stay at the temperature the shipper specifies.'],
 'Load securement':['Freight that is not tied down well can shift or fall — one of the most common roadside violations.','Count the tie-downs and check their working load limits before the truck leaves the shipper.','The working load limits of all tie-downs together must be at least 50% of the cargo weight.'],
 'Height check':['Tall machines on a step deck or flatbed can hit bridges and may need permits.','Add the cargo height to the deck height before you book. Over the state limit = order oversize permits and plan the route.','Most states allow 13′6″ height. Federal width limit is 8′6″ (102 in).'],
 'CAT scale after loading':['The shipper loaded more weight than the truck can legally carry.','Scale right after loading. If it is over: go back, the shipper reworks the load, new BOL and scale ticket, tell the broker.','Interstate limits: 80,000 lb gross, 20,000 lb on a single axle, 34,000 lb on a tandem.'],
 'Breakdown':['Tires, brakes and engines fail — it happens to every fleet.','Driver safe first. Then call the broker right away with a new ETA and ask to move the appointment.','Never pressure a driver to break hours-of-service rules to make up time — that is illegal coercion.'],
 'Weather delay':['Storms close interstates. No dispatcher controls the weather.','Tell the broker early, get the new appointment in writing and never push the driver through closed roads.','Never pressure a driver to drive unsafely — that is illegal coercion.'],
 'Lumper at the receiver':['Many warehouses use a paid unloading crew (lumper) instead of their own workers.','Get the broker’s approval and a payment code first, keep the receipt and add it to the invoice.','Lumpers are reimbursed only with prior approval and a receipt.'],
 'How does the carrier get paid?':['Brokers usually pay weeks after delivery, but the truck needs fuel money now.','Standard terms for strong brokers; quick pay or factoring when cash is tight.','Non-recourse factoring moves the risk of non-payment to the factoring company.'],
 'Driver is waiting':['Shippers often load late, and the truck loses hours it could be driving.','Email the broker the check-in time right away and ask for detention after the free time.','Detention is paid by the rate con rules — here $50/hour after 2 free hours.'],
 'Short pallets on the BOL':['The shipper wrote fewer pallets on the BOL than the rate con says.','Do not sign — call the shipper and the broker and get the BOL fixed.','If the driver signs a short BOL, the carrier can be charged for the missing pallets.']
};
const whyKey=h=>{const m=/<h2>([^<]*)<\/h2>/.exec(h||'');if(!m)return null;const k=m[1].replace(/^[^A-Za-z]+/,'').trim();return WHY[k]?k:null};
const whyBtn=h=>{const k=whyKey(h);return k?`<button class="whyb" data-why="${esc(k)}">❓ Why did this happen?</button>`:''};
function whyCard(k){const w=WHY[k];if(!w)return;coachDef({icon:'❓',tag:'WHY DID THIS HAPPEN?',title:k,li:[['❓','<b class="cx-lb">Why</b><div>'+w[0]+'</div>'],['🛠️','<b class="cx-lb">Pro move</b><div>'+w[1]+'</div>'],['⚖️','<b class="cx-lb">US rule</b><div>'+w[2]+'</div>']],cta:'Got it',skip:0})}
function coachClose(){const o=$('#cx');if(o)o.remove();removeEventListener('resize',coachClose)}
function coachShow(id){const d=TUS[id];if(!d)return false;if(d.t&&!coachTarget(d.t))return false;TU.seen[id]=1;tuSave();coachDef(d,id);return true}
function coachTarget(sel){return [...document.querySelectorAll(sel)].find(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0})||null}
function coachDef(d,id){coachClose();const el=d.t?coachTarget(d.t):null;if(el)el.scrollIntoView({block:d.dir==='up'?'start':'center',behavior:'auto'});
 setTimeout(()=>{const o=document.createElement('div');o.id='cx';o.setAttribute('role','dialog');o.setAttribute('aria-label',d.title);
  const r=el?el.getBoundingClientRect():null,pad=6,ix=id?TUORD.indexOf(id):-1;
  const card=`<div class="cx-card"><div class="cx-h"><div class="cx-av">${d.icon||'🎧'}</div><div class="cx-who"><b>Ray · your mentor</b></div>${ix>=0&&TU.on?`<span class="cx-st">${ix+1} / ${TUORD.length}</span>`:''}</div>
   ${d.tag?`<span class="cx-tag">${d.tag}</span>`:''}<div class="cx-t">${d.title}</div>${(d.p||[]).map(x=>`<p class="cx-p">${x}</p>`).join('')}
   ${d.li?`<ul class="cx-li">${d.li.map(([i,x])=>`<li><span class="cx-i">${i}</span>${x}</li>`).join('')}</ul>`:''}
   <div class="cx-b"><button class="cx-go">${d.cta||'Got it'} ›</button>${d.alt?`<button class="cx-alt">${d.alt}</button>`:''}${d.skip===0||!TU.on?'':'<button class="cx-sk">Skip tutorial</button>'}</div></div>`;
  o.innerHTML=(r?`<div class="cx-hole" style="left:${r.left-pad}px;top:${r.top-pad}px;width:${r.width+2*pad}px;height:${r.height+2*pad}px"></div><div class="cx-tap" style="left:${r.left+r.width*.78}px;top:${r.top+r.height*.5}px">👆</div>`:'<div class="cx-dim"></div>')+card;
  document.body.appendChild(o);const c=o.querySelector('.cx-card');
  const pos=()=>{if(r){const up=d.dir?d.dir==='up':r.top+r.height/2<innerHeight/2;c.classList.toggle('up',up);c.classList.toggle('down',!up);
   if(up)c.style.top=Math.max(8,Math.min(innerHeight-c.offsetHeight-8,r.bottom+20))+'px';else{c.style.top=Math.max(8,Math.min(innerHeight-c.offsetHeight-8,r.top+r.height*.5+46-c.offsetHeight))+'px';const tp=o.querySelector('.cx-tap');if(tp)tp.style.display='none'}
   c.style.setProperty('--ax',Math.max(20,Math.min(innerWidth-50,r.left+r.width/2-23))+'px')}
  else c.style.top=Math.max(12,(innerHeight-c.offsetHeight)/2)+'px'};pos();setTimeout(pos,90);setTimeout(pos,400);
  const done=()=>{coachClose();if(el){el.classList.add('cx-pulse');setTimeout(()=>el.classList.remove('cx-pulse'),4500)}};
  o.addEventListener('click',e=>{e.stopPropagation();
   if(e.target.closest('.cx-sk')){TU.on=false;tuSave();coachClose();return}
   if(e.target.closest('.cx-alt')){if(id==='ask'){TU.on=false;tuSave()}coachClose();return}
   if(e.target.closest('.cx-go')){if(id==='ask'){TU.on=true;TU.seen={p_welcome:TU.seen.p_welcome,p_offer:TU.seen.p_offer,p_pass:TU.seen.p_pass};tuSave();coachClose();tutRun('home');return}
    if(id==='p_welcome'){coachClose();tutRun('home');return}
    if(id==='done'){TU.on=false;tuSave()}
    if(d.next&&coachShow(d.next))return;coachClose();if(el)el.click();return}
   if(r&&!e.target.closest('.cx-card')){const x=e.clientX,y=e.clientY;if(x>=r.left-pad&&x<=r.right+pad&&y>=r.top-pad&&y<=r.bottom+pad){if(d.next&&coachShow(d.next))return;coachClose();el.click()}}},true);
  addEventListener('resize',coachClose)},el?260:0)}
function tutHook(w){RAYW=w;setTimeout(()=>tutRun(w),RM?60:450)}
function tutRun(w){if(w==='home'&&($('#trMenu')||$('#intro')||$('#exitAsk'))){setTimeout(()=>tutRun(w),900);return}if($('#cx')||$('#trMenu')||$('#pro')||$('#intro')||$('#exitAsk'))return;
 const T=id=>!TU.seen[id]&&coachShow(id);
 if(w==='home'){if(FULL&&!TU.seen.p_welcome){TU.seen.p_welcome=1;tuSave();return coachDef(TUS.p_welcome,'p_welcome')}
  if(!TU.asked){TU.asked=1;tuSave();if(!TU.on)return coachDef(TUS.ask,'ask')}
  if(TU.on)T('home');return}
 if(w==='call'&&CALL&&CALL.pro&&CALL.step==='p_rate'){if(!TU.seen.p_offer)coachShow('p_offer');return}
 if(!TU.on)return;
 if(w==='lb'){if(LB.sel==null){if(!TU.seen.board)T('board');else T('row')}else T('detail');return}
 if(w==='call'&&CALL&&!CALL.pro){T({open:'c_open',ask:'c_ask',rate:'c_rate',final:'c_final',booked:'c_booked'}[CALL.step]);return}
 if(w==='rc'||w==='drive'||w==='done')return T(w);
 if(w==='bol:check')return T('bol');if(w==='bol:pod')return T('pod')}
function helpFab(){const k=whyKey($('#sheet')?$('#sheet').innerHTML:'');if(k)return whyCard(k);
 if(CALL&&CALL.pro&&CALL.step==='p_rate')return coachDef(TUS.p_offer,'p_offer');openGL()}
