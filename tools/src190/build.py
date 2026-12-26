import sys
B=open('/home/claude/sea/index-1.8.2.html').read()
key='window.IA={abWatch,'
assert B.count(key)==1
def R(a,b):
  global B
  assert B.count(a)==1,a; B=B.replace(a,b)
# 1.9.0: Brazil is Pro ($4.99) -> Korea+Japan+Brazil bundle $5.99 (save 25%); buyers of the old bundle keep all three
R("mk_all:{id:'pd_mk_all',price:'$2.49'","mk_all:{id:'pd_mk_all',price:'$5.99'")
R("['−37%','save']","['−25%','save']");R("'Save 37%'","'Save 25%'")
R("${OWN.mk_all?'✓':'$2.49'}","${OWN.mk_all?'✓':'$5.99'}");R("<s>$82.42</s>","<s>$85.92</s>")
_i=B.find('"mk_all_d"');_j=B.find('}',_i);B=B[:_i]+B[_i:_j].replace('37','25')+B[_j:]
out=B.replace(key,'\n'+open('/home/claude/eu183/eu183.js').read()+'\n'+key,1)
i=out.rfind('</style>');out=out[:i]+open('/home/claude/eu183/eu183.css').read()+out[i:]
out=out.replace("'1.8.2'","'1.8.3'") if False else out
open('/home/claude/eu183/index-1.8.3.html','w').write(out)
t=open('/home/claude/eu183/test_inject.html').read() if len(sys.argv)>1 else ''
if t:
  j=out.rfind('</body>');open('/home/claude/eu183/index-1.8.3-test.html','w').write(out[:j]+t+out[j:])
print('ok',len(out))
