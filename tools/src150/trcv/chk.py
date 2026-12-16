import sys,re,json
K=json.load(open('trcv/keys.json'))
for lg in sys.argv[1:]:
    L=open(f'trcv/{lg}.txt').read().rstrip('\n').split('\n');bad=[]
    if len(L)!=len(K):print(lg,'LEN',len(L));continue
    for i,(k,t) in enumerate(zip(K,L)):
        if sorted(re.findall(r'#\d|@A',k))!=sorted(re.findall(r'#\d|@A',t)) or not t.strip():bad.append(i)
    print(lg,len(L),'bad',bad)
