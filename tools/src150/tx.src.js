/* ===== 1.4.0: runtime translator for the country packs (China, UK, Australia, Dubai, Switzerland, offers) ===== */
const TXD=/*TXD*/{}/*TXD_END*/;
const TX_INL={B:1,I:1,BR:1,EM:1,STRONG:1,SUP:1,SUB:1};
function txNames(){const n=new Set();try{[UK_C,AU_C,CP.ae.cities,CP.ch.cities,UK_PORT,AU_PORT,CP.ae.ports,CP.ch.ports].forEach(a=>a.forEach(x=>n.add(x[0])))}catch(e){}
 try{CN_CITY.forEach(c=>n.add(c.n||c[0]))}catch(e){}
 try{if(S){if(S.brand)n.add(S.brand);['uk','au','cn','cnBrand'].forEach(k=>{const o=S[k];if(o&&o.co)n.add(o.co)});if(S.cnBrand)n.add(S.cnBrand);if(S.cp)for(const k in S.cp)if(S.cp[k].co)n.add(S.cp[k].co)}}catch(e){}
 return [...n].filter(x=>x&&x.length>1).sort((a,b)=>b.length-a.length)}
let TX_RE=null,TX_RS='';
function txRe(){const NM=txNames(),sig=NM.join('|');if(sig!==TX_RS){TX_RS=sig;TX_RE=NM.length?new RegExp('(^|[^A-Za-zÀ-ž])('+NM.map(e=>e.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?=$|[^A-Za-zÀ-ž])','g'):null}return TX_RE}
function txKey(h){let names=[],nums=[];h=h.replace(/\s+/g,' ').trim();
 const re=TX_RE;if(re)h=h.replace(re,(m,a,b)=>{names.push(b);return a+'@'+String.fromCharCode(64+names.length)});
 h=h.replace(/\d+(?:[.,']\d+)*/g,m=>{nums.push(m);return '#'+nums.length});return {k:h,names,nums}}
function txFill(t,o){return t.replace(/@([A-Z])/g,(m,c)=>{const i=c.charCodeAt(0)-64;return o.names[i-1]!=null?o.names[i-1]:m}).replace(/#(\d+)/g,(m,i)=>o.nums[i-1]!=null?o.nums[i-1]:m)}
function txLeaf(el){let txt=false;for(const c of el.childNodes){if(c.nodeType===3){if(c.nodeValue.trim())txt=true}else if(c.nodeType===1&&!TX_INL[c.tagName])return false}return txt}
const TXW=new WeakMap();
function txEl(el,D,out){if(!el||el.nodeType!==1)return;const tg=el.tagName;if(tg==='SCRIPT'||tg==='STYLE'||tg==='INPUT'||tg==='TEXTAREA'||tg==='svg'&&false)return;
 if(el.classList&&el.classList.contains('notx'))return;
 if(txLeaf(el)){if(TXW.get(el)===el.innerHTML)return;const o=txKey(el.innerHTML);if(out)out.add(o.k);const t=D&&D[o.k];if(t){el.innerHTML=txFill(t,o)}TXW.set(el,el.innerHTML);return}
 for(const c of [...el.childNodes]){if(c.nodeType===3){const v=c.nodeValue;if(!v.trim())continue;const o=txKey(v);if(out)out.add(o.k);const t=D&&D[o.k];if(t){const lead=v.match(/^\s*/)[0],tail=v.match(/\s*$/)[0];c.nodeValue=lead+txFill(t,o)+tail}}else txEl(c,D,out)}
 if(el.placeholder){const o=txKey(el.placeholder);if(out)out.add(o.k);const t=D&&D[o.k];if(t)el.placeholder=txFill(t,o)}}
const TX_ROOTS='#cnView,#ukView,#auView,#cpView,#roWrap,#bxStars,.bx-pro,#lv_cn,#lv_cnf,#lv_uk,#lv_au,#lv_ae,#lv_ch,.bx-pro-h,#toasts,#plWrap,#plBtn,.pl-tx,.pw,.pw2,#pwCo,#sbEmpty,#modal:has(.ng),#modal:has(.pl-sl),#modal:has(.pl-lux),#modal:has(.af),.af-card,#modal:has(.sh),.nq,.nq-b,#modal:has(.nq-w),#modal:has(.hub),.hub-pl,#modal:has(.ro-hub),#cv,.cv-ban,.cv-links,#cvPill';
function txRun(root){if(LANG==='en'&&!window.__txHarvest)return;const D=TXD[LANG];if(!D&&!window.__txHarvest)return;txRe();
 (root?[root]:[...document.querySelectorAll(TX_ROOTS)]).forEach(r=>{if(r.id==='toasts'){[...r.children].forEach(c=>txEl(c,D,window.__txHarvest))}else txEl(r,D,window.__txHarvest)})}
let TX_Q=0;new MutationObserver(ms=>{if(TX_Q)return;TX_Q=1;queueMicrotask(()=>{TX_Q=0;try{txRun()}catch(e){}})}).observe(document.documentElement,{childList:true,subtree:true});
