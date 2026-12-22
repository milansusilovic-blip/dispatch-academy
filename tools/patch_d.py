import sys,json
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:70],c);s=s.replace(a,b)
# 1) unlimited free imports
rep("const FREE_IMPORTS=2;","const FREE_IMPORTS=1e9;")
rep("<li>${FREE_IMPORTS} imports · $5,000 start · selling in the USA</li>","<li>${bx('tp_l1')}</li>")
rep("<p class=\"mut\">Level 1 is free: ${FREE_IMPORTS} imports. ⭐ Levels unlock more.</p>","<p class=\"mut\">${bx('tp_l1b')}</p>")
rep("${scaled()?'':`<button class=\"sm\" onclick=\"IA.levels()\">Free imports: ${Math.max(0,FREE_IMPORTS-importsUsed())}/${FREE_IMPORTS}</button>`}",
    "<button class=\"sm\" onclick=\"IA.tpPath()\">★ ${tpPts()}</button>")
rep("b:['l2_1','l2_2'","b:['l2_2'")
rep("card('l2',['Unlimited imports',","card('l2',[")
rep("tiles:[['♾️','l2_1'],","tiles:[")
TP=json.load(open('/home/claude/pd180/tp_bst.json'))
JS=r'''
/* ===== 1.8.0: trade points — every country, level and market can be earned by playing ===== */
Object.assign(BST,__TPBST__);
const TP_LVL=['l2','l3','l4','l5','usa','cn','cnf','uk','au','ae','ch'];
const TP_BX=['mk_kr','mk_br','mk_jp','bigwh','mk_tech','mk_flow','wh2','mk_yacht','mk_fcn','mk_fit','mk_ftr','mk_ffr','mk_fes','mk_fpt','mk_nl','mk_car','mk_veh','af','af_za','af_ng','af_ke','af_eg','af_ma','af_gh','af_et','af_ci','af_tz','af_mg','af_ug','af_rw','af_tn','af_ls'];
const TP_MAP={cn_d:'cn',uk_d:'uk',usa_d:'usa',ae_d:'ae',au_d:'au',ch_d:'ch',af_d:'af',usaup:'usa'};
const TP_DAY=6,TP_MIN=1500;
function tpKind(k){return TP_LVL.includes(k)?'l':TP_BX.includes(k)?'b':''}
function tpPrice(k){const t=tpKind(k),it=t==='l'?LVL[k]:BXI[k];return parseFloat(String(it&&it.price||'0').replace(/[^0-9.]/g,''))||0}
function tpCost(k){const p=tpPrice(k);return p<=1.99?15:p<=5.99?30:p<=9.99?50:80}
function tpOwned(k){return tpKind(k)==='l'?has(k):bxOwn(k)}
function tpName(k){return tpKind(k)==='l'?esc(LVL[k].name):bx(k)}
function tpNameS(k){return tpKind(k)==='l'?LVL[k].name:bxE(k)}
function tpDayKey(){const d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function tpGet(){let o;try{o=JSON.parse(localStorage.getItem('pd-tp')||'null')}catch(e){}o=o||{p:0,t:0,d:'',n:0};if(o.d!==tpDayKey()){o.d=tpDayKey();o.n=0}return o}
function tpSet(o){try{localStorage.setItem('pd-tp',JSON.stringify(o))}catch(e){}}
function tpPts(){return bxS('tp_pts',{n:tpGet().p})}
function tpDaysLeft(k){const o=tpGet(),need=Math.max(0,tpCost(k)-o.p);if(!need)return 0;const today=Math.max(0,TP_DAY-o.n);return need<=today?1:1+Math.ceil((need-today)/TP_DAY)}
function tpBar(k){const o=tpGet(),c=tpCost(k),w=Math.min(100,Math.round(o.p/c*100));return `<div class="tp-bar"><i style="width:${w}%"></i></div>`}
function tpBlock(k){const o=tpGet(),c=tpCost(k);if(tpOwned(k))return '';const ok=o.p>=c;
 return `<div class="tp-box"><div class="tp-h"><b>★ ${o.p} / ${c}</b><span>${bx('tp_today',{t:o.n})}</span></div>${tpBar(k)}
 ${ok?`<button class="pri tp-go" onclick="IA.tpUnlock('${k}')">${bxB('tp_unlock',{c})}</button>`:`<p class="mut tp-s">${bx('tp_days',{d:tpDaysLeft(k)})} · ${bx('tp_how')}</p>`}
 <button class="sm tp-lnk" onclick="IA.tpPath()">${bx('tp_see')} ›</button><p class="mut tp-s" style="margin:8px 0 0">${bx('tp_or')}</p></div>`}
function tpUnlock(k){const o=tpGet(),c=tpCost(k);if(tpOwned(k)||o.p<c)return;o.p-=c;o.u=o.u||{};o.u[k]=Date.now();tpSet(o);
 if(tpKind(k)==='l')grant(k,true);else bxGrant(k,true);$('#modal').style.display='none';toast('★ '+tpNameS(k)+' — '+bxS('tp_done'));try{window.pdTrack&&pdTrack('tp_unlock',{item:k,cost:c})}catch(e){}if(S)render()}
function tpPath(){try{window.pdTrack&&pdTrack('tp_path_open')}catch(e){}const o=tpGet(),ks=[...TP_LVL,...TP_BX].filter(k=>(tpKind(k)==='l'?LVL[k]:BXI[k]));ks.sort((a,b)=>(tpOwned(a)-tpOwned(b))||(tpCost(a)-tpCost(b)));
 modal(`<div class="row sp"><h2>★ ${bx('tp_title')}</h2><button class="sm" onclick="IA.closeM()">✕</button></div>
 <p class="mut">${bx('tp_free')}</p><div class="tp-box" style="margin:10px 0"><div class="tp-h"><b>${bxS('tp_pts',{n:o.p})}</b><span>${bx('tp_today',{t:o.n})}</span></div><p class="mut tp-s">${bx('tp_how')}</p></div>
 ${ks.map(k=>{const own=tpOwned(k),c=tpCost(k),ok=o.p>=c;return `<div class="tp-row${own?' own':''}"><div class="tp-h"><b>${tpName(k)}</b><span>${own?bx('tp_owned'):'★ '+c}</span></div>${own?'':`${tpBar(k)}${ok?`<button class="pri tp-go" onclick="IA.tpUnlock('${k}')">${bxB('tp_unlock',{c})}</button>`:''}`}</div>`}).join('')}
 <p class="mut bx-disc">A learning game. Game money only. No income guaranteed.</p>`)}
/* award 1 ★ for every finished import worth $1,500+ (max 6 a day) */
{const _ap=arrivePopup;arrivePopup=function(o){const r=_ap.apply(this,arguments);try{const p=P(o.pid);if(!o.tpc&&!p.drop&&(o.landed||0)*(o.qty||0)>=TP_MIN){o.tpc=1;save();const t=tpGet();
 if(t.n<TP_DAY){t.n++;t.p++;t.t=(t.t||0)+1;tpSet(t);try{window.pdTrack&&pdTrack('tp_earn',{total:t.t})}catch(e){}setTimeout(()=>toast(bxS('tp_plus',{n:t.p})),400)}else setTimeout(()=>toast(bxS('tp_cap')),400)}}catch(e){}return r}}
/* show progress inside every offer that sells an earnable item */
{const _md=modal;modal=function(h){_md(h);try{const mb=$('#mbox');if(!mb||mb.querySelector('.tp-box'))return;const bs=[...mb.querySelectorAll('button[onclick]')];
 for(const b of bs){const mm=(b.getAttribute('onclick')||'').match(/IA\.(?:buy|bxBuy|bxBuyLook)\('([^']+)'\)/);if(!mm)continue;const k=TP_MAP[mm[1]]||mm[1];if(!tpKind(k)||tpOwned(k))continue;
  const same=bs.filter(x=>{const q=(x.getAttribute('onclick')||'').match(/IA\.(?:buy|bxBuy|bxBuyLook)\('([^']+)'\)/);return q&&(TP_MAP[q[1]]||q[1])===k});
  b.insertAdjacentHTML('beforebegin',tpBlock(k));if(same.length>1)b.style.display='none';break}}catch(e){}}}
/* popups after an import: swap content instead of closing and reopening (no blink) */
{const _cm=closeM;closeM=function(){try{if(open()&&Q.length&&!fxOn()){const mb=$('#mbox'),before=mb.innerHTML;const f=Q.shift();f();if(open()&&mb.innerHTML!==before){mb.scrollTop=0;return}}}catch(e){}return _cm.apply(this,arguments)}}
{const _sc=shClose;shClose=function(){try{if(+ofGet('pd-sh-after-ty',0)&&ofTyOk()){ofSet('pd-sh-after-ty',0);return ofTy()}}catch(e){}return _sc.apply(this,arguments)}}
/* points line at the top of the shop */
{const _sh=bxShopHTML;bxShopHTML=function(){const h=_sh.apply(this,arguments);const o=tpGet();return `<button class="tp-shop" onclick="IA.bxShopClose();IA.tpPath()"><b>${bxS('tp_pts',{n:o.p})}</b><span>${bx('tp_see')} ›</span></button>`+h}}
/* no flicker: home and store are rebuilt off-screen, then only changed parts are swapped in */
function tpMorph(a,b){const an=[...a.childNodes],bn=[...b.childNodes];
 for(let i=0;i<bn.length;i++){const x=an[i],y=bn[i];if(!x){a.appendChild(y);continue}if(x.isEqualNode(y))continue;
  if(x.nodeType===3&&y.nodeType===3){x.nodeValue=y.nodeValue;continue}
  if(x.nodeType===1&&y.nodeType===1&&x.tagName===y.tagName&&!/^(IMG|CANVAS|INPUT|SELECT|TEXTAREA|VIDEO|SVG)$/i.test(x.tagName)){
   for(const at of [...x.attributes])if(!y.hasAttribute(at.name))x.removeAttribute(at.name);
   for(const at of [...y.attributes])if(x.getAttribute(at.name)!==at.value)x.setAttribute(at.name,at.value);
   tpMorph(x,y);continue}
  a.replaceChild(y,x)}
 for(let i=an.length-1;i>=bn.length;i--)if(an[i].parentNode===a)a.removeChild(an[i])}
function tpCalm(fn){return function(){const real=document.getElementById('app');if(!real||!real.firstChild||real.dataset.v!==String(view))
 {const r=fn.apply(this,arguments);if(real)real.dataset.v=String(view);return r}
 const tmp=document.createElement('div');tmp.id='app';tmp.className=real.className;tmp.style.display='none';real.id='app_live';document.body.insertBefore(tmp,document.body.firstChild);let r;
 try{r=fn.apply(this,arguments)}finally{tmp.remove();real.id='app'}tpMorph(real,tmp);return r}}
/* no flicker on the map and header: skip rewriting identical content */
{const d=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML'),IDS={upg:1,hstat:1,sbn:1};
 Object.defineProperty(Element.prototype,'innerHTML',{configurable:true,enumerable:d.enumerable,get(){return d.get.call(this)},
  set(v){if(this instanceof SVGElement||IDS[this.id]||(this.parentElement&&IDS[this.parentElement.id])){const sv=String(v);if(this.__ih===sv&&this.childNodes.length&&d.get.call(this)===this.__ihOut)return;d.set.call(this,v);this.__ih=sv;this.__ihOut=d.get.call(this);return}d.set.call(this,v)}})}
{const _bn=bxNames;let lk=0,lx=0,ly=0;bxNames=function(){try{const k=(mW||390)/vb.w;if(lk&&Math.abs(k/lk-1)<.03&&Math.abs(vb.x-lx)<vb.w*.12&&Math.abs(vb.y-ly)<vb.w*.08)return;lk=k;lx=vb.x;ly=vb.y}catch(e){}return _bn.apply(this,arguments)}}
renderHome=tpCalm(renderHome);renderStore=tpCalm(renderStore);
{const st=document.createElement('style');st.textContent=`
.tp-box{background:#14295a;border:1px solid #2c4580;border-radius:14px;padding:11px 12px;margin:10px 0 4px}
.tp-h{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:14px}.tp-h span{color:#a9b8d8;font-size:12.5px}
.tp-bar{height:8px;background:#0b1a3c;border-radius:6px;overflow:hidden;margin:7px 0 4px}.tp-bar i{display:block;height:100%;background:linear-gradient(90deg,#3fc57f,#f5c542)}
.tp-s{font-size:12.5px;margin:4px 0 0}.tp-go{width:100%;margin-top:8px}.tp-lnk{margin-top:8px;background:none;border:1px solid #2c4580}
.tp-row{background:#14295a;border-radius:12px;padding:10px 12px;margin:7px 0}.tp-row.own{opacity:.6}
.tp-shop{display:flex;justify-content:space-between;align-items:center;width:100%;margin:0 0 10px;background:#14295a;border:1px solid #f5c542;border-radius:14px;padding:11px 13px;color:#fff;font-size:14px}.tp-shop span{color:#a9b8d8;font-size:12.5px}`;document.head.appendChild(st)}
'''.replace('__TPBST__',json.dumps(TP,ensure_ascii=False))
rep("window.IA={",JS+"\nwindow.IA={tpPath,tpUnlock,")
open(out,'w').write(s);print('ok',len(s))
