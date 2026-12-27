import json,sys
sys.path.insert(0,'/home/claude/ds19z2')
from tr import T,L
src=open('/home/claude/eu183/index-1.8.3.html',encoding='utf-8').read()
X={l:{en:T[en][l] for en in T} for l in L}
bst={'every':dict(en='Everything pack',**T['Everything pack']),'every_d':dict(en='All levels + every country, market and industry pack + all style items',**T['All levels + every country, market and industry pack + all style items'])}
js=open('/home/claude/ds19z2/mod_merged.js',encoding='utf-8').read().replace('__UGTR__',json.dumps(X,ensure_ascii=False)).replace('__UGBST__',json.dumps(bst,ensure_ascii=False)).replace('__CONT__',open('/home/claude/ds19z/cont.b64').read().strip()).replace('__SHIP__',open('/home/claude/ds19z/ship.b64').read().strip()).replace('__NEOTILE__',open('/home/claude/ds19z2/neo_tile.b64').read().strip()).replace('__ITIMG__',open('/home/claude/ds19z2/it_imgs.json').read())
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:60],src.count(a)); src=src.replace(a,b)
rep("#modal:has(.bx-unl)';","#modal:has(.bx-unl),#modal:has(.ugx),#modal:has(.rpx),#modal:has(.thx-l),.ugx-pk,#evOf,#itx,#itS,#itO';")
rep('<input type="email" id="cvEm" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">',
 '<input type="email" id="cvEm" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">\n <label class="cv-lb">WhatsApp or Instagram (optional)</label><input type="text" id="cvCt" maxlength="60" placeholder="Phone number or @username" value="${esc(f.ct||\'\')}"><p class="cv-note">Only if your email doesn’t reach us. We never share it.</p>')
rep('<input type="email" id="cvSe" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">',
 '<input type="email" id="cvSe" maxlength="80" placeholder="name@company.com" value="${esc(f.email)}">\n <label class="cv-lb">WhatsApp or Instagram (optional)</label><input type="text" id="cvSc" maxlength="60" placeholder="Phone number or @username" value="${esc(f.ct||\'\')}"><p class="cv-note">Only if your email doesn’t reach us. We never share it.</p>')
rep('>💬 Write to us</button>`);txRun','>💬 Write us</button>`);txRun')
rep('get draft(){return draft}};\n','get draft(){return draft}};\n'+js+'\n')
open('/home/claude/eu183/index-1.9.1-full.html','w',encoding='utf-8').write(src)
t=open('/home/claude/eu183/test_inject.html').read();j=src.rfind('</body>')
open('/home/claude/eu183/index-1.9.1-full-test.html','w',encoding='utf-8').write(src[:j]+t+src[j:])
print('ok',len(src))
