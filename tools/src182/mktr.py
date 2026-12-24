import json,re
K=json.load(open('tr/keys.json'));EN=json.load(open('tr/en.json'))
L={}
for f in ['b1','b2','b3','b4','b5']:L.update(json.load(open(f'tr/{f}.json')))
print(len(L),sorted(L))
M={0:0,3:1,4:2,6:3,7:4,9:5,10:6,13:8,14:9,15:10,16:11,17:12,18:13,19:14,20:15,21:16,38:33,40:34,42:35,44:36}
for i in range(22,32):M[i]=i-5
for i in range(32,38):M[i]=i-5
for i in range(46,57):M[i]=i-9
for i in range(57,61):M[i]=i-9
for i in range(61,65):M[i]=i-9
M[65]=56
for i in range(66,78):M[i]=i-9
D={1:('🦐 ',0),2:('⭐ ',0),5:('🦐 ',2),8:('🦐 ',5),11:('🦐 ',7),12:('🐟 ',8),39:('🦐 ',33),41:('🐟 ',34),43:('🐠 ',35),45:('🍣 ',36)}
assert len(M)+len(D)==len(K),(len(M),len(D),len(K))
# sanity: EN mapping reproduces keys
def tx(lang,i):
  t=lang['t']
  if i in M:return t[M[i]]
  p,j=D[i];return p+t[j]
for i in range(len(K)):assert tx(EN,i)==K[i],(i,tx(EN,i),K[i])
bad=0;X={}
for l,d in L.items():
  assert len(d['t'])==69 and len(d['bst'])==9 and len(d['req'])==4,(l,len(d['t']),len(d['bst']),len(d['req']))
  X[l]={}
  for i,k in enumerate(K):
    v=tx(d,i);ph=sorted(re.findall(r'#\d',k));pv=sorted(re.findall(r'#\d',v))
    if ph!=pv:print('PH',l,i,k,'|',v);bad+=1
    X[l][k]=v
print('bad',bad)
BK=['mk_sea','mk_sea_d','mk_sea_h','mk_sea_nt','mk_sea_n0','mk_sea_n1','mk_sea_n2','mk_sea_n3','mk_sea_n4']
BST={k:{'en':EN['bst'][i],**{l:L[l]['bst'][i] for l in L}} for i,k in enumerate(BK)}
R={l:L[l]['req'] for l in L}
js='/* 1.8.2 Seafood Pro translations (30 languages) */\n'
js+='{const X='+json.dumps(X,ensure_ascii=False)+';for(const l in X)TXD[l]=Object.assign(TXD[l]||{},X[l]);}\n'
js+='{const X='+json.dumps(R,ensure_ascii=False)+',EN='+json.dumps(EN['req'],ensure_ascii=False)+';TRK.push("r_HACCP","r_SIMP","r_MMPA","r_COLD");for(const l in TRD)TRD[l].push(...(X[l]||EN));}\n'
open('sea_tr.js','w').write(js)
open('sea_bst.js','w').write('Object.assign(BST,'+json.dumps(BST,ensure_ascii=False)+');')
print('ok',len(js))
