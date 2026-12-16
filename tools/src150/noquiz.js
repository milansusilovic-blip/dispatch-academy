/* ===== 1.5.0: no quizzes — Nina walks the player through as an advisor (what matters, what is not allowed, benefits) ===== */
const NQ_SEL='.cn-opt[onclick*="Ans"],.opt[onclick*="bxUsaAns"],.cn-opt[onclick*="Plug("],.cn-opt[onclick*="Off("],.cn-opt[onclick*="chPick("],.cn-opt[onclick*="cpNameGo("]';
function nqOk(oc){let m;
 if(m=oc.match(/(?:uk|au|cp|ae)Ans2?\(this,\s*(\d)/))return m[1]==='1';
 if(m=oc.match(/cnAns\(this,\s*(true|false|1|0)/))return m[1]==='true'||m[1]==='1';
 if(m=oc.match(/bxUsaAns\((\d+),'(\w)'/))return m[2]==='a';
 if((m=oc.match(/cpNameGo\((\d+)/))&&typeof CPO!=='undefined'&&CPO.nopts)return !!(CPO.nopts[+m[1]]||[])[2];
 if(m=oc.match(/(?:Plug|Off|chPick)\((\d)\)/))return /chPick/.test(oc)?m[1]==='0':m[1]==='1';
 return null}
function nqTxt(el){const b=el.querySelector('b');const s=el.querySelector('small,.mut');return (b?b.innerHTML:el.innerHTML)+(s?`<small>${s.innerHTML}</small>`:'')}
function nqWhy(oc){let m;if((m=oc.match(/cpAns\(this,\s*\d,\s*(\d+)/))&&typeof CPO!=='undefined'&&CPO.opts&&CPO.opts[+m[1]])return CPO.opts[+m[1]][2]||'';
 if((m=oc.match(/cpNameGo\((\d+)/))&&typeof CPO!=='undefined'&&CPO.nopts)return (CPO.nopts[+m[1]]||[])[3]||'';
 if((m=oc.match(/bxUsaAns\((\d+)/)))try{return bx('u_s'+m[1]+'ok')}catch(e){}return ''}
function nqFix(root){const opts=[...root.querySelectorAll(NQ_SEL)].filter(e=>!e.dataset.nq);if(!opts.length)return;
 const groups=new Map();opts.forEach(e=>{const p=e.parentNode;if(!groups.has(p))groups.set(p,[]);groups.get(p).push(e)});
 groups.forEach(list=>{list.forEach(e=>e.dataset.nq=1);
  const info=list.map(e=>{const oc=e.getAttribute('onclick')||'';return {e,oc,ok:nqOk(oc)}});
  const good=info.filter(x=>x.ok),bad=info.filter(x=>x.ok===false);if(!good.length||!bad.length)return;
  if(/bxUsaAns\(5,/.test(good[0].oc))return;
  const g=good[0],why=nqWhy(g.oc),first=list[0];
  const q=first.previousElementSibling;if(q&&q.tagName==='H3'&&/Ans/.test(g.oc))q.remove();
  const card=document.createElement('div');card.className='nq';
  card.innerHTML=`<div class="nq-h">💡 <span>Nina's advice</span></div>
  <div class="nq-r ok"><span class="nq-l">✅ <span>What to do</span></span><div>${nqTxt(g.e)}</div></div>
  <div class="nq-r no"><span class="nq-l">⛔ <span>Not allowed or risky</span></span>${bad.map(x=>`<div>${nqTxt(x.e)}</div>`).join('')}</div>
  ${why?`<div class="nq-r why"><span class="nq-l">⭐ <span>Why it helps you</span></span><div>${why}</div></div>`:''}`;
  first.parentNode.insertBefore(card,first);
  const btn=document.createElement('button');btn.className='pri cn-w nq-b';btn.innerHTML='✅ <span>Got it · Next</span> →';
  if(/bxUsaAns/.test(g.oc)){const n=+g.oc.match(/bxUsaAns\((\d+)/)[1];btn.onclick=()=>nqUsa(n)}
  else if(/(uk|au|cp|ae)Ans2?\(/.test(g.oc)){btn.style.display='none';try{Function(g.oc.replace(/this/,'arguments[0]')).call(g.e,g.e)}catch(e){}}
  else btn.setAttribute('onclick',g.oc.replace(/this/,'null'));
  if(btn.style.display!=='none')card.after(btn);
  list.forEach(e=>e.remove())})}
/* cnAns(null,…) must not touch the element */
{const _c=cnAns;cnAns=function(el,ok,next){if(!el){try{Function(next)()}catch(e){}return}return _c.apply(this,arguments)}}
function nqUsa(n){const U=S.usa;const pts={2:10,3:30,5:10,6:15,7:15}[n];U.sc[n]=pts;U.step=n+1;if(U.step>7)bxUsaDone();save();bxUsa()}
/* base game: dropshipping rule — advice instead of a test */
dropQuiz=function(pid){modal(`<div class="nq-w"><h2>📦 Dropshipping rule</h2>${tip('drop')}<div class="nq" style="margin-top:8px"><div class="nq-h">💡 <span>Nina's advice</span></div>
 <div class="nq-r ok"><span class="nq-l">✅ <span>What to do</span></span><div>Your supplier ships with <b>no branding of their own</b>. Your business is the seller on every paper, and you handle returns.</div></div>
 <div class="nq-r no"><span class="nq-l">⛔ <span>Not allowed or risky</span></span><div>The supplier's own branded box or invoice inside the parcel – repeated violations can close a seller account.</div></div>
 <div class="nq-r why"><span class="nq-l">⭐ <span>Why it helps you</span></span><div>You are the <b>seller of record</b>: buyers trust your brand and come back to you.</div></div></div>
 <button class="pri" style="width:100%;margin-top:10px" onclick="IA.S.dropQuiz=true;IA.save();IA.startOrder('${pid}')">✅ Got it · Next →</button></div>`)};
new MutationObserver(()=>{try{nqFix(document.body)}catch(e){}}).observe(document.body,{childList:true,subtree:true});
