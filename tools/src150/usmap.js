/* ===== USA map: state borders + clean 2-letter labels (1.5.0 test) ===== */
const USST=/*USST*/{}/*USST_END*/;
function usP(lo,la){const p=PJ(lo,la);return p[0].toFixed(1)+' '+p[1].toFixed(1)}
function usInit(){if(!mapEl||mapEl.querySelector('#usb'))return;const ct=mapEl.querySelector('#ctys');if(!ct)return;
 let d='';for(const k in USST)USST[k][1].forEach(r=>{d+='M'+r.map(p=>usP(p[0],p[1])).join('L')+'Z'});
 const g=document.createElementNS('http://www.w3.org/2000/svg','g');g.id='usb';g.innerHTML=`<path d="${d}"/>`;ct.after(g);
 const l=document.createElementNS('http://www.w3.org/2000/svg','g');l.id='usl';const top=mapEl.querySelector('#stl')||g;top.after(l);usLabels()}
function usLabels(){const l=mapEl&&mapEl.querySelector('#usl');if(!l)return;const k=(mW||390)/vb.w;const on=vb.w<560;l.style.opacity=on?1:0;mapEl.querySelector('#usb').style.opacity=vb.w<760?1:0;if(!on){l.innerHTML='';return}
 const full=vb.w<170,fs=(full?10.5:9.5)/k;let h='';const occ=[];
 const order=Object.keys(USST).sort((a,b)=>(USST[a][3]?1:0)-(USST[b][3]?1:0));
 for(const ab of order){const [nm,,c,call]=USST[ab];const pos=call||c;const p=PJ(pos[0],pos[1]);const X=(p[0]-vb.x)*k,Y=(p[1]-vb.y)*k;if(X<-30||X>(mW||390)+30||Y<-20||Y>(mH||400)+20)continue;
  const txt=full&&!call&&nm.length*fs*k*.6<140?nm.toUpperCase():ab;const w=txt.length*fs*k*.62+4,rc=[X-w/2,Y-fs*k*.8,X+w/2,Y+fs*k*.3];
  if(occ.some(o=>!(rc[2]<o[0]||rc[0]>o[2]||rc[3]<o[1]||rc[1]>o[3])))continue;occ.push(rc);
  if(call){const q=PJ(c[0],c[1]);h+=`<line x1="${q[0].toFixed(1)}" y1="${q[1].toFixed(1)}" x2="${(p[0]-fs*.9).toFixed(1)}" y2="${(p[1]-fs*.3).toFixed(1)}" stroke-width="${(0.9/k).toFixed(2)}"/>`}
  h+=`<text x="${p[0].toFixed(1)}" y="${(p[1]+fs*.35).toFixed(1)}" font-size="${fs.toFixed(2)}" ${call?'text-anchor="start" class="cl"':''}>${txt}</text>`}
 l.innerHTML=h}
{const _im=initMap;initMap=function(){_im.apply(this,arguments);try{requestAnimationFrame(usInit)}catch(e){}}}
{const _sv=setVB;let q=0;setVB=function(){_sv.apply(this,arguments);if(!q){q=requestAnimationFrame(()=>{q=0;try{usInit();usLabels()}catch(e){}})}}}
/* sales map: short city names (no ", ST") */
setInterval(()=>{if(!mapEl)return;const big=document.body.classList.contains('big');mapEl.querySelectorAll('#cnm text').forEach(t=>{if(t.textContent==='United States')t.style.opacity=big?0:''});if(!big)return;const occ=[];
 const ts=[...mapEl.querySelectorAll('#sales text')].reverse();
 for(const t of ts){const s=t.textContent;if(/, [A-Z]{2}$/.test(s))t.textContent=s.slice(0,-4);if(!/[A-Za-z]{3}/.test(t.textContent))continue;
  const r=t.getBoundingClientRect();if(!r.width){continue}const rc=[r.left-3,r.top-2,r.right+3,r.bottom+2];
  const hit=occ.some(o=>!(rc[2]<o[0]||rc[0]>o[2]||rc[3]<o[1]||rc[1]>o[3]));t.style.opacity=hit?0:'';if(!hit)occ.push(rc)}},60);
/* USA Pro offer banner: Chicago at night + gold US map */
usaBanner=function(){return `<div class="usb-ban" style="background-image:linear-gradient(90deg,#0b1630f0 0%,#0b163088 45%,#0b163000 72%),url(${USBAN_IMG})"><div class="usb-map">${USBAN_SVG}</div>
<span class="usb-pop" style="left:62%;top:28%">+$12</span><span class="usb-pop" style="left:82%;top:56%;animation-delay:.9s">+$18</span><span class="usb-pop" style="left:44%;top:63%;animation-delay:1.7s">+$9</span>
<div class="usb-h">Your first <em>US orders</em><br>– packed and shipped</div></div>`};
/* sales view: never look frozen when nothing is listed */
function sbHasStock(){if(!S)return false;for(const id in (S.list||{})){const L=S.list[id];if(L&&(L.drop||(S.stock[id]&&S.stock[id].qty>0)))return true}return false}
function sbEmptyChk(){const box=$('#mapBox');if(!box)return;let e=$('#sbEmpty');const show=document.body.classList.contains('big')&&S&&!sbHasStock();
 if(!show){if(e)e.remove();return}if(e)return;e=document.createElement('div');e.id='sbEmpty';
 e.innerHTML=`<b>🛒 Nothing for sale yet</b><p>Your shop is open, but there are no products on Panonia. Order a product, and when it arrives, list it – then the orders start coming in here.</p><div class="r"><button class="pri" onclick="IA.salesView(false);IA.go('source')">🔎 Order a product</button><button onclick="IA.salesView(false);IA.go('home')">✕ Back to desk</button></div>`;box.appendChild(e)}
setInterval(sbEmptyChk,500);
