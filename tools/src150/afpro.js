/* ===== 1.6.0: Africa Pro — 14 countries in one unlock ($14.99) or one country ($3.99). Same plan cards as the other Pro packs. =====
   Facts checked Dec 2026: CIPC fees + SA VAT threshold (SARS), Nigeria Tax Act 2026, Kenya BRS/eCitizen fee, Egypt Importers Register
   (Decree 271/2026), Morocco SARL, Ghana VAT Act 1151 (2026), AGOA extended to 31 Dec 2028 (signed 2 Sep 2026). Simplified for a game. */
const AFC={
 za:{o:'ZA',f:'🇿🇦',n:'South Africa',co:'(Pty) Ltd',ph:'af_capetown',fee:10,cities:['Johannesburg','Cape Town','Durban'],
  nina:'Most small sellers open a <b>(Pty) Ltd</b> online at <b>CIPC</b> – R175 with a name. Foreigners can own 100%. <b>VAT is 15%</b>: you must register once sales pass <b>R2.3 million</b> a year (new limit since April 2026). Careful: the USA is removing South Africa from <b>AGOA</b> from 1 Jan 2027 – exports to the US pay normal duty.',
  cost:[['CIPC registration (with name)','R175 ≈ $10'],['Tax number (SARS)','free'],['VAT','15% · over R2.3M sales']]},
 ng:{o:'NG',f:'🇳🇬',n:'Nigeria',co:'Ltd',ph:'af_ng',fee:150,cities:['Lagos','Abuja','Port Harcourt'],
  nina:'Register a <b>Ltd</b> with the <b>CAC</b> – your Tax ID is linked to the company number. <b>VAT is 7.5%</b>. New in 2026: small companies (turnover up to ₦100 million) pay <b>0% company income tax</b>.',
  cost:[['CAC registration + agent','≈ $150'],['Tax ID','linked to your CAC number'],['VAT','7.5%']]},
 ke:{o:'KE',f:'🇰🇪',n:'Kenya',co:'Ltd',ph:'af_ke',fee:82,cities:['Nairobi','Mombasa','Kisumu'],
  nina:'Register a <b>private limited company</b> on <b>eCitizen</b> (KES 10,650). The registry asks for the <b>KRA PIN of at least one director</b> – foreign owners often use a local company secretary. <b>VAT is 16%</b> once sales pass KES 5 million.',
  cost:[['eCitizen registration','KES 10,650 ≈ $82'],['KRA PIN','for at least one director'],['VAT','16% · over KES 5M sales']]},
 eg:{o:'EG',f:'🇪🇬',n:'Egypt',co:'LLC',ph:'af_eg',fee:300,cities:['Cairo','Alexandria','Port Said'],
  nina:'To import for trading you must be in the <b>Importers Register</b>. The rule: at least <b>51% Egyptian owners</b>. Since July 2026 a foreign company can get a <b>time-limited registration</b> as an exception. <b>VAT is 14%</b>.',
  cost:[['Company + importer setup','≈ $300 in the game'],['Importer rule','51% Egyptian owners'],['VAT','14% · over EGP 500,000']]},
 ma:{o:'MA',f:'🇲🇦',n:'Morocco',co:'SARL',ph:'af_ma',fee:200,cities:['Casablanca','Tangier','Marrakech'],
  nina:'A <b>SARL</b> has no legal minimum capital, can have one owner, and foreigners can own 100% in most sectors. <b>VAT is 20%</b>. Bonus: Morocco has a <b>free trade agreement with the USA</b>.',
  cost:[['SARL setup','≈ $200 in the game'],['Minimum capital','none required'],['VAT','20%']]},
 gh:{o:'GH',f:'🇬🇭',n:'Ghana',co:'Ltd',ph:'af_gh',fee:120,cities:['Accra','Tema','Kumasi'],
  nina:'Register a <b>Ltd</b> with the Office of the Registrar of Companies. Since 2026 VAT is <b>20% in total</b> (15% + NHIL + GETFund), the COVID levy is gone, and for goods you register only after <b>GH¢750,000</b> of sales.',
  cost:[['Company registration','≈ $120 in the game'],['VAT','20% total (since 2026)'],['VAT limit (goods)','GH¢750,000']]},
 et:{o:'ET',f:'🇪🇹',n:'Ethiopia',co:'PLC',ph:'af_et',fee:250,cities:['Addis Ababa','Dire Dawa','Hawassa'],
  nina:'Ethiopia is where coffee comes from. A foreign owner needs an <b>investment permit</b> plus a <b>PLC</b>. <b>VAT is 15%</b>. Watch out: Ethiopia is <b>not in AGOA</b> right now – but green coffee pays 0% US duty anyway.',
  cost:[['PLC + investment permit','≈ $250 in the game'],['AGOA','not eligible now'],['VAT','15%']]},
 ci:{o:'CI',f:'🇨🇮',n:'Côte d’Ivoire',co:'SARL',ph:'af_ci',fee:180,cities:['Abidjan','San-Pédro','Yamoussoukro'],
  nina:'The world’s biggest cocoa grower. Companies are opened at the <b>CEPICI one-stop shop</b> in Abidjan; foreigners can usually own 100% of a <b>SARL</b>. <b>VAT is 18%</b>. AGOA: yes.',
  cost:[['SARL at CEPICI','≈ $180 in the game'],['AGOA','eligible'],['VAT','18%']]},
 tz:{o:'TZ',f:'🇹🇿',n:'Tanzania',co:'Ltd',ph:'af_tz',fee:150,cities:['Dar es Salaam','Arusha','Zanzibar'],
  nina:'Register a <b>Ltd</b> with <b>BRELA</b>. Mainland <b>VAT is 18%</b> – you must register once sales pass TZS 200 million a year (Zanzibar has its own VAT). Cashews and Zanzibar spices are famous. AGOA: yes.',
  cost:[['BRELA registration','≈ $150 in the game'],['VAT','18% · over TZS 200M'],['AGOA','eligible']]},
 mg:{o:'MG',f:'🇲🇬',n:'Madagascar',co:'SARL',ph:'af_mg',fee:150,cities:['Antananarivo','Toamasina','Mahajanga'],
  nina:'Madagascar grows most of the world’s <b>vanilla</b>. Companies are set up through the <b>EDBM</b> one-stop shop. <b>VAT is 20%</b>. Ships leave from <b>Toamasina</b>. AGOA: yes.',
  cost:[['SARL via EDBM','≈ $150 in the game'],['VAT','20%'],['AGOA','eligible']]},
 ug:{o:'UG',f:'🇺🇬',n:'Uganda',co:'Ltd',ph:'af_ug',fee:120,cities:['Kampala','Entebbe','Jinja'],
  nina:'Register a <b>Ltd</b> with the <b>URSB</b>. <b>VAT is 18%</b> above UGX 150 million of sales. Uganda has no sea – goods go by truck to <b>Mombasa</b> in Kenya. Uganda is <b>not in AGOA</b> right now.',
  cost:[['URSB registration','≈ $120 in the game'],['AGOA','not eligible now'],['VAT','18% · over UGX 150M']]},
 rw:{o:'RW',f:'🇷🇼',n:'Rwanda',co:'Ltd',ph:'af_rw',fee:60,cities:['Kigali','Huye','Rubavu'],
  nina:'Rwanda is famous for fast online company registration at the <b>RDB</b>. <b>VAT is 18%</b>. Specialty coffee and tea go by truck to <b>Dar es Salaam</b>. The USA is removing Rwanda from <b>AGOA</b> from 1 Jan 2027.',
  cost:[['RDB online registration','≈ $60 in the game'],['AGOA','ends 1 Jan 2027'],['VAT','18%']]},
 tn:{o:'TN',f:'🇹🇳',n:'Tunisia',co:'SARL',ph:'af_tn',fee:200,cities:['Tunis','Sfax','Sousse'],
  nina:'Tunisia is a giant of <b>olive oil</b> and <b>dates</b>. A <b>SARL</b> goes into the national company register. <b>VAT is 19%</b>. Tunisia is in North Africa, so <b>no AGOA</b> and no free trade deal with the USA – normal US duty.',
  cost:[['SARL registration','≈ $200 in the game'],['US duty','normal (no AGOA)'],['VAT','19%']]},
 ls:{o:'LS',f:'🇱🇸',n:'Lesotho',co:'Ltd',ph:'af_ls',fee:80,cities:['Maseru','Maputsoe','Mafeteng'],
  nina:'Lesotho makes <b>jeans and clothes</b> for big US brands thanks to <b>AGOA</b>: clothing that normally pays about 16% US duty enters at <b>0%</b>. <b>VAT is 15%</b>. Goods go by truck to <b>Durban</b>.',
  cost:[['Company registration','≈ $80 in the game'],['US duty on jeans','0% with AGOA'],['VAT','15%']]}};
const AFK=Object.keys(AFC);
/* purchases: whole Africa or one country */
BXI.af={id:'pd_level_africa',price:'$14.99',sec:'afx',ic:'🌍'};
AFK.forEach(c=>BXI['af_'+c]={id:'pd_af_'+c,price:'$3.99',sec:'afx',ic:AFC[c].f});
Object.assign(BST,{af:{en:'Africa Pro'},af_d:{en:'14 countries · company, AGOA, African products'}});
AFK.forEach(c=>{BST['af_'+c]={en:'Africa Pro · '+AFC[c].n};BST['af_'+c+'_d']={en:'Only '+AFC[c].n+' · company + products'}});
const afHasC=c=>!!OWN.af||!!OWN['af_'+c];
const afAny=()=>AFK.some(afHasC);
const afOwnedList=()=>AFK.filter(afHasC);
/* flags */
FL.ZA='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#007a4d"/><rect width="30" height="6" fill="#de3831"/><rect y="14" width="30" height="6" fill="#002395"/><path d="M0 0L12 10L0 20Z" fill="#ffb612"/><path d="M0 2.5L9 10L0 17.5Z" fill="#000"/></svg>';
FL.NG='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/><rect width="10" height="20" fill="#008751"/><rect x="20" width="10" height="20" fill="#008751"/></svg>';
FL.KE='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#006600"/><rect width="30" height="7" fill="#000"/><rect y="6" width="30" height="8" fill="#fff"/><rect y="7.2" width="30" height="5.6" fill="#bb0000"/><ellipse cx="15" cy="10" rx="2.6" ry="5" fill="#bb0000" stroke="#000" stroke-width=".6"/></svg>';
FL.EG='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/><rect width="30" height="6.7" fill="#ce1126"/><rect y="13.3" width="30" height="6.7" fill="#000"/><circle cx="15" cy="10" r="1.8" fill="#c09300"/></svg>';
FL.MA='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#c1272d"/><path d="M15 5.2L16.4 9.6L20.9 9.6L17.2 12.3L18.6 16.6L15 13.9L11.4 16.6L12.8 12.3L9.1 9.6L13.6 9.6Z" fill="none" stroke="#006233" stroke-width=".9"/></svg>';
FL.GH='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fcd116"/><rect width="30" height="6.7" fill="#ce1126"/><rect y="13.3" width="30" height="6.7" fill="#006b3f"/><path d="M15 7L15.9 9.2L18.2 9.2L16.3 10.6L17 12.9L15 11.5L13 12.9L13.7 10.6L11.8 9.2L14.1 9.2Z" fill="#000"/></svg>';
FL.ET='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fcdd09"/><rect width="30" height="6.7" fill="#078930"/><rect y="13.3" width="30" height="6.7" fill="#da121a"/><circle cx="15" cy="10" r="4" fill="#0f47af"/></svg>';
FL.CI='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/><rect width="10" height="20" fill="#f77f00"/><rect x="20" width="10" height="20" fill="#009e60"/></svg>';
FL.TZ='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#1eb53a"/><path d="M30 0V20H0Z" fill="#00a3dd"/><path d="M0 20L30 0" stroke="#fcd116" stroke-width="7"/><path d="M0 20L30 0" stroke="#000" stroke-width="4.5"/></svg>';
FL.MG='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fc3d32"/><rect y="10" width="30" height="10" fill="#007e3a"/><rect width="10" height="20" fill="#fff"/></svg>';
FL.UG='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#000"/><rect y="3.33" width="30" height="3.33" fill="#fcdc04"/><rect y="6.67" width="30" height="3.33" fill="#d90000"/><rect y="13.33" width="30" height="3.33" fill="#fcdc04"/><rect y="16.67" width="30" height="3.33" fill="#d90000"/><circle cx="15" cy="10" r="3.2" fill="#fff"/></svg>';
FL.RW='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#00a1de"/><rect y="10" width="30" height="5" fill="#fad201"/><rect y="15" width="30" height="5" fill="#20603d"/><circle cx="24" cy="5" r="2.2" fill="#e5be01"/></svg>';
FL.TN='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#e70013"/><circle cx="15" cy="10" r="5" fill="#fff"/><circle cx="15.6" cy="10" r="3.4" fill="#e70013"/><circle cx="16.4" cy="10" r="2.8" fill="#fff"/></svg>';
FL.LS='<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/><rect width="30" height="6" fill="#00209f"/><rect y="14" width="30" height="6" fill="#009543"/><path d="M12 12.5Q15 6 18 12.5Z" fill="#000"/></svg>';
/* origins: factory city, port, airport */
ORIG.ZA={n:'South Africa',f:FL.ZA,fac:[28.05,-26.2],port:[31.03,-29.87],air:[28.24,-26.14],prod:18,mk:'af_za'};
ORIG.KE={n:'Kenya',f:FL.KE,fac:[36.82,-1.29],port:[39.65,-4.06],air:[36.93,-1.32],prod:16,mk:'af_ke'};
ORIG.GH={n:'Ghana',f:FL.GH,fac:[-0.19,5.6],port:[0.0,5.63],air:[-0.17,5.61],prod:16,mk:'af_gh'};
ORIG.NG={n:'Nigeria',f:FL.NG,fac:[3.38,6.52],port:[3.37,6.44],air:[3.32,6.58],prod:16,mk:'af_ng'};
ORIG.MA={n:'Morocco',f:FL.MA,fac:[-7.59,33.57],port:[-5.5,35.89],air:[-7.59,33.37],prod:14,mk:'af_ma'};
ORIG.EG={n:'Egypt',f:FL.EG,fac:[31.24,30.04],port:[29.87,31.19],air:[31.41,30.12],prod:16,mk:'af_eg'};
ORIG.ET={n:'Ethiopia',f:FL.ET,fac:[38.75,9.03],port:[43.14,11.6],air:[38.8,8.98],prod:16,mk:'af_et'};
ORIG.CI={n:'Côte d’Ivoire',f:FL.CI,fac:[-4.01,5.35],port:[-4.02,5.28],air:[-3.93,5.26],prod:16,mk:'af_ci'};
ORIG.TZ={n:'Tanzania',f:FL.TZ,fac:[39.27,-6.8],port:[39.29,-6.83],air:[39.2,-6.88],prod:16,mk:'af_tz'};
ORIG.MG={n:'Madagascar',f:FL.MG,fac:[47.52,-18.88],port:[49.42,-18.15],air:[47.48,-18.8],prod:18,mk:'af_mg'};
ORIG.UG={n:'Uganda',f:FL.UG,fac:[32.58,0.35],port:[39.65,-4.06],air:[32.44,0.04],prod:16,mk:'af_ug'};
ORIG.RW={n:'Rwanda',f:FL.RW,fac:[30.06,-1.95],port:[39.29,-6.83],air:[30.14,-1.97],prod:16,mk:'af_rw'};
ORIG.TN={n:'Tunisia',f:FL.TN,fac:[10.18,36.8],port:[10.28,36.77],air:[10.23,36.85],prod:14,mk:'af_tn'};
ORIG.LS={n:'Lesotho',f:FL.LS,fac:[27.48,-29.31],port:[31.03,-29.87],air:[27.55,-29.46],prod:16,mk:'af_ls'};
Object.assign(PORTN,{ZA:'Durban port',KE:'Mombasa port',GH:'Tema port',NG:'Lagos (Apapa) port',MA:'Tanger Med port',EG:'Alexandria port',ET:'Djibouti port',CI:'Abidjan port',TZ:'Dar es Salaam port',MG:'Toamasina port',UG:'Mombasa port (Kenya)',RW:'Dar es Salaam port (Tanzania)',TN:'Radès port',LS:'Durban port (South Africa)'});
Object.assign(AIRN,{ZA:'Johannesburg airport',KE:'Nairobi airport',GH:'Accra airport',NG:'Lagos airport',MA:'Casablanca airport',EG:'Cairo airport',ET:'Addis Ababa airport',CI:'Abidjan airport',TZ:'Dar es Salaam airport',MG:'Antananarivo airport',UG:'Entebbe airport',RW:'Kigali airport',TN:'Tunis airport',LS:'Maseru airport'});
Object.assign(BXSUP,{ZA:['Johannesburg','Cape Town','Durban'],KE:['Nairobi','Mombasa','Thika'],GH:['Accra','Kumasi','Tema'],NG:['Lagos','Kano','Aba'],MA:['Casablanca','Fès','Agadir'],EG:['Cairo','Alexandria','Mahalla'],ET:['Addis Ababa','Jimma','Hawassa'],CI:['Abidjan','San-Pédro','Daloa'],TZ:['Dar es Salaam','Mtwara','Zanzibar'],MG:['Antananarivo','Sambava','Toamasina'],UG:['Kampala','Mbale','Jinja'],RW:['Kigali','Huye','Rubavu'],TN:['Tunis','Sfax','Sousse'],LS:['Maseru','Maputsoe','Mafeteng']});
(()=>{const cn=SEA.CN_DE,tail=cn.slice(cn.findIndex(p=>p[0]===-9.3&&p[1]===44.7)),inU=SEA.IN_USE;
 const ad=a=>a.findIndex(p=>p[0]<49&&p[0]>43&&p[1]>11&&p[1]<13.5);
 const cape=[[28,-35],[18,-35.6],[10,-30],[0,-15],[-20,0],[-40,15],[-60,30],[-73.7,40.3]];
 SEA.ZA_USE=[[31.2,-30],...cape];
 SEA.ZA_DE=[[31.2,-30],[28,-35],[18,-35.6],[10,-30],[5,-15],[-5,0],[-20,12],[-20,25],[-12,38],...tail];
 SEA.KE_USE=[[39.8,-4.1],[44,0],[51,10.5],...inU.slice(ad(inU))];
 SEA.KE_DE=[[39.8,-4.1],[44,0],[51,10.5],...cn.slice(ad(cn))];
 SEA.GH_USE=[[0,5.4],[-10,4],[-25,10],[-45,22],[-65,35],[-73.7,40.3]];
 SEA.GH_DE=[[0,5.4],[-10,4],[-20,12],[-20,25],[-12,38],...tail];
 SEA.NG_USE=[[3.4,6.2],[0,3],[-15,5],[-30,12],[-50,25],[-65,35],[-73.7,40.3]];
 SEA.NG_DE=[[3.4,6.2],[0,3],[-15,5],[-20,12],[-20,25],[-12,38],...tail];
 SEA.MA_USE=[[-5.5,35.95],[-7,36.2],[-20,37],[-45,39],[-65,40],[-73.7,40.3]];
 SEA.MA_DE=[[-5.5,35.95],[-7,36.2],[-11,38],...tail];
 SEA.EG_USE=[[29.9,31.4],[25,33.5],[15,35.5],[10,37.6],[5,37.5],[0,36.8],[-5.6,35.95],[-8,36],[-25,38],[-50,40],[-73.7,40.3]];
 SEA.EG_DE=[[29.9,31.4],[25,33.5],[15,35.5],[10,37.6],[5,37.5],[0,36.8],[-5.6,35.95],[-8,36],[-11,38],...tail];
 const dj=cn.findIndex(p=>p[0]<44.5&&p[0]>42&&p[1]>11&&p[1]<14),dji=inU.findIndex(p=>p[0]<44.5&&p[0]>42&&p[1]>11&&p[1]<14);
 SEA.ET_USE=[[43.4,11.8],...inU.slice(dji)];SEA.ET_DE=[[43.4,11.8],...cn.slice(dj)];
 SEA.TZ_USE=[[39.4,-6.8],[42,-6],[48,-2],[51,10.5],...inU.slice(ad(inU))];SEA.TZ_DE=[[39.4,-6.8],[42,-6],[48,-2],[51,10.5],...cn.slice(ad(cn))];
 SEA.RW_USE=SEA.TZ_USE;SEA.RW_DE=SEA.TZ_DE;SEA.UG_USE=SEA.KE_USE;SEA.UG_DE=SEA.KE_DE;SEA.LS_USE=SEA.ZA_USE;SEA.LS_DE=SEA.ZA_DE;
 SEA.MG_USE=[[49.6,-18.1],[51,-14],[50.5,-11],[51,10.5],...inU.slice(ad(inU))];SEA.MG_DE=[[49.6,-18.1],[51,-14],[50.5,-11],[51,10.5],...cn.slice(ad(cn))];
 SEA.CI_USE=[[-4,5],[-15,5],[-30,12],[-50,25],[-65,35],[-73.7,40.3]];SEA.CI_DE=[[-4,5],[-15,5],[-20,12],[-20,25],[-12,38],...tail];
 SEA.TN_USE=[[10.35,36.95],[10.5,37.4],[5,37.5],[0,36.8],[-5.6,35.95],[-8,36],[-25,38],[-50,40],[-73.7,40.3]];SEA.TN_DE=[[10.35,36.95],[10.5,37.4],[5,37.5],[0,36.8],[-5.6,35.95],[-8,36],[-11,38],...tail];
})();
PRODUCTS.push(
 {id:'af_rooibos',n:'Rooibos tea (100 bags)',e:'🍵',src:{ZA:3.1},w:.35,v:.0015,p:14.99,d:55,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.6,cat:'Coffee & superfoods',mk:'af_za'},
 {id:'af_macad',n:'Macadamia nuts 500 g',e:'🌰',src:{ZA:6.4},w:.55,v:.0015,p:19.99,d:45,mfn:0,c301:0,eu:0,req:['FDAF'],fee:4.1,cat:'Coffee & superfoods',mk:'af_za'},
 {id:'af_kcoffee',n:'Kenya AA coffee beans 1 kg',e:'☕',src:{KE:8.5},w:1.1,v:.003,p:32.99,d:55,mfn:0,c301:0,eu:.075,req:['FDAF'],fee:5.6,cat:'Coffee & superfoods',mk:'af_ke'},
 {id:'af_ktee',n:'Cotton T-shirts (5-pack)',e:'👕',src:{KE:9},w:1,v:.004,p:34.99,d:45,mfn:.165,c301:0,eu:.12,req:[],fee:6.2,cat:'Fashion',mk:'af_ke'},
 {id:'af_shea',n:'Raw shea butter 500 g',e:'🧈',src:{GH:3.8},w:.55,v:.0012,p:18.99,d:50,mfn:0,c301:0,eu:0,req:['MOCRA'],fee:4,cat:'Beauty',mk:'af_gh'},
 {id:'af_cocoa',n:'Cocoa nibs 500 g',e:'🍫',src:{GH:4.2},w:.55,v:.0015,p:16.99,d:45,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.9,cat:'Coffee & superfoods',mk:'af_gh'},
 {id:'af_ankara',n:'Ankara print fabric (6 yards)',e:'🧵',src:{NG:7},w:.9,v:.003,p:29.99,d:35,mfn:.1,c301:0,eu:.08,req:[],fee:5.2,cat:'Fashion',mk:'af_ng'},
 {id:'af_hibis',n:'Dried hibiscus flowers 500 g',e:'🌺',src:{NG:3.2},w:.55,v:.003,p:15.99,d:40,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.7,cat:'Coffee & superfoods',mk:'af_ng'},
 {id:'af_argan',n:'Pure argan oil 100 ml',e:'🫒',src:{MA:5.5},w:.25,v:.0008,p:24.99,d:55,mfn:0,c301:0,eu:0,req:['MOCRA'],fee:4.3,cat:'Beauty',mk:'af_ma'},
 {id:'af_cush',n:'Berber wool cushion cover',e:'🧶',src:{MA:8},w:.6,v:.003,p:34.99,d:30,mfn:.06,c301:0,eu:.08,req:[],fee:5.4,cat:'Home',mk:'af_ma'},
 {id:'af_towel',n:'Egyptian cotton bath towels (2)',e:'🛁',src:{EG:9},w:1.4,v:.006,p:39.99,d:40,mfn:.091,c301:0,eu:.08,req:[],fee:6.8,cat:'Home',mk:'af_eg'},
 {id:'af_sheet',n:'Egyptian cotton sheet set (queen)',e:'🛏️',src:{EG:16},w:2.1,v:.008,p:69.99,d:30,mfn:.067,c301:0,eu:.12,req:[],fee:9.4,cat:'Home',mk:'af_eg'},
 {id:'af_ecoffee',n:'Ethiopian Yirgacheffe coffee 1 kg',e:'☕',src:{ET:8.9},w:1.1,v:.003,p:34.99,d:55,mfn:0,c301:0,eu:.075,req:['FDAF'],fee:5.7,cat:'Coffee & superfoods',mk:'af_et'},
 {id:'af_escarf',n:'Handwoven cotton scarf',e:'🧣',src:{ET:6},w:.3,v:.002,p:29.99,d:30,mfn:.08,c301:0,eu:.08,req:[],fee:4.6,cat:'Fashion',mk:'af_et'},
 {id:'af_choc',n:'Dark chocolate bars (6)',e:'🍫',src:{CI:5.2},w:.6,v:.002,p:24.99,d:45,mfn:.043,c301:0,eu:.08,req:['FDAF'],fee:4.4,cat:'Coffee & superfoods',mk:'af_ci'},
 {id:'af_cashew',n:'Roasted cashews 500 g',e:'🥜',src:{CI:4.6},w:.55,v:.0015,p:16.99,d:50,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.9,cat:'Coffee & superfoods',mk:'af_ci'},
 {id:'af_tcashew',n:'Tanzanian cashews 1 kg',e:'🥜',src:{TZ:7.8},w:1.1,v:.003,p:27.99,d:45,mfn:0,c301:0,eu:0,req:['FDAF'],fee:5.1,cat:'Coffee & superfoods',mk:'af_tz'},
 {id:'af_clove',n:'Zanzibar clove & spice set',e:'🌶️',src:{TZ:3.4},w:.3,v:.0012,p:17.99,d:40,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.8,cat:'Coffee & superfoods',mk:'af_tz'},
 {id:'af_vanilla',n:'Madagascar vanilla beans (10)',e:'🌿',src:{MG:9.5},w:.1,v:.0004,p:34.99,d:45,mfn:0,c301:0,eu:.06,req:['FDAF'],fee:4.2,cat:'Coffee & superfoods',mk:'af_mg'},
 {id:'af_raffia',n:'Raffia market basket',e:'🧺',src:{MG:6},w:.6,v:.01,p:39.99,d:25,mfn:.035,c301:0,eu:.04,req:[],fee:6.1,cat:'Home',mk:'af_mg'},
 {id:'af_ucoffee',n:'Uganda arabica coffee 1 kg',e:'☕',src:{UG:7.4},w:1.1,v:.003,p:29.99,d:55,mfn:0,c301:0,eu:.075,req:['FDAF'],fee:5.4,cat:'Coffee & superfoods',mk:'af_ug'},
 {id:'af_ushea',n:'Nilotica shea butter 250 g',e:'🧈',src:{UG:4.4},w:.3,v:.001,p:21.99,d:45,mfn:0,c301:0,eu:0,req:['MOCRA'],fee:4,cat:'Beauty',mk:'af_ug'},
 {id:'af_rcoffee',n:'Rwanda specialty coffee 1 kg',e:'☕',src:{RW:9.2},w:1.1,v:.003,p:36.99,d:50,mfn:0,c301:0,eu:.075,req:['FDAF'],fee:5.8,cat:'Coffee & superfoods',mk:'af_rw'},
 {id:'af_rtea',n:'Rwanda black tea 250 g',e:'🍵',src:{RW:2.9},w:.3,v:.0012,p:12.99,d:45,mfn:0,c301:0,eu:0,req:['FDAF'],fee:3.4,cat:'Coffee & superfoods',mk:'af_rw'},
 {id:'af_olive',n:'Tunisian olive oil 1 L',e:'🫒',src:{TN:6.8},w:1.2,v:.002,p:24.99,d:50,mfn:.01,c301:0,eu:0,req:['FDAF'],fee:4.9,cat:'Coffee & superfoods',mk:'af_tn'},
 {id:'af_dates',n:'Deglet Nour dates 1 kg',e:'🌴',src:{TN:4.1},w:1.1,v:.003,p:17.99,d:45,mfn:.02,c301:0,eu:.077,req:['FDAF'],fee:4.2,cat:'Coffee & superfoods',mk:'af_tn'},
 {id:'af_jeans',n:'Denim jeans (3-pack)',e:'👖',src:{LS:21},w:2,v:.008,p:89.99,d:35,mfn:.166,c301:0,eu:.12,req:[],fee:9.6,cat:'Fashion',mk:'af_ls'},
 {id:'af_hoodie',n:'Cotton hoodies (2)',e:'🧥',src:{LS:14},w:1.3,v:.007,p:59.99,d:30,mfn:.165,c301:0,eu:.12,req:[],fee:7.8,cat:'Fashion',mk:'af_ls'}
);
const AF_AGOA=['KE','GH','NG','CI','TZ','MG','LS'];
{const _dc=dutyCalc;dutyCalc=function(p,o,mkt,val,mk){const r=_dc(p,o,mkt,val,mk);
 if(mkt==='US'&&r&&r.L&&r.L[0]&&(AF_AGOA.includes(o)||o==='MA')){r.L[0]=[o==='MA'?'Duty 0.0% (US–Morocco free trade)':'Duty 0.0% (AGOA · until 31 Dec 2028)',0];r.t=r.L.reduce((s,x)=>s+(+x[1]||0),0)}
 return r}}
{const _mf=modesFor;modesFor=function(o,mkt,vol,kg){const M=_mf(o,mkt,vol,kg);const D={ZA:[24,30],KE:[28,36],GH:[18,24],NG:[20,26],MA:[11,15],EG:[16,22],ET:[26,32],CI:[18,24],TZ:[30,38],MG:[32,40],UG:[30,38],RW:[32,40],TN:[14,18],LS:[26,32]}[o];if(!D)return M;
 const eu=mkt==='EU',add=eu?(o==='MA'||o==='EG'?-3:4):0;
 M.forEach(x=>{if(x.k==='lcl'||x.k==='fcl'){x.days=Math.max(6,Math.round(rnd(D[0],D[1])+add-(x.k==='fcl'?3:0)))}if(x.k==='air')x.days=Math.round(rnd(4,7))});return M}}
{const _df=destFor;destFor=function(o,mk){if(ORIG[o]&&/^af_/.test(ORIG[o].mk||'')&&mk!=='EU'&&mk!=='rail')return 'USE';return _df(o,mk)}}
/* the Africa Pro plan (same card engine as the other Pro packs) */
HUB.af={n:'Africa Pro',f:'🌍',hero:'af_capetown',office:'office',b:5000,
 cards:[['co','af_capetown','🏢 Open your company','Pick 1 of 14 countries'],['rules','port','📋 What matters','Rules · not allowed · benefits'],['agoa','af_ng','🇺🇸 Buy from Africa','Duty-free to the USA (AGOA)'],['prod','af_cocoa','☕ African products','Coffee, cocoa, shea, argan…'],['ports','port','🚢 Ports & routes','Durban · Mombasa · Lagos · Tema'],['cash',2,'💵 +$5,000','Pro starting money']],
 need:['A company in your African country + a tax number','Certificate of origin to use AGOA for US imports','English labels + FDA rules for food and cosmetics'],
 no:['Claiming AGOA for goods really made in China (transshipment)','Food or cosmetics without FDA registration / listing','Fake “Made in Africa” labels'],
 plus:['AGOA: duty-free to the USA until 31 Dec 2028 (eligible countries)','Coffee, cocoa, shea and argan sell well in the USA','Fast-growing home markets in Africa']};
HUBMAP.af='af';
HUBI.af_agoa={nina:'The US <b>AGOA</b> law lets more than 1,800 products from eligible African countries enter the USA <b>duty-free</b>. It was extended to <b>31 Dec 2028</b>, but the list of countries is checked every year. In the game: Kenya, Ghana, Nigeria, Côte d’Ivoire, Tanzania, Madagascar and Lesotho are in. <b>South Africa and Rwanda</b> are being removed from 1 Jan 2027. <b>Ethiopia and Uganda</b> are not eligible now. Egypt, Morocco and Tunisia are North Africa – not in AGOA, but Morocco has its <b>own free trade deal</b> with the USA.',
 rows:[['US duty with AGOA','0%'],['Valid until','31 Dec 2028'],['Eligible in 2027','31 countries'],['You need','Certificate of origin']],btn:'🇺🇸 Got it',fee:0};
HUBI.af_ports={nina:'By sea to the US East Coast: North Africa is closest (about 2 weeks), West Africa about 3 weeks, East and southern Africa 4–5 weeks. <b>Uganda, Rwanda and Lesotho</b> have no sea – trucks take goods to a port in a neighbour country first. Air freight takes about a week – good for samples.',
 rows:[['🇲🇦 Tanger Med · 🇹🇳 Radès','≈ 2 weeks'],['🇬🇭 Tema · 🇳🇬 Lagos · 🇨🇮 Abidjan','≈ 3 weeks'],['🇪🇬 Alexandria','≈ 3 weeks'],['🇿🇦 Durban (+ 🇱🇸 Lesotho)','≈ 4 weeks'],['🇰🇪 Mombasa (+ 🇺🇬 Uganda)','≈ 4–5 weeks'],['🇹🇿 Dar es Salaam (+ 🇷🇼 Rwanda)','≈ 5 weeks'],['🇪🇹 Djibouti · 🇲🇬 Toamasina','≈ 4–5 weeks']],btn:'🚢 Got it',fee:0};
function afHubC(){const h=hubS('af');if(!AFK[h.form]||!afHasC(AFK[h.form])){const i=AFK.findIndex(afHasC);h.form=i<0?0:i}return AFK[h.form]}
{const _g=hubGo;hubGo=function(i){if(HUBK!=='af')return _g.apply(this,arguments);const H=HUB.af,h=hubS('af'),c=H.cards[i],nx=h.d.findIndex(x=>!x);
 if(!h.d[i]&&i!==nx){toast('🔒 First: '+H.cards[nx][2]);return}
 const a=c[0];if(a==='co')return afCo(i);if(a==='agoa'||a==='ports')return hubInfo(i);if(a!=='prod')return _g.apply(this,arguments);
 hubMark(i);closeM();const md=$('#modal');if(md)md.style.zIndex='';const p=PRODUCTS.filter(x=>x.mk==='af_'+afHubC())[0];
 if(p){S.pwcPref={pid:p.id,qty:300,ship:'sea'};save();setTimeout(()=>{try{bxShopClose()}catch(e){}go('source');startOrder(p.id)},120)}}}
function afCo(i){const h=hubS('af');h._i=i;const c=afHubC(),C=AFC[c],H=HUB.af;const nm=h.nm||(S.brand||'');
 modal(`<div class="hub">${hubTop(hubImg(C.ph),i+1,'🏢 Open your company')}
 <div class="hub-l">Country</div><div class="hub-ch af-cc">${AFK.map((k,j)=>`<b class="${k===c?'on':''} ${afHasC(k)?'':'lk'}" onclick="IA.afPick('${k}')">${AFC[k].f} ${AFC[k].n}<small>${afHasC(k)?AFC[k].co:'🔒 '+bxPrice('af_'+k)}</small></b>`).join('')}</div>
 <div class="hub-nina"><i>👩‍💼</i><span><em class="hub-nm">Nina</em><span>${C.nina}</span></span></div>
 <div class="hub-l">Company name</div><div class="hub-in"><input id="hubNm" maxlength="22" value="${esc(nm)}" placeholder="e.g. Sunny Trade"><span>${C.co}</span></div>
 <div class="hub-l">City</div><div class="hub-ch">${C.cities.map((n,j)=>`<b class="${h.city===j?'on':''}" onclick="IA.afCity(${j})">${n}</b>`).join('')}</div>
 <div class="hub-cost">${C.cost.map(([a,b])=>`<div><span>${a}</span><b>${b}</b></div>`).join('')}<div class="hub-gm"><span>Paid with game money</span><b>−${m(C.fee)}</b></div></div>
 <button class="pri hub-cta" onclick="IA.afCoGo()">✍️ Open my ${C.co}</button>
 <p class="hub-sm">Rules simplified (Dec 2026). Game money only · Not legal, tax or financial advice.</p></div>`)}
function afKeep(){const e=$('#hubNm');if(e)hubS('af').nm=e.value.trim().slice(0,22)}
function afPick(k){afKeep();if(!afHasC(k))return afOffer(k);const h=hubS('af');h.form=AFK.indexOf(k);h.city=0;afCo(h._i)}
function afCity(j){afKeep();hubS('af').city=j;afCo(hubS('af')._i)}
function afCoGo(){afKeep();const h=hubS('af'),i=h._i,c=afHubC(),C=AFC[c];const nm=(h.nm||'').replace(/\s+(ltd|limited|llc|sarl|\(pty\)\s*ltd|pty\.?\s*ltd)\.?$/i,'').trim();
 if(nm.length<2){toast('✍️ Type a name first');const e=$('#hubNm');if(e)e.focus();return}
 if(S.cash<C.fee){toast('Not enough money');return}
 S.cash-=C.fee;S.profit-=C.fee;const city=C.cities[h.city]||C.cities[0];h.nm=nm;h.cc=c;S.afCo={c,nm,city};h.d[i]=true;save();try{log(`${C.f} ${nm} ${C.co} opened in ${city}`)}catch(e){}
 modal(`<div class="hub hub-cert"><div class="pw-conf">${pwConf()}</div><div class="hub-cc"><div class="hub-ph" style="background-image:${hubImg(C.ph)}"></div>
 <div class="hub-k">✓ COMPANY OPENED</div><h3><span>${esc(nm)}</span> <span>${C.co}</span></h3><p>${esc(city)}, ${C.n}</p><div class="hub-stamp">${C.f} <span>REGISTERED</span></div></div>
 <button class="pri hub-cta" onclick="IA.hubBack()"><span>✓ Back to my plan</span> · ${hubN('af')}/${HUB.af.cards.length}</button></div>`);try{render()}catch(e){}}
/* offer screen: whole Africa $14.99 or one country $3.99 */
function afOffer(sel){const all=!!OWN.af;
 modal(`<div class="ro ro-hub af-of"><div class="ro-ban"><div class="af-ob" style="background-image:linear-gradient(180deg,#0b163000 30%,#0b1630f2),url(${PWCP.af_capetown})"><div class="af-om">${afSvg(92,100)}</div><div class="af-ot"><small>🌍 COUNTRY PRO</small><b>Africa <em>Pro</em></b><span>14 countries · one unlock</span></div></div><div class="ro-price">${bxPrice('af')}</div></div>
 ${all?'':`<button class="bx-gold ro-buy" onclick="IA.bxBuy('af')">🔓 <span>Unlock all 14 countries ·</span> ${bxPrice('af')}<small class="bx-bt">one-time · no subscription</small></button>`}
 <h3 class="ro-h">🏳️ Or just one country · ${bxPrice('af_za')}</h3>
 <div class="af-og">${AFK.map(k=>{const own=afHasC(k);return `<div class="af-oc ${sel===k?'sel':''}" style="background-image:linear-gradient(180deg,#0b163000 35%,#0b1630f0),url(${PWCP[AFC[k].ph]})" onclick="${own?`IA.closeM();IA.hubOpen('af')`:`IA.bxBuy('af_${k}')`}"><b>${AFC[k].f} ${AFC[k].n}</b><span>${own?'✓ Unlocked':bxPrice('af_'+k)}</span></div>`}).join('')}</div>
 <h3 class="ro-h">📋 Your plan after unlock</h3>
 <div class="hub-g ro-g">${HUB.af.cards.map((c,i)=>`<div class="hub-c" style="background-image:${hubImg(c[1])}"><span class="hub-n">${i+1}</span><div><b>${c[2]}</b><small>${c[3]}</small></div></div>`).join('')}</div>
 <div class="ro-sticky">${all?'':`<button class="bx-gold ro-buy" onclick="IA.bxBuy('af')">🔓 <span>Unlock Africa Pro ·</span> ${bxPrice('af')}</button>`}<button class="ro-not" onclick="IA.closeM()">Not now</button></div>
 <p class="mut bx-disc">A learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.</p></div>`)}
/* after purchase → plan */
{const _b=bxGrant;bxGrant=function(k,silent){const was=afAny();const r=_b.apply(this,arguments);
 if(k==='af'||/^af_/.test(k)){if(k==='af'){AFK.forEach(c=>OWN['af_'+c]=true);saveOwn()}
  if(!silent){closeM();try{bxShopClose()}catch(e){}setTimeout(()=>{const h=hubS('af');if(k!=='af')h.form=AFK.indexOf(k.slice(3));hubOpen('af',!was)},250)}try{bxStars()}catch(e){}}
 return r}}
/* map star (replaces the "SOON" marker) + Shop card */
function afOpen(){if(afAny())return hubOpen('af');afOffer()}
function afMarker(){const g=$('#bxStars');if(!g)return;const old=g.querySelector('.bx-star.af');if(old)old.remove();
 const [x,y]=cnP(21,4),own=afAny();
 g.insertAdjacentHTML('beforeend',`<g class="bx-star af${own?' own':''}" data-x="${x}" data-y="${y}" data-k="af"><circle r="21" class="af-ring"/><circle r="17" class="bxs-c af-c"/><text y="6.5" class="bxs-i">🌍</text><g transform="translate(0,30)"><rect x="-60" y="-9" width="120" height="17" rx="8.5" class="bxs-p"/><text y="3.5" class="bxs-t">${own?'Africa Pro · ▶ Play':'NEW · Africa Pro · '+bxPrice('af')}</text></g></g>`)}
function afCard(){const own=afAny();return `<div class="af-card" onclick="IA.bxShopClose();IA.afOpen()"><div class="af-cp" style="background-image:linear-gradient(90deg,#0b1630e6 0%,#0b163066 60%,#0b163000),url(${PWCP.af_capetown})"><span class="af-badge" style="position:static;align-self:flex-start">${own?'✓ UNLOCKED':'NEW'}</span><b>🌍 Africa Pro</b><small>14 countries · ${bxPrice('af')} · or one country ${bxPrice('af_za')}</small></div><span class="af-cb">${own?'▶':'🔓 '+bxPrice('af')}</span></div>`}
/* Source list: Africa products are locked until the country is unlocked */
{const _so=startOrder;startOrder=function(pid){const p=P(pid);if(p&&/^af_/.test(p.mk||'')&&!afHasC(p.mk.slice(3)))return afOffer(p.mk.slice(3));return _so.apply(this,arguments)}}
