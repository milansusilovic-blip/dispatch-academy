import json,re
exec(open('tr160a.py').read());exec(open('tr160b.py').read());exec(open('tr160c.py').read())
T.update(T2)
L=['sr','mx','es','pt','fr','de','it','pl','ro','hu','bg','uk','ru','kk','uz','ka','hy','tr','ar','ur','hi','tl','vi','id','zh','ja','ko']
assert set(T)==set(L),set(L)^set(T)
ph=lambda x:sorted(re.findall(r'\{\d\}',x))
A={}
for l in L:
  v=T[l];assert len(v)==len(EN),(l,len(v),len(EN))
  d={}
  for i,(k,t) in enumerate(zip(EN,v)):
    if i==3:continue
    if 4<=i<=7:
      d["Today's goal: "+k]=v[3]+" "+t
      n=len(ph(k));d["Goal done · "+k+" · +{%d}"%n]=v[46]+" · "+t+" · +{%d}"%n
      continue
    assert ph(k)==ph(t),(l,i,k,t)
    d[k]=t
  A[l]=d
js="(()=>{const A="+json.dumps(A,ensure_ascii=False)+";for(const L in A){TR[L]=TR[L]||{};for(const k in A[L])if(!(k in TR[L]))TR[L][k]=A[L][k]}})();"
open('tr160.js','w').write(js);print('ok',len(A['sr']))
