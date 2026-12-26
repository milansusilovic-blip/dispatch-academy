import json,re,os,sys
en=json.load(open('/home/claude/eu183/en_master.json'))
s=open('/home/claude/eu183/eu183.js').read()
i=s.index('Object.assign(BST,');j=s.index(');',i);bst=json.loads(s[i+18:j])
L=['ar','bg','bn','de','el','es','fil','fr','hi','hu','id','it','ja','kk','ko','mk','pl','pt','ro','ru','sq','sr','sw','th','tr','uk','ur','uz','vi','zh']
X={};B={};bad=0;have=[]
for l in L:
  f=f'/home/claude/eu183/tr/{l}.txt'
  if not os.path.exists(f):continue
  have.append(l)
  T={}
  for ln in open(f,encoding='utf-8').read().split('\n'):
    if '|' not in ln:continue
    a,b=ln.split('|',1);T[int(a)]=b.strip()
  miss=[k for k in range(len(en)) if k not in T]
  if miss:print(l,'MISSING',miss[:10]);bad+=1
  for k,t in T.items():
    e=en[k]
    ph=lambda x:sorted(re.findall(r'#\d',x))
    if ph(e)!=ph(t):print(l,k,'PH',e,'=>',t);bad+=1
    if '$#' in e and '$#' not in t:print(l,k,'$',t);bad+=1
    X.setdefault(l,{})[e]=t
    if '&amp;' in e:X[l][e.replace('&amp;','&')]=t.replace('&amp;','&')
    elif '&' in e:X[l][e.replace('&','&amp;')]=t.replace('&','&amp;')
    for bk,bv in bst.items():
      if bv['en']==e.replace('&amp;','&'):B.setdefault(bk,{})[l]=t.replace('&amp;','&')
XX=json.load(open('/home/claude/eu183/trx.json'))
for e,d in XX.items():
  for l,t in d.items(): X.setdefault(l,{})[e]=t
js='{const X='+json.dumps(X,ensure_ascii=False)+';for(const l in X)TXD[l]=Object.assign(TXD[l]||{},X[l]);const B='+json.dumps(B,ensure_ascii=False)+';for(const k in B)if(BST[k])Object.assign(BST[k],B[k]);}'
open('/home/claude/eu183/tr183.js','w').write(js)
print('langs',len(have),have,'bad',bad)
