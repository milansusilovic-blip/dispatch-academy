import json,base64,os
J=lambda o:json.dumps(o,ensure_ascii=False)
PH='/home/claude/eu183/ph/'
photos={'e3_'+k[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open(PH+k,'rb').read()).decode() for k in sorted(os.listdir(PH)) if k.endswith('.jpg') and k not in ('br_hero.jpg','coffee.jpg','chi.jpg')}

HAM=[9.97,53.54]
# key, code, name, flagcode, emoji, fac, port, air, portName, airName, group, price, bonus, hero, cardImgs, products, notes, need, no, plus, title line, prod days
C=[
 dict(k='mk_ipt',o='PB',n='Portugal · cork, sardines & ceramics',fl='PT',e='🇵🇹',sn='Portugal',fac=[-8.61,41.15],port=[-8.7,41.18],air=[-8.68,41.24],pn='Leixões port (Porto)',an='Porto airport',g='ib',pr='$1.99',b=3000,h='e3_pt_lisbon',ci=['e3_cork','e3_sardines'],
  P=[('ib_cork','Cork wallet · natural cork','🪵',7,34.99,.25,.001,['LABEL'],'Home & gifts',300,.0),('ib_sard','Canned sardines in olive oil (10 cans)','🐟',4.6,24.99,1.4,.002,['FDAF'],'Gourmet & deli',400,.0),('ib_plate','Hand-painted ceramic plates (set of 4)','🍽️',11,49.99,2.4,.008,['FOODC'],'Kitchen',150,.0)],
  N=['Portugal makes half of the world’s cork — light, waterproof and loved as a vegan leather.','Canned fish is food: FDA facility registration, Prior Notice and an English label are needed.','Ceramic plates and cups touch food: a lead and cadmium test is needed in the USA.','US tariff on most EU goods: 15% in total (can change).','Ships go from Porto (Leixões) to New Jersey in about 12 days.'],
  need=['FDA registration + Prior Notice for food','Lead and cadmium test for plates and cups','English label with country of origin'],no=['Food without FDA Prior Notice','Ceramics without a food-contact test','Copies of famous brands'],plus=['Cork is light, natural and vegan','Short trip across the Atlantic','EU players: inside the EU, no customs']),
 dict(k='mk_ies',o='EB',n='Spain · olive oil, saffron & tiles',fl='ES',e='🇪🇸',sn='Spain',fac=[-0.38,39.47],port=[-0.32,39.44],air=[-0.48,39.49],pn='Valencia port',an='Valencia airport',g='ib',pr='$1.99',b=3000,h='e3_es_palma',ci=['e3_oil','e3_pottery'],
  P=[('ib_oil','Extra virgin olive oil 500 ml','🫒',4.2,18.99,.7,.001,['FDAF'],'Gourmet & deli',500,.0),('ib_saff','Spanish saffron 2 g','🌸',3.5,14.99,.05,.0002,['FDAF'],'Gourmet & deli',300,.0),('ib_tile','Painted ceramic tiles (box of 12)','🧱',12,49.99,6,.01,['LABEL'],'Home & gifts',100,.0)],
  N=['Spain is the world’s biggest olive oil producer.','Olive oil and saffron are food: FDA registration, Prior Notice and an English label.','“Extra virgin” must be true — US buyers and labs check it.','US tariff on most EU goods: 15% in total (can change).','Ships go from Valencia through Gibraltar to New Jersey in about 13 days.'],
  need=['FDA registration + Prior Notice for food','English label with nutrition facts','Honest grade on the oil label'],no=['Fake “extra virgin” oil','Food without Prior Notice','Copies of famous brands'],plus=['Olive oil sells all year','Saffron is light and valuable','EU players: inside the EU, no customs']),
 dict(k='mk_cat',o='XA',n='Austria · crystal glass & pumpkin seed oil',fl='AT',e='🇦🇹',sn='Austria',fac=[16.37,48.21],port=HAM,air=[16.57,48.11],pn='Hamburg port (truck from Vienna)',an='Vienna airport',g='ce',pr='$1.99',b=3000,h='e3_at_vienna',ci=['e3_glass','e3_oil'],
  P=[('ce_glass','Crystal wine glasses (set of 4)','🍷',14,59.99,1.6,.008,['FOODC'],'Kitchen',150,.0),('ce_pump','Styrian pumpkin seed oil 250 ml','🎃',5,22.99,.45,.001,['FDAF'],'Gourmet & deli',300,.0)],
  N=['Austria has no sea: goods go by truck to Hamburg (about 2 days), then by ship.','Glasses touch drinks: a lead test (food contact) is needed.','Pumpkin seed oil is food: FDA registration and Prior Notice.','US tariff on most EU goods: 15% in total (can change).','Hamburg → New York by ship: about 11 days.'],
  need=['Truck to Hamburg, then ship','Food-contact test for glasses','FDA Prior Notice for food'],no=['Glass without safe packing','Food without Prior Notice','Copies of famous crystal brands'],plus=['Fine glass is a classic gift','Pumpkin seed oil is a rare product','EU players: inside the EU, no customs']),
 dict(k='mk_chu',o='XH',n='Hungary · paprika, porcelain & wine',fl='HU',e='🇭🇺',sn='Hungary',fac=[19.04,47.5],port=HAM,air=[19.26,47.43],pn='Hamburg port (truck from Budapest)',an='Budapest airport',g='ce',pr='$1.99',b=3000,h='e3_hu_danube',ci=['e3_paprika','e3_pottery'],
  P=[('ce_papr','Sweet Hungarian paprika 250 g','🌶️',2.1,11.99,.3,.0006,['FDAF','AFLA'],'Gourmet & deli',600,.0),('ce_porc','Painted porcelain coffee set','☕',18,69.99,2.2,.01,['FOODC'],'Kitchen',100,.0),('ce_wine','Tokaji sweet wine 500 ml','🍷',9,34.99,1.1,.002,['FDAF','TTB'],'Gourmet & deli',200,.0)],
  N=['Spices are lab-tested in the USA for aflatoxin and lead — bad paprika is refused.','Porcelain cups and plates need a lead and cadmium test.','Wine needs a TTB label approval (COLA) and a US importer permit.','US tariff on most EU goods: 15% in total (can change).','Truck to Hamburg, then ship to New York — about 13 days.'],
  need=['Lab test for spices (aflatoxin, lead)','TTB label + importer permit for wine','Food-contact test for porcelain'],no=['Paprika without a lab test','Wine without TTB approval','Copies of famous brands'],plus=['Paprika is Hungary’s famous spice','Tokaji is a world-famous sweet wine','EU players: inside the EU, no customs']),
 dict(k='mk_csk',o='XK',n='Slovakia · wooden toys & glass',fl='SK',e='🇸🇰',sn='Slovakia',fac=[17.11,48.15],port=HAM,air=[17.21,48.17],pn='Hamburg port (truck from Bratislava)',an='Bratislava airport',g='ce',pr='$1.99',b=3000,h='e3_sk_flag',ci=['e3_pottery','e3_glass'],
  P=[('ce_toy','Wooden toy train set','🚂',6,29.99,.9,.006,['CPC'],'Toys',200,.0),('ce_vase','Hand-blown glass vase','🏺',8,34.99,1.2,.008,['LABEL'],'Home & gifts',150,.0)],
  N=['Toys for kids under 12 need a lab test and a Children’s Product Certificate (CPC).','Small parts are not allowed in toys for kids under 3.','Glass must be packed well — breakage is your loss.','US tariff on most EU goods: 15% in total (can change).','Truck to Hamburg, then ship to New York — about 13 days.'],
  need=['Lab test + CPC for toys','Age warning on the toy box','Good packing for glass'],no=['Toys without a lab test','Small parts for kids under 3','Copies of famous toy brands'],plus=['Wooden toys are loved by US parents','Short truck trip to Hamburg','EU players: inside the EU, no customs']),
 dict(k='mk_ccz',o='XZ',n='Czechia · glass ornaments & crystal',fl='CZ',e='🇨🇿',sn='Czechia',fac=[14.42,50.08],port=HAM,air=[14.26,50.1],pn='Hamburg port (truck from Prague)',an='Prague airport',g='ce',pr='$1.99',b=3000,h='e3_cz_prague',ci=['e3_glass','e3_cz_prague'],
  P=[('ce_orn','Hand-painted glass ornaments (6)','🎄',5,24.99,.4,.004,['LABEL'],'Home & gifts',300,.0),('ce_crys','Cut crystal bowl','💎',16,64.99,1.5,.006,['FOODC'],'Kitchen',100,.0)],
  N=['Czech glass ornaments sell best from September to December.','A crystal bowl for food needs a lead test (food contact).','Ornaments are not toys — label them “not for children”.','US tariff on most EU goods: 15% in total (can change).','Truck to Hamburg, then ship to New York — about 12 days.'],
  need=['Food-contact test for crystal bowls','“Not a toy” label on ornaments','Good packing for glass'],no=['Crystal for food without a test','Ornaments sold as toys','Copies of famous brands'],plus=['Christmas season sells a lot','Bohemian glass has a famous name','EU players: inside the EU, no customs']),
 dict(k='mk_cpl',o='XP',n='Poland · amber, pottery & cosmetics',fl='PL',e='🇵🇱',sn='Poland',fac=[18.65,54.35],port=[18.68,54.4],air=[18.47,54.38],pn='Gdańsk port',an='Gdańsk airport',g='ce',pr='$1.99',b=3000,h='e3_pl_gdansk',ci=['e3_pottery','e3_pl_gdansk'],
  P=[('ce_amb','Baltic amber pendant','🟠',12,49.99,.05,.0002,['LABEL'],'Jewelry',200,.0),('ce_mug','Hand-painted stoneware mugs (2)','☕',6,27.99,.9,.004,['FOODC'],'Kitchen',200,.0),('ce_cream','Face cream · your own brand','🧴',4,21.99,.15,.0004,['MOCRA'],'Beauty',300,.0)],
  N=['Gdańsk is the amber capital — real Baltic amber needs an honest label.','Mugs touch drinks: a lead and cadmium test is needed.','Cosmetics need FDA facility registration and product listing (MoCRA).','US tariff on most EU goods: 15% in total (can change).','Ships go from Gdańsk to New York in about 14 days.'],
  need=['FDA listing for cosmetics (MoCRA)','Lead test for mugs','Honest “real amber” label'],no=['Plastic sold as amber','Cosmetics without FDA listing','Copies of famous brands'],plus=['Amber is light and valuable','Gdańsk has its own sea port','EU players: inside the EU, no customs']),
 dict(k='mk_ocn',o='OC',n='China · tents & backpacks',fl='CN',e='🇨🇳',sn='China',fac=[118.09,24.48],port=[118.07,24.45],air=[118.13,24.54],pn='Xiamen port',an='Xiamen airport',g='od',pr='$2.99',b=4000,h='e3_tent',ci=['e3_tent','e3_hikers'],
  P=[('od_tent','2-person hiking tent','⛺',22,119.99,2.4,.012,['FLAM','LABEL'],'Outdoor',200,.0),('od_pack','40 L hiking backpack','🎒',14,79.99,1.1,.01,['LABEL'],'Outdoor',200,.0)],
  N=['Tents sold in some US states need a fire test and a warning label (CPAI-84).','Backpacks need a label with fibers and country of origin.','China pays extra US tariffs on top of normal duty (can change).','Hiking gear sells best from April to September.','Sell under your own outdoor brand — no copies of famous brands.'],
  need=['Fire test + warning label for tents','Label with fibers and origin','Your own brand and logo'],no=['Copies of famous outdoor brands','Tents without a fire label','Forced-labor cotton (UFLPA)'],plus=['Big factories, low prices','Hiking gear sells all summer','Fast ships to California']),
 dict(k='mk_ovn',o='OV',n='Vietnam · rain jackets & down jackets',fl='VN',e='🇻🇳',sn='Vietnam',fac=[106.7,10.8],port=[106.77,10.76],air=[106.66,10.82],pn='Ho Chi Minh City port',an='Ho Chi Minh City airport',g='od',pr='$2.99',b=4000,h='e3_hikers',ci=['e3_hikers','e3_ski_slope'],
  P=[('od_shell','Waterproof rain jacket','🧥',18,129.99,.6,.004,['LABEL','PFAS'],'Outdoor',200,.0),('od_down','Down jacket','🧥',28,189.99,.8,.008,['LABEL','DOWN'],'Outdoor',150,.0)],
  N=['Down jackets must show the real fill (down %) on the label.','Several US states (like California and New York) ban PFAS rain coatings in clothing.','Every jacket needs fiber, care and origin labels (FTC).','Ski jackets sell best from November to February.','Sell under your own outdoor brand — no copies of famous brands.'],
  need=['Real down % on the label','PFAS-free rain coating','Fiber + care + origin label'],no=['Fake down claims','PFAS coatings in banned states','Copies of famous outdoor brands'],plus=['Vietnam is a top jacket maker','Winter sells jackets fast','Ships to California']),
 dict(pin=[11.6,44.2],k='mk_oit',o='OI',n='Italy · ski boots & mountain boots',fl='IT',e='🇮🇹',sn='Italy',fac=[12.04,45.78],port=None,air=[12.35,45.5],pn='',an='Venice airport',g='od',pr='$2.99',b=4000,h='e3_dolomites',ci=['e3_ski_slope','e3_hikers'],
  P=[('od_sboot','Ski boots · your own brand','⛷️',95,329.99,2.2,.02,['LABEL'],'Outdoor',100,.0),('od_mboot','Leather mountain boots','🥾',60,219.99,1.6,.012,['LABEL'],'Outdoor',150,.0)],
  N=['Montebelluna near the Dolomites is the world capital of ski boots.','Shoes need a label with upper, lining and sole materials and the country of origin.','Ski boots sell best from November to February, mountain boots in summer.','US tariff on most EU goods: 15% in total (can change).','Sell under your own brand — no copies of famous brands.'],
  need=['Shoe material + origin label','Your own brand','Sizes in US and EU numbers'],no=['Copies of famous ski brands','Wrong material claims','Unlabelled shoes'],plus=['World-famous boot makers','Winter and summer products','EU players: inside the EU, no customs']),
 dict(pin=[14.2,47.9],k='mk_oat',o='OA',n='Austria · skis & helmets',fl='AT',e='🇦🇹',sn='Austria',fac=[11.4,47.26],port=HAM,air=[11.34,47.26],pn='Hamburg port (truck from Tyrol)',an='Innsbruck airport',g='od',pr='$2.99',b=4000,h='e3_ski_slope',ci=['e3_ski_slope','e3_dolomites'],
  P=[('od_ski','All-mountain skis · your own brand','🎿',120,449.99,4.5,.03,['LABEL'],'Outdoor',60,.0),('od_helm','Ski helmet','⛑️',25,99.99,.6,.012,['HELM'],'Outdoor',150,.0)],
  N=['Tyrol in the Alps has some of the world’s best ski makers.','Ski helmets should pass a safety test (ASTM F2040 or EN 1077) — stores ask for it.','Skis are long: they go by truck to Hamburg, then by ship.','US tariff on most EU goods: 15% in total (can change).','Skis sell best from October to February.'],
  need=['Safety test for helmets','Truck to Hamburg, then ship','Your own brand'],no=['Helmets without a safety test','Copies of famous ski brands','Skis sold in summer at full price'],plus=['Alpine skis have a great name','Big price per pair','EU players: inside the EU, no customs']),
 dict(k='mk_ono',o='ON',n='Norway · merino base layers & wool',fl='NO',e='🇳🇴',sn='Norway',fac=[10.75,59.91],port=[10.74,59.9],air=[11.1,60.19],pn='Oslo port',an='Oslo airport',g='od',pr='$2.99',b=4000,h='e3_wool',ci=['e3_wool','e3_ski_slope'],
  P=[('od_merino','Merino wool base layer','🧶',16,79.99,.3,.002,['LABEL'],'Outdoor',200,.0),('od_sweat','Norwegian wool sweater','🧥',30,149.99,.7,.004,['LABEL'],'Outdoor',150,.0)],
  N=['Wool clothing must say what it is made of — “100% merino” only if it is true (Wool Act).','Norway is not in the EU: goods pay EU customs for EU players.','US tariff on goods from Norway: about 15% in total (can change).','Wool sells best from October to March.','Ships go from Oslo to New York in about 12 days.'],
  need=['Honest wool % on the label','Care label (wash and dry)','Your own brand'],no=['Fake “100% merino” claims','Copies of famous brands','Unlabelled clothes'],plus=['Norway is famous for wool','Light products, cheap to ship','Sells all winter']),
]
G={'ib':dict(n='Iberia Pro',sub='Portugal and Spain · tap a country to see what it offers and its rules',all='mk_iball',allid='pd_ib_all',allpr='$2.99',save='Save 25%',col='#f2a33a',col2='#b36b00',star=(-5.6,39.9),ic='🇵🇹',lab='Iberia',fit=[[-10,36],[3.5,44]]),
   'ce':dict(n='Central Europe',sub='5 countries · trucks go to Hamburg or Gdańsk, then ships',all='mk_ceall',allid='pd_ce_all',allpr='$6.99',save='Save 30%',col='#7c8cff',col2='#3b48c9',star=(17.6,49.4),ic='🇪🇺',lab='Central Europe',fit=[[8,45.5],[24,55.5]]),
   'od':dict(n='Outdoor & Ski industry',sub='Where gear is made · ❄️ where people ski',all='mk_odall',allid='pd_od_all',allpr='$9.99',save='Save 33%',col='#4cc9f0',col2='#0a6f99',star=(-41,72.5),ic='🏔️',lab='Outdoor & Ski',fit=[[-12,8],[125,64]])}
SNOW=[[-106.8,39.6,'Colorado'],[-111.6,40.6,'Utah'],[-72.8,44.1,'Vermont'],[-122.9,50.1,'Whistler'],[6.6,45.6,'Alps'],[7.4,62.4,'Norway'],[142.9,43.0,'Hokkaido']]
ROUTE_HAM=[[9.9,53.6],[8.8,53.95],[7,54.1],[4,52.8],[1.5,51],[-2.5,49.9],[-5.5,49.2],[-40,44],[-73.7,40.3]]
ROUTE_GDN=[[18.7,54.45],[16,55],[14.5,55.2],[12.8,55.9],[11,57.8],[8,57.6],[4,55],[3,52.5],[1.5,51],[-5,49.5],[-30,45],[-55,42],[-73.7,40.3]]
ROUTE_OSL=[[10.6,59.6],[10.5,58.9],[9,57.9],[7,57.6],[4,55],[3,52.5],[1.5,51],[-2.5,49.9],[-5.5,49.2],[-40,44],[-73.7,40.3]]
TRK={'XA':[[16.37,48.21],[14.3,48.3],[12.1,49],[10.5,50.6]],'XH':[[19.04,47.5],[16.37,48.21],[14.3,48.3],[12.1,49],[10.5,50.6]],'XK':[[17.11,48.15],[16.37,48.21],[14.3,48.3],[12.1,49],[10.5,50.6]],'XZ':[[14.42,50.08],[12.4,50.3],[10.5,50.6]],'XP':[[18.65,54.35],[16.9,52.4],[14.5,52.3],[12,51.3],[10.5,50.6]],'PB':[[-8.61,41.15],[-3.7,40.4],[-0.58,44.84],[2.35,48.86],[8.68,50.1]],'EB':[[-0.38,39.47],[0.8,41.6],[2.8,42.4],[3.9,43.6],[4.8,45.7],[6,47.2],[7.6,48.6],[10.5,50.6]],'OI':[[12.04,45.78],[11.3,46.5],[11.5,47.3],[11.58,48.14]],'OA':[[11.4,47.26],[11.58,48.14],[10.5,50.6]]}
EUC=['PB','EB','XA','XH','XK','XZ','XP','OI','OA']

FLAGS={'AT':'<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#c8102e"/><rect y="6.67" width="30" height="6.67" fill="#fff"/></svg>',
 'HU':'<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#436f4d"/><rect width="30" height="13.33" fill="#fff"/><rect width="30" height="6.67" fill="#cd2a3e"/></svg>',
 'SK':'<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#ee1c25"/><rect width="30" height="13.33" fill="#0b4ea2"/><rect width="30" height="6.67" fill="#fff"/><path d="M6 4h7v6c0 3-3.5 5-3.5 5S6 13 6 10z" fill="#ee1c25" stroke="#fff" stroke-width=".8"/><path d="M9.5 6v7M7.6 8h3.8M8 10h3" stroke="#fff" stroke-width=".9"/></svg>',
 'CZ':'<svg class="flg" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#d7141a"/><rect width="30" height="10" fill="#fff"/><path d="M0 0l15 10L0 20z" fill="#11457e"/></svg>'}

out=['/* ===== 1.8.3: Iberia Pro · Central Europe · Outdoor & Ski (blue star on Greenland) · Brazil Pro · News ===== */']
out.append('const E3_PH='+J(photos)+';')
out.append("(function(){const B=(s)=>{try{if(typeof s!=='string'||s.slice(0,11)!=='data:image/')return s;const i=s.indexOf(',');const mt=s.slice(5,s.indexOf(';'));const bin=atob(s.slice(i+1));const u=new Uint8Array(bin.length);for(let k=0;k<bin.length;k++)u[k]=bin.charCodeAt(k);const url=URL.createObjectURL(new Blob([u],{type:mt}));const im=new Image();im.src=url;if(im.decode)im.decode().catch(()=>{});(window.__pdImgKeep=window.__pdImgKeep||[]).push(im);return url}catch(e){return s}};for(const k in E3_PH)PWCP[k]=B(E3_PH[k])})();")
for k,v in FLAGS.items(): out.append(f"if(!FL.{k})FL.{k}={J(v)};")
orig={};portn={};airn={}
for c in C:
    port='ORIG.IT.port' if c['port'] is None else J(c['port'])
    out.append(f"ORIG.{c['o']}={{n:{J(c['n'])},f:FL.{c['fl']},fac:{J(c['fac'])},port:{port},air:{J(c['air'])},prod:{14 if c['g']!='od' else 18},mk:{J(c['k'])}}};")
    portn[c['o']]=c['pn'] or 'Venice port'; airn[c['o']]=c['an']
out.append('Object.assign(PORTN,'+J(portn)+');Object.assign(AIRN,'+J(airn)+');')
out.append('EU_ORIG.push('+','.join(J(x) for x in EUC)+');')
out.append('Object.assign(TRUCK_EU,'+J(TRK)+');')
out.append("(()=>{const H="+J(ROUTE_HAM)+",GD="+J(ROUTE_GDN)+",OS="+J(ROUTE_OSL)+";SEA.PB_USE=SEA.PT_USE||SEA.FP_USE;SEA.EB_USE=SEA.FE_USE;['XA','XH','XK','XZ','OA'].forEach(o=>SEA[o+'_USE']=H);SEA.XP_USE=GD;SEA.ON_USE=OS;SEA.OI_USE=SEA.IT_USE||SEA.FI_USE;SEA.OC_USW=SEA.CN_USW;SEA.OC_USE=SEA.CN_USE||SEA.CN_USW;SEA.OV_USW=SEA.VN_USW||SEA.CN_USW;SEA.OV_USE=SEA.VN_USE||SEA.OV_USW;SEA.OC_DE=SEA.CN_DE;SEA.OV_DE=SEA.VN_DE||SEA.CN_DE;SEA.ON_DE=[[10.6,59.6],[10.5,58.9],[9.5,57.5],[8.6,55.5],[8.3,54.2]];['PB','EB','XA','XH','XK','XZ','XP','OI','OA'].forEach(o=>{if(!SEA[o+'_DE'])SEA[o+'_DE']=SEA.IY_DE||SEA.FE_DE})})();")
E3MOD={c['o']:('CN' if c['o']=='OC' else 'VN' if c['o']=='OV' else 'IT') for c in C}
out.append('const E3MOD='+J(E3MOD)+',E3EU15='+J(EUC+['ON'])+';')
# BXI
bxi={c['k']:dict(id='pd_'+c['k'][3:]+'_'+c['g'],price=c['pr'],sec='markets',ic=c['e']) for c in C}
for g,v in G.items(): bxi[v['all']]=dict(id=v['allid'],price=v['allpr'],sec='markets',ic=v['ic'])
out.append('Object.assign(BXI,'+J(bxi)+');')
out.append("Object.assign(REQS,{AFLA:'spice lab test',TTB:'TTB wine label',PFAS:'PFAS-free',DOWN:'down label',HELM:'helmet test'});")
out.append("Object.assign(REQ,{AFLA:{n:'Lab test: aflatoxin and lead (spices, nuts)',c:220,crit:true,t:'Labs check spices and nuts for aflatoxin and lead — in the USA (FDA) and in the EU. A bad batch is refused at the border.',sr:'Laboratorije i FDA u SAD proveravaju začine na aflatoksin i olovo. Loša tura se vraća sa granice.'},TTB:{n:'TTB label approval (COLA) + importer permit',c:350,crit:true,t:'Wine and spirits need a label approved by TTB and an importer with a federal permit.',sr:'Vino i žestoka pića traže etiketu koju odobrava TTB i uvoznika sa saveznom dozvolom.'},PFAS:{n:'PFAS-free rain coating',c:120,crit:true,t:'Several US states, like California and New York, ban PFAS chemicals in clothing. Choose a PFAS-free coating.',sr:'Više američkih država, kao Kalifornija i Njujork, zabranjuje PFAS hemikalije u odeći. Izaberi premaz bez PFAS-a.'},DOWN:{n:'Down label: real fill %',c:80,crit:true,t:'Down products must show the true down and feather content. Fake claims are punished by the FTC.',sr:'Perjani proizvodi moraju da pokažu pravi udeo paperja. Lažne tvrdnje FTC kažnjava.'},HELM:{n:'Helmet safety test (ASTM F2040 / EN 1077)',c:400,crit:true,t:'Ski helmets should pass a recognised safety test. Stores and buyers ask for the report.',sr:'Ski kacige treba da prođu priznat test bezbednosti. Prodavnice i kupci traže izveštaj.'}});")
prods=[]
for c in C:
    for (pid,n,e,src,p,w,v,req,cat,moq,mfn) in c['P']:
        prods.append(dict(id=pid,n=n,e=e,src={c['o']:src},w=w,v=v,p=p,d=40,mfn=mfn if mfn else (.06 if c['g']=='od' else .03),c301=0,eu=.04,req=req,fee=round(p*.15,1),cat=cat,mk=c['k'],moq=moq))
out.append('PRODUCTS.push(...'+J(prods)+');')
out.append('P17.push('+','.join(J(c['k']) for c in C)+');')
for c in C:
    k=c['k']
    out.append(f"P17HERO.{k}=[{J(c['h'])},{J(c['ci'][0])},{J(c['ci'][1])}];")
    P0,P1=c['P'][0],c['P'][1]
    out.append(f"PWCD.{k}={{m:{J(c['o'])},n:{J(c['sn']+' · '+G[c['g']]['lab'])},f:{J(c['e'])},h:{J(c['h'])},b:{c['b']},ty:'mk',cta:'Order my first product',c:[[{J(c['ci'][0])},{J(P0[2]+' '+P0[1].split(' (')[0])},{J('Buy $'+str(P0[3])+' → sells $'+str(P0[4]))}],[{J(c['ci'][1])},{J(P1[2]+' '+P1[1].split(' (')[0])},{J('Buy $'+str(P1[3])+' → sells $'+str(P1[4]))}]]}};")
    tiles=[[x[2],x[1].split(' (')[0].split(' · ')[0],'Buy $'+str(x[3])+' → sells $'+str(x[4])] for x in c['P']][:3]
    while len(tiles)<3: tiles.append(['📋','Real 2026 rules','Nina explains them'])
    tiles+= [['🚢','To the USA',(c['pn'] or 'Venice port')],['📋','Real rules','FDA · labels · tariffs'],['💵','+$'+format(c['b'],','),'Starting money']]
    out.append(f"MKO.{k}={{o:{J(c['o'])},vb:[0,0,60,30],city:'',port:'',ic:{J(c['e'])},t:{J(c['n'])},tiles:{J(tiles)}}};")
    out.append(f"PWCT.{k}={J('<em>'+c['sn']+'</em> · '+c['n'].split(' · ')[1]+'<br>– sold in the USA')};")
    out.append(f"HUB.{k}={{n:{J(c['sn'])},f:{J(c['e'])},hero:{J(c['h'])},b:{c['b']},mk:1,cards:[['rules',{J(c['ci'][0])},'📋 What matters','Rules · not allowed · benefits'],['prod',{J(c['ci'][1])},{J(P0[2]+' '+P0[1].split(' (')[0])},{J(c['pn'] or 'Venice port')}],['cash',2,{J('💵 +$'+format(c['b'],','))},'Starting money']],need:{J(c['need'])},no:{J(c['no'])},plus:{J(c['plus'])}}};")
    out.append(f"try{{HUBMAP.{k}={J(k)}}}catch(e){{}}")
bst={}
for c in C:
    k=c['k'];bst[k]={'en':c['n']};bst[k+'_d']={'en':'New pin on the map · '+str(len(c['P']))+' products'};bst[k+'_h']={'en':c['n'].split(' · ')[1].capitalize()+' — Nina explains the real US rules'};bst[k+'_nt']={'en':'Before your first order from '+c['sn']}
    for i,t in enumerate(c['N']): bst[k+'_n'+str(i)]={'en':t}
for g,v in G.items():
    bst[v['all']]={'en':{'ib':'Iberia Pro · both countries','ce':'All of Central Europe · 5 countries','od':'All outdoor countries · 5'}[g]};bst[v['all']+'_d']={'en':'Every country in '+v['n']+', one price'};bst[v['all']+'_h']={'en':v['sub']}
out.append('Object.assign(BST,'+J(bst)+');')
out.append('try{TP_BX.push('+','.join(J(c['k']) for c in C)+','+','.join(J(v['all']) for v in G.values())+')}catch(e){}')
GJ={g:dict(n=v['n'],sub=v['sub'],all=v['all'],save=v['save'],col=v['col'],col2=v['col2'],fit=v['fit'],keys=[c['k'] for c in C if c['g']==g],pins=[[c['k'],c.get('pin',c['fac'])[0],c.get('pin',c['fac'])[1],c['e'],c['sn'],c['fl']] for c in C if c['g']==g],names=sorted({c['sn'] for c in C if c['g']==g})) for g,v in G.items()}
out.append('const E3G='+J(GJ)+',E3SNOW='+J(SNOW)+';')
for g,v in G.items(): out.append(f"BXMK.push([{J(v['all'])},{v['star'][0]},{v['star'][1]},'§G{g}',{J(v['lab'])}]);")
out.append(open('/home/claude/eu183/eu183_core.js').read());out.append(open('/home/claude/eu183/ch190.js').read());import os;os.path.exists('/home/claude/eu183/tr183.js') and out.append(open('/home/claude/eu183/tr183.js').read())
open('/home/claude/eu183/eu183.js','w').write('\n'.join(out))
print('ok',sum(len(x) for x in out))
