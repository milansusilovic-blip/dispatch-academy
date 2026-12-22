import sys,os
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:80],c);s=s.replace(a,b)
rep("if(FA&&AOK===null&&DONE>=1&&!$('#intro'))return askAnalytics().then(pickScreen);","if(FA&&AOK===null&&store.get('lang-asked',0)&&!$('#trMenu')&&!$('#intro'))return askAnalytics().then(pickScreen);")
rep("const locked=()=>{if(PAID()||DONE<FREE_LOADS)return false;","const locked=()=>{if(true)return false;")
rep("${PAID()?'':` <b>${DONE<FREE_LOADS?`Free loads left: ${FREE_LOADS-DONE}`:'Free plan: 1 load per day'}</b>`}","")
rep("tutHook('done');\n if(!askReview(l.pc))","tutHook('done');try{window.__daLoadDone&&__daLoadDone(l,l.pc)}catch(e){}\n if(!askReview(l.pc))")
rep("['♾️','Unlimited loads','No daily limit — dispatch as much as you want'],","")
rep("const eqKey=k=>'eq_'+k.toLowerCase();","const eqKey=k=>'eq_'+k.toLowerCase();window.__daEQ={EQB,eqKey};")
rep("const AGK='da-agy';const AS=()=>store.get(AGK,{});","const AGK='da-agy';const AS=()=>store.get(AGK,{});window.__daAG={AGK,AS,on:()=>DSV.has('agency')};")
rep("const fs=Math.max(4,VBs()*0.032);","const fs=Math.max(4,Math.round(VBs()*0.032*2)/2);")
rep("pg.id='agpop'}agl.appendChild(pg);pg.innerHTML=ph}","pg.id='agpop'}if(agl.lastChild!==pg)agl.appendChild(pg);pg.innerHTML=ph}")
D='/home/claude/da160/'
parts=[open(D+'tr151.js').read()]
if os.path.exists(D+'tr160.js'):parts.append(open(D+'tr160.js').read())
parts+= [open(D+'feat151b.js').read(),open(D+'feat160.js').read()]
k='analyticsInit();proSync();genLoads();pickScreen();'
rep(k,'\n'.join(parts)+'\n'+k)
open(out,'w').write(s);print('ok',len(s))
