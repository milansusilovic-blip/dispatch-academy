/* ===== USA Pro: celebration + 3-tap quick start + Pro Coach cards (replaces the 7-question quiz) ===== */
function pwConf(){return [[8,12,20,'🎉'],[85,10,-15,'✨'],[20,40,10,'🟡'],[70,30,30,'🎊'],[90,48,0,'⭐'],[40,8,-20,'✨'],[55,45,15,'🟢']].map(([x,y,r,c],i)=>`<span style="left:${x}%;top:${y}%;--r:${r}deg;animation-delay:${i*.12}s">${c}</span>`).join('')}
function pwWelcome(){if(!S)return;S.usa=S.usa||{step:0,sc:{}};
 if(!S.usa.bonus){S.usa.bonus=1;S.cash+=10000;log('🎁 USA Pro bonus +$10,000');save()}
 const card=(img,t,d)=>`<div class="pw-gc" style="background-image:${img}"><span class="pw-ok">✓</span><div><b>${t}</b><small>${d}</small></div></div>`;
 modal(`<div class="pw"><div class="pw-hero">${usaBanner()}<div class="pw-fade"></div><div class="pw-conf">${pwConf()}</div>
 <div class="pw-ttl"><div class="k">✓ PURCHASE COMPLETE</div><h2>Welcome to<br><em>USA Pro</em> 🇺🇸</h2></div></div>
 <p class="pw-s">Everything below is now yours:</p><div class="pw-grid">
 ${card(`url(${PLPH.chi})`,'🗺️ Sell to 50 states','Live orders on the US map')}
 ${card(`url(${PLPH.house})`,'🏡 Private Life','Homes, cars, boats')}
 ${card(`url(${PLPH.box})`,'📦 Your own brand','Name on every box')}
 ${card(`url(${PLPH.hwy})`,'🧑‍🏫 Pro Coach','Tips while you play')}
 ${card('linear-gradient(135deg,#2a1d4f,#14244a)','💾 3 save slots','Keep many games')}
 ${card('linear-gradient(135deg,#14244a,#0e3b2c)','💵 +$10,000','Pro starting money')}</div>
 <button class="pri pw-cta" onclick="IA.pwSetup()">🚀 Set up my US shop · 3 taps</button></div>`);
 const md=$('#modal');if(md)md.classList.add('pw-md')}
const PW_C=[['Chicago, IL',-87.63,41.88,'chi','Middle of the USA'],['Miami, FL',-80.19,25.76,'miami','Close to the ports'],['Austin, TX',-97.74,30.27,'house','No state income tax'],['Los Angeles, CA',-118.24,34.05,'villa','Huge market']];
let PWC=0,PWS='self';
function pwSetup(){PWC=PWC||0;
 modal(`<div class="pw2"><div class="pw-st"><i class="on"></i><i class="${PWS?'on':''}"></i><i></i></div>
 <h3>1 · Pick your city 📍</h3><p class="mut">Your warehouse will be here. Orders fly out from it.</p>
 <div class="pw-cities">${PW_C.map((c,i)=>`<div class="pw-city ${i===PWC?'sel':''}" style="background-image:url(${PLPH[c[3]]})" onclick="IA.pwCity(${i})"><span>${c[0]}<small>${c[4]}</small></span></div>`).join('')}</div>
 <button class="sm" style="margin-top:6px" onclick="IA.closeM();IA.pwOther()">🔍 Another US city…</button>
 <h3 style="margin-top:12px">2 · Name your shop ✍️</h3><input id="pwName" maxlength="28" value="${esc(S.brand||'')}" placeholder="e.g. Sunny Home Co.">
 <h3 style="margin-top:12px">3 · How do you ship? 🚚</h3><div class="pw-sel"><button class="${PWS==='self'?'on':''}" onclick="IA.pwShip('self')">📦 I pack myself</button><button class="${PWS==='fast'?'on':''}" onclick="IA.pwShip('fast')">⚡ Fast-ship service</button></div>
 <button class="pri pw-cta" onclick="IA.pwGo()">▶ Open my shop</button></div>`);const md=$('#modal');if(md)md.classList.add('pw-md')}
function pwKeep(){const i=$('#pwName');if(i&&i.value.trim())S.brand=i.value.trim().slice(0,28)}
function pwCity(i){pwKeep();PWC=i;if(S.usa)S.usa.city=null;pwSetup()}
function pwShip(s){pwKeep();PWS=s;pwSetup()}
function pwOther(){pwKeep();S.usa.step=1;S.usa.quick=1;save();bxUsa()}
function pwGo(){pwKeep();const U=S.usa,c=PW_C[PWC];if(!U.city||!U.quick){U.city=c[0];U.ll=[c[1],c[2]]}
 U.ship=PWS;U.sc={2:10,3:30,4:20,5:PWS==='fast'?10:7,6:15,7:15};U.quick=1;bxUsaDone();save();closeM();
 toast('🇺🇸 '+esc(S.brand||'Your shop')+' is open in '+U.city);try{render()}catch(e){}
 setTimeout(()=>{if(sbHasStock())salesView(true);else{go('source');pwCoach('g','First step: order a product. When it arrives, list it on Panonia and US orders start coming in!')}},400)}
/* old quiz → new flow; after picking "another city" go straight back to setup */
{const _bu=bxUsa;bxUsa=function(){if(!S)return;if(!bxUSA())return bxLvl('usa');const U=S.usa||(S.usa={step:0,sc:{}});
 if(U.quick&&U.step===2&&!U.done){U.step=0;PWC=-1;save();return pwSetup()}
 if(!U.done&&!(U.quick&&U.step===1))return pwWelcome();return _bu()}}
{const _u=bxUnlocked;bxUnlocked=function(k){if((k==='usa'||k==='usaup')&&S&&!(S.usa&&S.usa.done)&&!window.__plRet)return pwWelcome();return _u(k)}}
/* Pro Coach: green tip / red mistake, at the moment it happens */
function pwCoach(kind,txt){const old=$('#pwCo');if(old)old.remove();const d=document.createElement('div');d.id='pwCo';d.className='pw-co '+kind;
 d.innerHTML=`<span>🧑‍🏫</span><div><b>Pro Coach · ${kind==='r'?'mistake':'tip'}</b>${txt}</div><button onclick="this.parentNode.remove()">✕</button>`;document.body.appendChild(d);
 setTimeout(()=>{if(d.parentNode)d.remove()},11000)}
setInterval(()=>{if(!S||!bxUSA()||!S.usa||!S.usa.done||titleOn())return;const seen=S.usa.co||(S.usa.co={});
 for(const id in S.list||{}){const L=S.list[id],p=P(id),st=S.stock[id];if(!p||!L)continue;const unit=st?st.unit:0,fee=L.price*.15+(p.fee||0);
  if(unit&&L.price-unit-fee<0&&!seen['r'+id]){seen['r'+id]=1;save();return pwCoach('r',`${p.e} ${esc(p.n)} at ${m(L.price,2)} is below your cost after fees. Raise it to at least ${m(Math.ceil(unit+fee+2),2)}.`)}
  if(!(S.photos&&S.photos[id])&&(L.sold||0)>=5&&!seen['p'+id]){seen['p'+id]=1;save();return pwCoach('g',`${p.e} ${esc(p.n)} sells better with 5 photos. Add Pro Photos → more orders!`)}
  if((L.sold||0)>=40&&!seen['w'+id]){seen['w'+id]=1;save();return pwCoach('g',`${p.e} ${esc(p.n)} is a hit! Order more before you run out – stock-outs lose your ranking.`)}}
 if(S.cash<0&&!seen.cash){seen.cash=1;save();pwCoach('r','You are below $0. Sell something in Private Life or pause ads until sales come in.')}},3000);
