import json,re,sys
K=[l.split(' ',1)[1] for l in open('/tmp/newkeys.txt').read().split('\n')[1:] if l.strip()]
ph=lambda s:sorted(re.findall(r'#\d+|@[A-Z]',s));tg=lambda s:sorted(re.findall(r'</?[a-z]+',s))
for lg in sys.argv[1:]:
  L=open(f'/home/claude/boost/trhub/{lg}.txt').read().rstrip('\n').split('\n')
  bad=[i for i,(k,t) in enumerate(zip(K,L)) if ph(k)!=ph(t) or tg(k)!=tg(t)]
  print(lg,len(L),len(K),'bad',bad)
