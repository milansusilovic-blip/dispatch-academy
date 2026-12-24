/* ===== 1.8.2: Seafood Pro (USA) · shrimp, salmon, white fish, tuna · cold chain, FDA, SIMP, MMPA ===== */
(function(){const B=(s)=>{try{if(typeof s!=='string'||s.slice(0,11)!=='data:image/')return s;const i=s.indexOf(',');const mt=s.slice(5,s.indexOf(';'));
  const bin=atob(s.slice(i+1));const u=new Uint8Array(bin.length);for(let k=0;k<bin.length;k++)u[k]=bin.charCodeAt(k);
  const url=URL.createObjectURL(new Blob([u],{type:mt}));const im=new Image();im.src=url;if(im.decode)im.decode().catch(()=>{});(window.__pdImgKeep=window.__pdImgKeep||[]).push(im);return url}catch(e){return s}};
 for(const k in SEA_PH)PWCP[k]=B(SEA_PH[k])})();
FL.CL='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#d52b1e"/><rect width="30" height="10" fill="#fff"/><rect width="10" height="10" fill="#0039a6"/><polygon points="5,2.3 5.9,4.9 8.6,4.9 6.4,6.5 7.2,9 5,7.4 2.8,9 3.6,6.5 1.4,4.9 4.1,4.9" fill="#fff"/></svg>';
FL.NO='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#ba0c2f"/><rect x="8" width="6" height="20" fill="#fff"/><rect y="7" width="30" height="6" fill="#fff"/><rect x="9.5" width="3" height="20" fill="#00205b"/><rect y="8.5" width="30" height="3" fill="#00205b"/></svg>';
FL.IS='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#02529c"/><rect x="8" width="6" height="20" fill="#fff"/><rect y="7" width="30" height="6" fill="#fff"/><rect x="9.5" width="3" height="20" fill="#dc1e35"/><rect y="8.5" width="30" height="3" fill="#dc1e35"/></svg>';
FL.TH='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#a51931"/><rect y="3.33" width="30" height="13.33" fill="#f4f5f8"/><rect y="6.67" width="30" height="6.67" fill="#2d2a4a"/></svg>';
Object.assign(ORIG,{
 SE:{n:'Ecuador · shrimp farms',f:FL.EC,fac:[-79.95,-2.45],port:[-79.9,-2.28],air:[-79.88,-2.16],prod:3,mk:'mk_sea'},
 SV:{n:'Vietnam · Mekong seafood',f:FL.VN,fac:[105.97,9.6],port:[106.77,10.76],air:[106.66,10.82],prod:4,mk:'mk_sea'},
 SC:{n:'Chile · salmon farms',f:FL.CL,fac:[-72.94,-41.47],port:[-72.95,-41.49],air:[-70.79,-33.39],prod:2,mk:'mk_sea'},
 SN:{n:'Norway · salmon farms',f:FL.NO,fac:[6.15,62.47],port:[6.13,62.47],air:[11.1,60.19],prod:2,mk:'mk_sea'},
 SI:{n:'Iceland · cod fleet',f:FL.IS,fac:[-21.94,64.15],port:[-21.93,64.16],air:[-22.6,63.98],prod:3,mk:'mk_sea'},
 ST:{n:'Thailand · tuna packers',f:FL.TH,fac:[100.27,13.55],port:[100.88,13.08],air:[100.75,13.69],prod:4,mk:'mk_sea'}});
Object.assign(PORTN,{SE:'Guayaquil port',SV:'Ho Chi Minh City port',SC:'Puerto Montt port',SN:'Ålesund port',SI:'Reykjavík port',ST:'Laem Chabang port'});
Object.assign(AIRN,{SE:'Guayaquil airport',SV:'Ho Chi Minh City airport',SC:'Santiago airport',SN:'Oslo airport',SI:'Keflavík airport',ST:'Bangkok airport'});
(()=>{const vn=SEA.VN_USW||SEA.CN_USW;
 SEA.SE_USW=[[-80.6,-2.7],[-82.2,0],[-86,6],[-94,12],[-104,17],[-112,23],[-117,30.5]];
 SEA.SV_USW=vn;SEA.SV_USE=vn;
 SEA.ST_USW=[[100.9,12.7],[101.8,10],[104.6,8.1],[107.1,10.3],...vn.slice(1)];SEA.ST_USE=SEA.ST_USW;
 SEA.SC_USW=[[-73.4,-41.9],[-75.6,-40],[-76.6,-30],[-78,-15],[-84,-3],[-95,10],[-108,19],[-116,29.5]];SEA.SC_USE=SEA.SC_USW;SEA.SE_USE=SEA.SE_USW;
 SEA.SN_USE=[[5.7,62.6],[3,61.5],[-4,59.8],[-20,57],[-45,47],[-62,42],[-70,40.3]];SEA.SN_USW=SEA.SN_USE;
 SEA.SI_USE=[[-22.3,64],[-28,61],[-45,53],[-58,46],[-66,43.6],[-70,42],[-71.5,40.6]];SEA.SI_USW=SEA.SI_USE})();
const SEA_O=['SE','SV','SC','SN','SI','ST'];
Object.assign(BXI,{mk_sea:{id:'pd_mk_seafood',price:'$4.99',sec:'markets',ic:'🦐'}});
Object.assign(REQS,{HACCP:'seafood HACCP',SIMP:'SIMP catch report',MMPA:'MMPA certificate',COLD:'cold chain log'});
Object.assign(REQ,{
 HACCP:{n:'Seafood HACCP check of the supplier',c:300,crit:true,t:'US importers must check that every foreign seafood plant follows a HACCP food-safety plan (FDA rule for seafood).',sr:'Uvoznik u SAD mora da proveri da svaka strana fabrika ribe radi po HACCP planu bezbednosti hrane (FDA pravilo za ribu).'},
 SIMP:{n:'SIMP catch report (NOAA)',c:150,crit:true,t:'Shrimp, tuna and Atlantic cod are in NOAA’s Seafood Import Monitoring Program: report who caught or farmed it, where and when, and keep the records for 2 years.',sr:'Škampi, tuna i atlantski bakalar su u NOAA programu SIMP: prijaviš ko ih je ulovio ili uzgojio, gde i kada, i čuvaš papire 2 godine.'},
 MMPA:{n:'MMPA certificate of admissibility',c:120,crit:true,t:'Since 1 January 2026 the USA only accepts fish from fisheries that protect whales and dolphins well enough. Some products need a certificate of admissibility.',sr:'Od 1. januara 2026. SAD primaju ribu samo iz ribolova koji dovoljno štite kitove i delfine. Za neke proizvode treba sertifikat o prihvatljivosti.'},
 COLD:{n:'Cold chain: temperature log',c:90,crit:true,t:'Frozen seafood must stay at −18 °C, fresh fish at 0–4 °C. A temperature logger in the container proves it never warmed up.',sr:'Smrznuta riba mora ostati na −18 °C, sveža na 0–4 °C. Termometar-zapisivač u kontejneru dokazuje da se nije zagrejala.'}});
PRODUCTS.push(
 {id:'sf_shrimp',n:'Frozen shrimp · 2 lb bag',e:'🦐',src:{SE:5.4,SV:4.9},w:1,v:.0035,p:18.99,d:90,mfn:0,c301:0,eu:.12,req:['FDAF','HACCP','SIMP','MMPA','COLD'],fee:1.4,cat:'Seafood',mk:'mk_sea',moq:1000,frz:1,mkt:'US'},
 {id:'sf_salmon',n:'Fresh salmon fillet · 1 kg',e:'🐟',src:{SN:12.4,SC:10.6},w:1.2,v:.004,p:34.99,d:60,mfn:0,c301:0,eu:.02,req:['FDAF','HACCP','MMPA','COLD'],fee:2.2,cat:'Seafood',mk:'mk_sea',moq:300,per:1,mkt:'US'},
 {id:'sf_cod',n:'Frozen Atlantic cod fillets · 2 lb',e:'🐠',src:{SI:8.2},w:1,v:.003,p:22.99,d:50,mfn:0,c301:0,eu:0,req:['FDAF','HACCP','SIMP','MMPA','COLD'],fee:1.5,cat:'Seafood',mk:'mk_sea',moq:800,frz:1,mkt:'US'},
 {id:'sf_tuna',n:'Frozen yellowfin tuna steaks · 1 kg',e:'🍣',src:{ST:10.4,SV:9.8},w:1.1,v:.0035,p:32.99,d:45,mfn:0,c301:0,eu:.18,req:['FDAF','HACCP','SIMP','MMPA','COLD'],fee:1.9,cat:'Seafood',mk:'mk_sea',moq:500,frz:1,mkt:'US'});
P17.push('mk_sea');
P17HERO.mk_sea=['sf_hero','sf_shrimp','sf_salmon'];
Object.assign(PWCD,{mk_sea:{m:'SE',n:'Seafood Pro',f:'🦐',h:'sf_hero',b:30000,ty:'mk',cta:'Order my first product',c:[['sf_shrimp','🦐 Shrimp farms','Ecuador · Vietnam'],['sf_salmon','🐟 Fresh salmon','Norway · Chile — flown cold']]}});
Object.assign(MKO,{mk_sea:{o:'SE',vb:[0,0,60,30],city:'',port:'',ic:'🦐',t:'Seafood Pro · fish and shrimp for the USA',tiles:[['🦐','Shrimp','Ecuador · Vietnam'],['🐟','Fresh salmon','Norway · Chile, by air'],['🐠','White fish','Atlantic cod from Iceland'],['🍣','Tuna','Thailand · Vietnam'],['❄️','Cold chain','−18 °C reefer containers'],['💵','+$30,000','Starting money']]}});
Object.assign(PWCT,{mk_sea:'<em>Seafood</em> from the world’s fleets<br>– sold in the USA'});
Object.assign(HUB,{mk_sea:{n:'Seafood Pro',f:'🦐',hero:'sf_hero',b:30000,mk:1,cards:[['rules','sf_port','📋 What matters','Rules · not allowed · benefits'],['prod','sf_shrimp','🦐 Shrimp','Ecuador · Vietnam'],['cash',2,'💵 +$30,000','Starting money']],
 need:['FDA prior notice for every shipment','A seafood HACCP check of each supplier','A SIMP catch report for shrimp, tuna and cod','A temperature log for the whole trip'],
 no:['Fish from fisheries banned under the MMPA (since 2026)','Seafood that warmed up on the way','A wrong species or wrong country on the label'],
 plus:['0% normal duty on most fish and shrimp','Shrimp is America’s favorite seafood','Iceland: no extra US tariff in 2026']}});
try{HUBMAP.mk_sea='mk_sea'}catch(e){}
try{TP_BX.push('mk_sea')}catch(e){}
/* two fishing boats on the sea near the USA: Gulf of Maine and Gulf of Mexico */
BXMK.push(['mk_sea',-65.6,41.6,'§B','Seafood'],['mk_sea',-90.6,25.4,'§B','Seafood']);
const SEA_BOAT='<g class="sf-boat" transform="translate(0,1)"><path d="M-9.5 1h19l-3.8 4.8h-11.4z" fill="#14315f"/><rect x="-2.4" y="-5.4" width="6.6" height="5.6" rx="1" fill="#14315f"/><rect x="-0.8" y="-4" width="2" height="1.8" fill="#ffd34d"/><rect x="1.8" y="-4" width="1.6" height="1.8" fill="#ffd34d"/><path d="M-5.8 1v-10M-5.8-9l-3.6 7.4" stroke="#14315f" stroke-width="1.3" fill="none"/><path d="M-11 8q2.75-1.7 5.5 0t5.5 0t5.5 0t5.5 0" stroke="#1d7fd1" stroke-width="1.3" fill="none"/></g>';
{const _bs=bxStars;bxStars=function(){_bs.apply(this,arguments);const g=$('#bxStars');if(!g)return;
 g.querySelectorAll('.bx-star[data-k="mk_sea"] .bxs-i').forEach(t=>{if(t.textContent==='§B'){t.textContent='🦐';t.style.display='none';t.insertAdjacentHTML('afterend',SEA_BOAT)}})}}
/* suppliers */
{const _sf=suppliersFor;suppliersFor=function(p,o){const N={SE:['Guayaquil Shrimp Packers','El Oro Aqua Farms','New Coastal Packer'],SV:['Mekong Seafood JSC','Ca Mau Shrimp Export','New Saigon Trader'],SC:['Puerto Montt Salmon Co.','Chiloé Fish Farm','New Andes Exporter'],SN:['Ålesund Salmon AS','Western Norway Fish Farm','New Oslo Trader'],SI:['Reykjavík Fish Export','Westfjords Fishing Co.','New Harbor Trader'],ST:['Samut Sakhon Tuna Packers','Gulf of Thailand Tuna Co.','New Bangkok Trader']}[o];
 if(!N||!p||p.mk!=='mk_sea')return _sf(p,o);const b=p.src[o],mq=p.moq||100,m2=Math.max(1,Math.round(mq*.5)),m3=Math.max(1,Math.round(mq*1.5));
 return [{n:N[0],tag:'Verified · HACCP · 9 yrs',mult:1,q:.96,moq:mq,ver:true},{n:N[1],tag:'Trading company · 4 yrs',mult:1.06,q:.9,moq:m2},{n:N[2],tag:'New · no reviews',mult:.88,q:.7,moq:m3}].map(x=>({...x,price:r2(b*x.mult)}))}}
{const _df=destFor;destFor=function(o,mk){if(SEA_O.includes(o))return (o==='SN'||o==='SI')?'USE':'USW';return _df(o,mk)}}
/* shipping: reefer container (frozen) or cold air freight (fresh) */
{const _mf=modesFor;modesFor=function(o,mkt,vol,kg){let p=null;try{p=draft&&draft.pid?P(draft.pid):null}catch(e){}
 if(!p||p.mk!=='mk_sea')return _mf(o,mkt,vol,kg);const R=(a,b)=>Math.round(rnd(a,b)),M=[];
 const far={SE:[10,14],SV:[18,24],ST:[19,25],SC:[16,20],SN:[9,12],SI:[8,11]}[o]||[14,20];
 if(p.per){M.push({k:'air',n:'Air freight · cold 0–4 °C',ic:'✈️',days:R(1,3),cost:Math.max(320,kg*(o==='SN'?3.1:2.8))+240,note:'Fresh fish keeps only about 10–14 days'});return M}
 const fullBox={SE:4200,SV:6800,ST:7200,SC:5600,SN:5200,SI:3900}[o]||6000,base={SE:900,SV:1400,ST:1500,SC:1200,SN:1100,SI:800}[o]||1200;
 M.push({k:'lcl',n:'Reefer container · frozen −18 °C',ic:'🚢',days:R(far[0],far[1]),cost:Math.min(Math.ceil(Math.max(1,kg)/22000)*fullBox+650,base+kg*1.1),note:'Temperature logger inside'});
 M.push({k:'air',n:'Air freight · frozen',ic:'✈️',days:R(2,4),cost:Math.max(450,kg*5.5)+300});return M}}
/* duty: 0% normal duty + 2026 extra tariff + shrimp AD/CVD */
const SEA_T={SE:.10,SV:.125,ST:.125,SC:.125,SN:.125,SI:0};
const SEA_AD={SE:[.038,'Shrimp subsidy duty (CVD) ≈3.8%'],SV:[.08,'Shrimp anti-dumping + subsidy duties ≈8%']};
{const _dc=dutyCalc;dutyCalc=function(p,o,mkt,val,mk){if(!p||p.mk!=='mk_sea'||!SEA_O.includes(o))return _dc(p,o,mkt,val,mk);
 const r=_dc({...p,mfn:0},'XX',mkt,val,mk),L=r.L.slice(),t=SEA_T[o];
 L.splice(1,0,t?[`Extra US tariff 2026: ${+(t*100).toFixed(1)}% (can change)`,val*t]:['Iceland: no extra US tariff in 2026',0]);
 if(p.id==='sf_shrimp'&&SEA_AD[o])L.splice(2,0,[SEA_AD[o][1],val*SEA_AD[o][0]]);
 L.push(['FDA prior notice + MMPA check',45]);return {L,t:L.reduce((a,x)=>a+x[1],0)}}}
{const _dh=dutyHint;dutyHint=function(p,k){if(p&&p.mk==='mk_sea'&&SEA_O.includes(k)){const t=SEA_T[k];return t?`0% duty + ${+(t*100).toFixed(1)}% tariff`:'0% duty · no extra tariff'}return _dh(p,k)}}
