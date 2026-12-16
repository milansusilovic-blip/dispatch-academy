import json,os,re
D='/home/claude/boost/tr150';keys=json.load(open(D+'/keys.json'))
base=json.load(open('/home/claude/boost/tr140/txd.json'))
ph=lambda s:sorted(re.findall(r'#\d+|@[A-Z]',s));tg=lambda s:sorted(re.findall(r'</?[a-z]+',s))
probs=[];cnt={}
for f in sorted(os.listdir(D)):
  if not f.endswith('.tsv'):continue
  lg=f[:-4];m={}
  for ln in open(D+'/'+f,encoding='utf-8'):
    ln=ln.rstrip('\n')
    if '\t' not in ln:continue
    i,t=ln.split('\t',1)
    try:m[int(i)]=t
    except:pass
  miss=[i for i in range(len(keys)) if i not in m]
  if miss:probs.append(f'{lg} missing {len(miss)} {miss[:6]}')
  d=base.setdefault(lg,{});n=0
  for i,t in m.items():
    if i>=len(keys):continue
    k=keys[i]
    if ph(k)!=ph(t):probs.append(f'{lg}#{i} ph {ph(k)} {ph(t)}');continue
    if tg(k)!=tg(t):probs.append(f'{lg}#{i} tags');continue
    d[k]=t;n+=1
  cnt[lg]=n
json.dump(base,open(D+'/txd_all.json','w'),ensure_ascii=False)
print(cnt);print('\n'.join(probs));print('problems',len(probs))
