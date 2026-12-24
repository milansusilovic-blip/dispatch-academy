import re,json
EN=[
"Seafood Pro · shrimp, salmon, cod and tuna",
"🦐 Seafood Pro · shrimp, salmon, cod and tuna",
"⭐ Seafood Pro · shrimp, salmon, cod and tuna",
"<em>Seafood</em> from the world’s fleets<br>– sold in the USA",
"Seafood Pro · fish and shrimp for the USA",
"🦐 Seafood Pro · fish and shrimp for the USA",
"Seafood","Seafood $1",
"🦐 Shrimp","Shrimp","Ecuador · Vietnam","🦐 Shrimp farms","🐟 Fresh salmon","Fresh salmon","Norway · Chile — flown cold","Norway · Chile, by air",
"White fish","Atlantic cod from Iceland","Tuna","Thailand · Vietnam","Cold chain","−18 °C reefer containers",
"FDA prior notice for every shipment","A seafood HACCP check of each supplier","A SIMP catch report for shrimp, tuna and cod","A temperature log for the whole trip",
"Fish from fisheries banned under the MMPA (since 2026)","Seafood that warmed up on the way","A wrong species or wrong country on the label",
"0% normal duty on most fish and shrimp","Shrimp is America’s favorite seafood","Iceland: no extra US tariff in 2026",
"Ecuador · shrimp farms","Vietnam · Mekong seafood","Chile · salmon farms","Norway · salmon farms","Iceland · cod fleet","Thailand · tuna packers",
"Frozen shrimp · 2 lb bag","🦐 Frozen shrimp · 2 lb bag","Fresh salmon fillet · 1 kg","🐟 Fresh salmon fillet · 1 kg","Frozen Atlantic cod fillets · 2 lb","🐠 Frozen Atlantic cod fillets · 2 lb","Frozen yellowfin tuna steaks · 1 kg","🍣 Frozen yellowfin tuna steaks · 1 kg",
"Reefer container · frozen −18 °C","Air freight · frozen","Air freight · cold 0–4 °C","Temperature logger inside","Fresh fish keeps only about 10–14 days",
"Extra US tariff 2026: 12.5% (can change)","Shrimp subsidy duty (CVD) ≈3.8%","Shrimp anti-dumping + subsidy duties ≈8%","FDA prior notice + MMPA check","0% duty + 10% tariff","0% duty · no extra tariff",
"Seafood HACCP check of the supplier","SIMP catch report (NOAA)","MMPA certificate of admissibility","Cold chain: temperature log",
"seafood HACCP","SIMP catch report","MMPA certificate","cold chain log","Verified · HACCP · 9 yrs",
"Guayaquil port","Ho Chi Minh City port","Puerto Montt port","Ålesund port","Reykjavík port","Laem Chabang port","Guayaquil airport","Ho Chi Minh City airport","Santiago airport","Oslo airport","Keflavík airport","Bangkok airport",
]
def k(h):
  i=[0]
  def f(m):i[0]+=1;return '#%d'%i[0]
  return re.sub(r"\d+(?:[.,']\d+)*",f,re.sub(r'\s+',' ',h).strip())
K=[k(x) for x in EN]
assert len(set(K))==len(K),[x for x in K if K.count(x)>1]
json.dump(K,open('tr/keys.json','w'),ensure_ascii=False,indent=0)
for i,x in enumerate(K):print(i,x)
