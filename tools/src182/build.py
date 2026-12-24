import base64,json,os,sys
B=open('/home/claude/sea/base181.html').read()
ph={k[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('/home/claude/sea/ph/'+k,'rb').read()).decode() for k in sorted(os.listdir('/home/claude/sea/ph'))}
tr=open('/home/claude/sea/sea_tr.js').read() if os.path.exists('/home/claude/sea/sea_tr.js') else ''
bst=open('/home/claude/sea/sea_bst.js').read() if os.path.exists('/home/claude/sea/sea_bst.js') else 'Object.assign(BST,{"mk_sea":{"en":"Seafood Pro · shrimp, salmon, cod and tuna"},"mk_sea_d":{"en":"Fish farms and fleets → USA · 4 products"},"mk_sea_h":{"en":"Shrimp, salmon, white fish and tuna — Nina explains FDA, SIMP, the cold chain and US tariffs"},"mk_sea_nt":{"en":"Before your first seafood order"},"mk_sea_n0":{"en":"Most fresh and frozen fish and shrimp pay 0% normal duty, but since July 2026 extra US tariffs of 10–12.5% apply to many countries — they can change."},"mk_sea_n1":{"en":"Shrimp from Ecuador, India, Indonesia and Vietnam also pays anti-dumping or subsidy duties."},"mk_sea_n2":{"en":"Shrimp, tuna and Atlantic cod need a SIMP catch report (NOAA). FDA needs prior notice for every food shipment."},"mk_sea_n3":{"en":"The cold chain must never break: frozen at −18 °C, fresh at 0–4 °C. A warm container can be refused at the border."},"mk_sea_n4":{"en":"US stores must show the country of origin and whether the fish is wild or farmed (COOL)."}});'
mod='\n/* ===== 1.8.2 ===== */\nconst SEA_PH='+json.dumps(ph)+';\n'+bst+'\n'+open('/home/claude/sea/sea182.js').read()+'\n'+tr+'\n'+open('/home/claude/sea/upd182.js').read()+'\n'+open('/home/claude/sea/ret182.js').read()+'\n'+(open('/home/claude/sea/ret_tr.js').read() if os.path.exists('/home/claude/sea/ret_tr.js') else '')+'\n'
key='window.IA={abWatch,'
assert B.count(key)==1
out=B.replace(key,mod+key,1)
css=open('/home/claude/sea/sea182.css').read()
i=out.rfind('</style>');out=out[:i]+css+out[i:]
open('/home/claude/sea/index-1.8.2.html','w').write(out)
print('ok',len(out))
