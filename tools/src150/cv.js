/* ===== 1.5.0: Your Custom Version + Special request (requests go by email to office@panonia-games.com) ===== */
const CV_MAIL='office@panonia-games.com',CV_REVIEW='PD7RVW',CVI={own:{id:'pd_custom',price:'$39.99'},seat:{id:'pd_seat',price:'$9.99'}};
const CVPR={};
const cvLS=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}};
let CVR=cvLS('pd-cv-req'),CVP=cvLS('pd-cv-pack'),CVT=cvLS('pd-cv-team'),CVF=null,CVJ=null,CVMODE='cv';
const CV_WHO=[['st','🎓 My students'],['tm','🏢 My team'],['me','🙋 Just me']];
const CV_PR=['Fashion','Home','Beauty','Electronics','Pets','Sports','Kids','Kitchen'];
const CV_BUY=[['CN','🇨🇳 China'],['TR','🇹🇷 Turkey'],['EU','🇪🇺 Europe'],['US','🇺🇸 USA'],['IN','🇮🇳 India'],['VN','🇻🇳 Vietnam']];
const CV_SELL=[['US','🇺🇸 USA'],['UK','🇬🇧 UK'],['EU','🇪🇺 EU'],['AU','🇦🇺 Australia'],['AE','🇦🇪 UAE']];
const CV_SP=['New country','New products','Game idea','For my school','Business','Other'];
const CV_L={
 prod:['🔎','Finding products','Check demand, size and weight before you order.','Brand copies, medicines or anything with a famous logo.','A good product is half of your profit.'],
 sup:['🤝','Supplier talk','Ask for a sample, a written quote and the delivery date.','Paying 100% before production to a new supplier.','Clear terms protect your money.'],
 ship:['🚢','Shipping & customs','Know the HTS code, the duty and who pays for shipping (Incoterms).','Hiding the real value or origin of your goods.','No surprises at customs.'],
 price:['💰','Pricing & profit','Add product, shipping, duty, fees and ads – then add your profit.','Selling below your full cost just to win a sale.','Profit is what is left after every cost.'],
 ads:['📣','Ads & marketing','Show the real product and the real price.','Fake reviews or promises like “get rich fast”.','Honest ads bring trust and repeat buyers.'],
 rules:['📋','Store rules','Follow the marketplace rules, returns and product labels.','Selling restricted products without approval.','Your store stays open and safe.']};
const cvH=(str,seed)=>{let h=seed>>>0;for(let i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619)>>>0}return h>>>0};
const cvB32=n=>{const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';let o='';for(let i=0;i<6;i++){o+=A[n%32];n=Math.floor(n/32)}return o};
const cvCodeFor=(id,co)=>{const k=String(id)+'|'+String(co).toLowerCase().trim()+'|PANONIA-PD-5521';return cvB32((cvH(k,2166136261)^(cvH(k,40503)<<7))>>>0)};
const cvB64e=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const cvB64d=t=>JSON.parse(decodeURIComponent(escape(atob(t.replace(/-/g,'+').replace(/_/g,'/')))));
function cvTeamCode(){const p=CVP;if(!p)return'';const b=cvB64e({c:p.co,s:p.sell,b:p.buy,t:p.topics});return 'PDT-'+b+'-'+cvB32(cvH(b,977))}
function cvTeamParse(t){t=String(t||'').replace(/\s/g,'');const m=t.match(/^PDT-([A-Za-z0-9_-]+)-([A-Z2-9]{6})$/i);if(!m||cvB32(cvH(m[1],977))!==m[2].toUpperCase())return null;
 try{const d=cvB64d(m[1]);return{co:String(d.c||'').slice(0,30),sell:(d.s||[]).filter(x=>CV_SELL.some(y=>y[0]===x)),buy:(d.b||[]).filter(x=>CV_BUY.some(y=>y[0]===x)),topics:(d.t||[]).filter(x=>CV_L[x])}}catch(e){return null}}
const cvQ=s=>document.querySelector(s);
const cvPrice=k=>CVPR[CVI[k].id]||CVI[k].price;
function cvShow(h){let el=cvQ('#cv');if(!el){el=document.createElement('div');el.id='cv';document.body.appendChild(el)}
 try{el.dir=['ar','ur'].includes(LANG)?'rtl':'ltr'}catch(e){}
 el.innerHTML=`<div class="cv-bd" data-cvx="1"></div><div class="cv-sh">${h}</div>`;el.style.display='flex';const s=el.querySelector('.cv-sh');if(s)s.scrollTop=0;
 try{const D=TXD[LANG];if(D)el.querySelectorAll('[placeholder]').forEach(i=>{const t=D[i.placeholder];if(t)i.placeholder=t})}catch(e){}}
function cvClose(){const el=cvQ('#cv');if(el)el.style.display='none'}
const cvHd=t=>`<div class="cv-hd"><h2>${t}</h2><button class="cv-x" data-cvx="1" aria-label="Close">✕</button></div>`;
const cvChips=(list,sel,attr)=>`<div class="cv-ch">${list.map(x=>{const k=Array.isArray(x)?x[0]:x,n=Array.isArray(x)?x[1]:x;return `<button data-${attr}="${esc(k)}" class="${sel.includes(k)?'on':''}">${esc(n)}</button>`}).join('')}</div>`;
/* ---- shop banner ---- */
function cvBan(){const ph=(typeof PWCP!=='undefined'&&PWCP.office)||'';
 if(CVP)return `<div class="cv-ban mine" data-cvmine="1" style="background-image:url(${ph})"><div class="cv-bt"><div class="cv-bk"><span>🏢</span> <span>Your custom version</span></div><h3 class="cv-co">${esc(CVP.co)}</h3></div><span class="cv-go"><span>Open</span> ›</span></div>`;
 if(CVT)return `<div class="cv-ban mine" data-cvcourse="1" style="background-image:url(${ph})"><div class="cv-bt"><div class="cv-bk"><span>👥</span> <span>Your team</span></div><h3 class="cv-co">${esc(CVT.co)}</h3></div><span class="cv-go"><span>Open</span> ›</span></div>`;
 return `<div class="cv-ban" data-cvopen="1" style="background-image:url(${ph})"><span class="cv-new">NEW</span><div class="cv-bt"><h3>Your Custom Version</h3><p>Your brand, your products & routes + training for your students or team. Send your idea free – pay when it's ready.</p></div><span class="cv-go"><span>Tell us</span> ›</span></div>
 <div class="cv-links"><button data-cvsp="1">✨ <span>Special request</span></button><button data-cvcode="1">🔑 <span>I have a code</span></button></div>`}
/* ---- forms ---- */
function cvForm(){CVMODE='cv';CVF=CVF||{co:'',who:'st',pr:[],buy:['CN'],sell:['US'],topics:['prod','sup'],n:10,email:'',more:'',err:''};const f=CVF;
 cvShow(`${cvHd('Your Custom Version')}${cvTabs()}<p class="cv-sub">Tell us about your business. Sending is free – you pay only when your version is ready.</p>
 <label class="cv-lb">Company, school or course name</label><input type="text" id="cvCo" maxlength="30" placeholder="e.g. Bright Path Academy" value="${esc(f.co)}">
 <label class="cv-lb">Who is it for?</label>${cvChips(CV_WHO,[f.who],'cvwho')}
 <label class="cv-lb">Your products</label>${cvChips(CV_PR,f.pr,'cvpr')}
 <label class="cv-lb">Where do you buy?</label>${cvChips(CV_BUY,f.buy,'cvbuy')}
 <label class="cv-lb">Where do you sell?</label>${cvChips(CV_SELL,f.sell,'cvsell')}
 <label class="cv-lb">What should they learn first?</label>${cvChips(Object.keys(CV_L).map(k=>[k,CV_L[k][1]]),f.topics,'cvtop')}
 ${f.who==='me'?'':`<label class="cv-lb">How many people?</label><div class="cv-seat"><div class="cv-n"><button data-cvn="-1">−</button><b>${f.n}</b><button data-cvn="1">+</button></div><span><span>each on own phone</span> · <span class="cv-p">${cvPrice('seat')}</span> <span>per person</span></span></div>`}
 <label class="cv-lb">Anything else? (optional)</label><textarea id="cvMore" maxlength="400" placeholder="Your idea, your logo, your rules…">${esc(f.more)}</textarea>
 <label class="cv-lb">Your email</label><input type="email" id="cvEm" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">
 ${f.err?`<div class="cv-err">${esc(f.err)}</div>`:''}
 <button class="cv-y" data-cvsend="1">✉️ <span>Send request – free</span></button>
 <p class="cv-dis"><span>Goes to</span> ${CV_MAIL} · <span>Game money only · Not legal, tax or financial advice</span></p>`)}
function cvTabs(){return `<div class="cv-tabs"><button data-cvtab="cv" class="${CVMODE==='cv'?'on':''}">⭐ <span>Custom version</span></button><button data-cvtab="sp" class="${CVMODE==='sp'?'on':''}">✨ <span>Special request</span></button></div>`}
let CVS={nm:'',ab:[],msg:'',email:'',err:''};
function cvSpForm(){CVMODE='sp';const f=CVS;
 cvShow(`${cvHd('Special request')}${cvTabs()}<p class="cv-sub">Want something else? Write us anything – a new country, new products, an idea for the game or a version for your school.</p>
 <label class="cv-lb">Your name</label><input type="text" id="cvSn" maxlength="40" placeholder="First and last name" value="${esc(f.nm)}">
 <label class="cv-lb">What is it about?</label>${cvChips(CV_SP,f.ab,'cvab')}
 <label class="cv-lb">Your message</label><textarea id="cvSm" maxlength="1500" style="height:130px" placeholder="Tell us what you would like…">${esc(f.msg)}</textarea>
 <label class="cv-lb">Your email</label><input type="email" id="cvSe" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">
 ${f.err?`<div class="cv-err">${esc(f.err)}</div>`:''}
 <button class="cv-y" data-cvspsend="1">✉️ <span>Send – free</span></button>
 <p class="cv-dis"><span>Goes to</span> ${CV_MAIL} · <span>We reply within 24 h</span></p>`)}
function cvGrab(){const g=id=>{const e=cvQ(id);return e?e.value.trim():null};
 if(CVMODE==='cv'&&CVF){const f=CVF;let v;if((v=g('#cvCo'))!==null)f.co=v;if((v=g('#cvMore'))!==null)f.more=v;if((v=g('#cvEm'))!==null)f.email=v}
 if(CVMODE==='sp'){const f=CVS;let v;if((v=g('#cvSn'))!==null)f.nm=v;if((v=g('#cvSm'))!==null)f.msg=v;if((v=g('#cvSe'))!==null)f.email=v}}
const cvMailOk=e=>/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e);
const cvId=()=>'PD-'+(10000+Math.floor(Math.random()*90000));
const cvN=(list,k)=>{const x=list.find(y=>y[0]===k);return x?x[1].replace(/^\S+\s/,''):k};
function cvSend(){cvGrab();const f=CVF;f.err='';
 if(f.co.length<2)f.err='Please enter your company, school or course name.';else if(!f.sell.length)f.err='Pick at least 1 country where you sell.';else if(!f.topics.length)f.err='Pick at least 1 thing to learn.';else if(!cvMailOk(f.email))f.err='Please enter a valid email.';
 if(f.err)return cvForm();
 CVR=Object.assign({},f,{id:cvId(),t:Date.now(),kind:'cv'});delete CVR.err;cvLS('pd-cv-req',CVR);cvMail();cvSent()}
function cvSpSend(){cvGrab();const f=CVS;f.err='';
 if(f.nm.length<2)f.err='Please enter your name.';else if(f.msg.length<5)f.err='Please write your message.';else if(!cvMailOk(f.email))f.err='Please enter a valid email.';
 if(f.err)return cvSpForm();
 CVR=Object.assign({},CVR&&CVR.kind==='cv'?CVR:{},{sp:{id:cvId(),nm:f.nm,ab:f.ab.slice(),msg:f.msg,email:f.email}});cvLS('pd-cv-req',CVR);cvMail(true);cvSent(true)}
function cvBody(sp){if(sp){const s=CVR.sp;return['Special request '+s.id,'','Name: '+s.nm,'About: '+(s.ab.join(', ')||'-'),'','Message:',s.msg,'','Reply to: '+s.email,'','(Sent from Panonia Dropshipping)'].join('\n')}
 const r=CVR;return['Custom Version request '+r.id,'','Name: '+r.co,'For: '+cvN(CV_WHO,r.who)+(r.who==='me'?'':' – '+r.n+' people'),'Products: '+(r.pr.join(', ')||'-'),'Buys from: '+(r.buy.map(k=>cvN(CV_BUY,k)).join(', ')||'-'),'Sells in: '+r.sell.map(k=>cvN(CV_SELL,k)).join(', '),'Learn first: '+r.topics.map(k=>CV_L[k][1]).join(', '),'Anything else: '+(r.more||'-'),'Reply to: '+r.email,'','Personal code (for us): '+cvCodeFor(r.id,r.co),'(Sent from Panonia Dropshipping. Price '+CVI.own.price+' one-time + '+CVI.seat.price+' per person, paid only after they see the version.)'].join('\n')}
function cvMail(sp){const id=sp?CVR.sp.id:CVR.id,sub=sp?'Special request '+id+' – '+CVR.sp.nm:'Custom Version request '+id+' – '+CVR.co;
 const u='mailto:'+CV_MAIL+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(cvBody(sp));
 try{const a=document.createElement('a');a.href=u;a.target='_system';document.body.appendChild(a);a.click();a.remove()}catch(e){try{location.href=u}catch(x){}}}
async function cvCopy(sp){const m=cvQ('#cvMsg');try{await navigator.clipboard.writeText('To: '+CV_MAIL+'\n'+cvBody(sp));if(m)m.innerHTML=`<span>Copied. Paste it into an email to</span> ${CV_MAIL}`}catch(e){if(m)m.innerHTML=`<span>Please email us at</span> ${CV_MAIL}`}}
function cvSent(sp){const ph=(typeof PWCP!=='undefined'&&PWCP.port)||'';const id=sp?CVR.sp.id:CVR.id;
 cvShow(`<div class="cv-hero" style="background-image:url(${ph})"><button class="cv-x" data-cvx="1" aria-label="Close">✕</button></div><div class="cv-ok"><div>✓</div><h2>Request sent!</h2><p>Nothing to pay now</p><p class="cv-id">#${esc(id)}</p></div>
 <div class="cv-st"><i>1</i><div><b>Your email app opened</b><span>Press Send to reach us</span></div></div>
 <div class="cv-st"><i>2</i><div><b>We reply within 24 h</b><span>We confirm details by email</span></div></div>
 ${sp?'':`<div class="cv-st"><i>3</i><div><b>Ready in 3–5 days</b><span>You get your code${CVR.who==='me'?'':' + a team code'}</span></div></div>
 <div class="cv-st"><i>4</i><div><b>See it first, then pay</b><span>Enter the code, preview, unlock</span></div></div>
 <div class="cv-pr"><div class="cv-r"><span>🏷️ <span>Custom version</span></span><b>${cvPrice('own')} <span>one-time</span></b></div>${CVR.who==='me'?'':`<div class="cv-r"><span>👥 <span>Each person on your team</span></span><b>${cvPrice('seat')} <span>one-time</span></b></div>`}<small>Paid in the app (App Store / Google Play). No subscription.</small></div>`}
 <div class="cv-2"><button data-cvre="${sp?2:1}">✉️ <span>Open email again</span></button><button data-cvcopy="${sp?2:1}">📋 <span>Copy request</span></button></div>
 <p class="cv-dis" id="cvMsg"><span>No email app? Copy the request and send it to</span> ${CV_MAIL}</p>
 <button class="cv-y" data-cvx="1">Back to game</button><p class="cv-dis">A learning game. Game money only. No income guaranteed.</p>`)}
/* ---- codes ---- */
function cvCodeScr(err){cvShow(`${cvHd('Enter your code')}<p class="cv-sub">Your custom version code or your team code.</p>
 <textarea id="cvIn" autocapitalize="characters" autocorrect="off" spellcheck="false" class="cv-code" placeholder="ABC123"></textarea>
 ${err?`<div class="cv-err">${esc(err)}</div>`:''}<button class="cv-y" data-cvgo="1">Continue</button>
 <p class="cv-dis">Your code comes by email after we prepare your version. Team codes come from your company or school.</p>`)}
function cvGo(){const raw=(cvQ('#cvIn').value||'').trim(),c=raw.toUpperCase().replace(/\s/g,'');const tm=cvTeamParse(raw);if(tm){CVJ=tm;return cvJoin()}
 if(c===CV_REVIEW){CVR={co:'Review Academy',who:'st',pr:['Home','Beauty'],buy:['CN'],sell:['US','UK'],topics:['prod','sup','price'],n:5,more:'',email:'review@example.com',id:'PD-REVIEW',kind:'cv'};cvLS('pd-cv-req',CVR);return cvPreview()}
 if(CVR&&CVR.id&&c===cvCodeFor(CVR.id,CVR.co))return cvPreview();
 cvCodeScr(CVR&&CVR.id?'This code was not found. Check the email we sent you.':'Send your request first – your code works on the phone that sent it.')}
const cvPacks=r=>{const k=['l2','l3','l4','all','l5'];if(r.sell.includes('US'))k.push('usa');if(r.buy.includes('CN'))k.push('cn');if(r.sell.includes('UK'))k.push('uk');if(r.sell.includes('AU'))k.push('au');if(r.sell.includes('AE'))k.push('ae');return k};
function cvPreview(){const r=CVR;const ph=(typeof PWCP!=='undefined'&&PWCP.office)||'';
 cvShow(`${cvHd('Your version is ready')}<div class="cv-ban mine big" style="background-image:url(${ph})"><div class="cv-bt"><div class="cv-bk"><span>🏢</span> <span>Custom version</span></div><h3 class="cv-co">${esc(r.co)}</h3></div></div>
 <div class="cv-card"><div class="cv-li"><span>For</span><b>${esc(cvN(CV_WHO,r.who))}</b></div>
 ${r.pr.length?`<div class="cv-li"><span>Your products</span><b>${esc(r.pr.join(', '))}</b></div>`:''}
 <div class="cv-li"><span>Buy from</span><b>${esc(r.buy.map(k=>cvN(CV_BUY,k)).join(', ')||'–')}</b></div>
 <div class="cv-li"><span>Sell in</span><b>${esc(r.sell.map(k=>cvN(CV_SELL,k)).join(', '))}</b></div></div>
 <div class="cv-card gold"><h4>What you get</h4><div class="cv-ul"><div>✓ <span>Your name in the game</span></div><div>✓ <span>Nina's lessons for your topics</span></div><div>✓ <span>Full game: all levels + every Pro country</span></div>${r.who==='me'?'':`<div>✓ <span>A team code for your people</span> (${cvPrice('seat')} <span>each</span>)</div>`}</div></div>
 <button class="cv-y" data-cvunlock="1">🔓 <span>Unlock for</span> ${cvPrice('own')}</button><p class="cv-dis" id="cvMsg">One-time purchase. No subscription.</p>`)}
function cvJoin(){const r=CVJ;const ph=(typeof PWCP!=='undefined'&&PWCP.office)||'';
 cvShow(`${cvHd('Join your team')}<p class="cv-sub">Your company or school sent you a team code.</p><div class="cv-ban mine big" style="background-image:url(${ph})"><div class="cv-bt"><div class="cv-bk"><span>👥</span> <span>Team</span></div><h3 class="cv-co">${esc(r.co)}</h3></div></div>
 <div class="cv-card gold"><div class="cv-ul"><div>✓ <span>Lessons chosen by your team</span></div><div>✓ <span>All levels</span></div>${cvPacks(r).filter(k=>['usa','cn','uk','au','ae'].includes(k)).map(k=>`<div>✓ ${esc((LVL[k]||{}).name||k)}</div>`).join('')}</div></div>
 <button class="cv-y" data-cvseat="1"><span>Join the team –</span> ${cvPrice('seat')}</button><p class="cv-dis" id="cvMsg">One-time purchase per person. No subscription.</p>`)}
async function cvPay(kind,done){const m=cvQ('#cvMsg');const id=CVI[kind].id;
 if(typeof BXNP==='undefined'||!BXNP){if(m)m.textContent='Test version – no payment.';return setTimeout(done,600)}
 if(m)m.textContent='Opening the store…';try{await BXNP.purchaseProduct({productIdentifier:id,productType:'inapp',quantity:1});done()}catch(e){if(m)m.textContent='Purchase not completed.'}}
function cvGrantAll(keys){keys.forEach(k=>{try{if(LVL[k])grant(k,true)}catch(e){}});try{if(S&&!titleOn())render()}catch(e){}}
function cvApply(){const r=CVR;CVP={id:r.id,co:r.co,who:r.who,pr:r.pr,buy:r.buy,sell:r.sell,topics:r.topics,n:r.n};cvLS('pd-cv-pack',CVP);
 cvGrantAll(Object.keys(LVL).filter(k=>k!=='usaup'));cvPill();cvMine(true)}
function cvSeatApply(){CVT=Object.assign({},CVJ);cvLS('pd-cv-team',CVT);cvGrantAll(cvPacks(CVT));cvPill();cvCourse()}
/* ---- owner + team screens ---- */
function cvMine(fresh){const p=CVP;if(!p)return cvForm();const code=cvTeamCode();
 cvShow(`${cvHd(fresh?'🎉 Unlocked!':'Your custom version')}<div class="cv-ban mine big" style="background-image:url(${(typeof PWCP!=='undefined'&&PWCP.office)||''})"><div class="cv-bt"><div class="cv-bk"><span>🏢</span> <span>Custom version</span></div><h3 class="cv-co">${esc(p.co)}</h3></div></div>
 <button class="cv-y" data-cvcourse="1">📚 <span>Open your lessons</span></button>
 ${p.who==='me'?'':`<div class="cv-card"><h4>Team code</h4><p>Send this code to your people. Each person enters it in Shop → I have a code.</p><div class="cv-tc">${esc(code)}</div>
 <div class="cv-2"><button data-cvtcopy="1">📋 <span>Copy</span></button><button data-cvtshare="1">📤 <span>Share</span></button></div><p class="cv-dis" id="cvMsg"><span>Each person pays</span> ${cvPrice('seat')} <span>one-time</span></p></div>`}
 <button class="cv-y alt" data-cvx="1">Back to game</button>`)}
function cvCourse(){const t=CVP||CVT;if(!t)return;
 cvShow(`${cvHd('Your lessons')}<div class="cv-bk2"><span>🏢</span> <b class="cv-co">${esc(t.co)}</b></div><p class="cv-sub">Nina's advice for the topics your team chose.</p>
 ${t.topics.map(k=>{const L=CV_L[k];return `<div class="cv-les"><h4>${L[0]} ${esc(L[1])}</h4><div class="cv-do"><b>✅ What to do</b><span>${esc(L[2])}</span></div><div class="cv-no"><b>⛔ Not allowed or risky</b><span>${esc(L[3])}</span></div><div class="cv-why"><b>⭐ Why it helps you</b><span>${esc(L[4])}</span></div></div>`}).join('')}
 <p class="cv-dis">Simplified rules. Game money only · Not legal, tax or financial advice.</p><button class="cv-y" data-cvx="1">▶ <span>Play</span></button>`)}
async function cvShareCode(){const c=cvTeamCode(),m=cvQ('#cvMsg');const txt='Join '+CVP.co+' in Panonia Dropshipping 🎮\nShop → I have a code:\n'+c;
 try{if(typeof CAP!=='undefined'&&CAP){const SH=CAP.Plugins.Share||CAP.registerPlugin('Share');await SH.share({title:'Panonia Dropshipping',text:txt,dialogTitle:'Share team code'});return}
  if(navigator.share){await navigator.share({text:txt});return}}catch(e){}
 try{await navigator.clipboard.writeText(txt);if(m)m.textContent='Copied.'}catch(e){}}
function cvPill(){const box=cvQ('#mapBox');if(!box)return;let b=cvQ('#cvPill');const t=CVP||CVT;if(!t){if(b)b.remove();return}
 if(!b){b=document.createElement('button');b.id='cvPill';box.appendChild(b)}b.setAttribute(CVP?'data-cvmine':'data-cvcourse','1');b.innerHTML=`<span>${CVP?'🏢':'👥'}</span> <span class="cv-co">${esc(t.co)}</span>`}
/* ---- events ---- */
document.addEventListener('click',e=>{const el=e.target.closest('[data-cvx],[data-cvopen],[data-cvsp],[data-cvcode],[data-cvmine],[data-cvcourse],[data-cvtab],[data-cvwho],[data-cvpr],[data-cvbuy],[data-cvsell],[data-cvtop],[data-cvn],[data-cvab],[data-cvsend],[data-cvspsend],[data-cvre],[data-cvcopy],[data-cvgo],[data-cvseat],[data-cvunlock],[data-cvtcopy],[data-cvtshare]');if(!el)return;
 const d=el.dataset;const inShop=!!el.closest('#bxShop');if(inShop)try{bxShopClose()}catch(x){}
 if(d.cvx)return cvClose();if(d.cvopen)return cvForm();if(d.cvsp)return cvSpForm();if(d.cvcode)return cvCodeScr();if(d.cvmine)return cvMine();if(d.cvcourse)return cvCourse();
 if(d.cvtab){cvGrab();return d.cvtab==='sp'?cvSpForm():cvForm()}
 const tog=(a,v)=>{const i=a.indexOf(v);i<0?a.push(v):a.splice(i,1)};
 if(d.cvwho){cvGrab();CVF.who=d.cvwho;return cvForm()}if(d.cvpr){cvGrab();tog(CVF.pr,d.cvpr);return cvForm()}
 if(d.cvbuy){cvGrab();tog(CVF.buy,d.cvbuy);return cvForm()}
 if(d.cvunlock)return cvPay('own',cvApply);
 if(d.cvsell){cvGrab();tog(CVF.sell,d.cvsell);return cvForm()}if(d.cvtop){cvGrab();tog(CVF.topics,d.cvtop);return cvForm()}
 if(d.cvn){cvGrab();const v=+d.cvn,n=CVF.n;CVF.n=Math.max(1,Math.min(500,n+(n>=20?5:1)*v));return cvForm()}
 if(d.cvab){cvGrab();tog(CVS.ab,d.cvab);return cvSpForm()}
 if(d.cvsend)return cvSend();if(d.cvspsend)return cvSpSend();
 if(d.cvre)return cvMail(d.cvre==='2');if(d.cvcopy)return cvCopy(d.cvcopy==='2');if(d.cvgo)return cvGo();
 if(d.cvseat)return cvPay('seat',cvSeatApply);
 if(d.cvtcopy){navigator.clipboard&&navigator.clipboard.writeText(cvTeamCode()).then(()=>{const m=cvQ('#cvMsg');if(m)m.textContent='Copied.'}).catch(()=>{});return}
 if(d.cvtshare)return cvShareCode()});
/* shop banner */
{const _h=bxShopHTML;bxShopHTML=function(){const h=_h.apply(this,arguments);const i=h.indexOf('<div class="bx-hero"');return i<0?cvBan()+h:h.slice(0,i)+cvBan()+h.slice(i)}}
/* native: prices + restore (unlock everything again; branding stays on the phone that unlocked it) */
window.PDUnlock=(f=>function(id){if(id===CVI.own.id){cvGrantAll(Object.keys(LVL).filter(k=>k!=='usaup'));return}if(id===CVI.seat.id){cvGrantAll(CVT?cvPacks(CVT):['l2','l3','l4','all']);return}return f(id)})(window.PDUnlock);
(function cvNative(){if(typeof BXNP==='undefined'||!BXNP)return;const ids=[CVI.own.id,CVI.seat.id];
 (async()=>{try{const r=await BXNP.getProducts({productIdentifiers:ids,productType:'inapp'});(r&&r.products||[]).forEach(p=>{if(p.priceString)CVPR[p.identifier]=p.priceString})}catch(e){}
  try{const r=await BXNP.getPurchases({productType:'inapp'});(r&&r.purchases||[]).filter(p=>!p.revocationDate).map(p=>p.productIdentifier).filter(i=>ids.includes(i)).forEach(i=>window.PDUnlock(i))}catch(e){}})()})();
setTimeout(cvPill,1500);
