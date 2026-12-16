/* ===== 1.5.0: after the 3rd sale — Instagram Story card + store rating prompt ===== */
const SHP=/*SHP*/{}/*SHP_END*/;
const SHC={
 usa:{bg:'usa',flag:'🇺🇸',kick:'USA · SELLING NOW',h:['I’m selling','across the USA'],hue:'#2ecc8f',map:'us'},
 cn:{bg:'cn',flag:'🇨🇳',kick:'CHINA SOURCING PRO',h:['My own brand','made in China'],hue:'#ff6bd6',map:'CN'},
 uk:{bg:'uk',flag:'🇬🇧',kick:'UK PRO',h:['My UK shop','is live'],hue:'#ff5a5a',map:'GB'},
 ae:{bg:'ae',flag:'🇦🇪',kick:'DUBAI PRO',h:['My company','in Dubai'],hue:'#36c5ff',map:'AE'},
 jp:{bg:'jp',flag:'🇯🇵',kick:'JAPAN MARKET',h:['Gadgets from Japan','sold in the USA'],hue:'#ffcf3a',map:'JP'}};
const SHK={usa:'usa',cn:'cn',uk:'uk',ae:'ae',mk_jp:'jp',mk_all:'jp'};
function shKey(){let k='usa';try{k=localStorage.getItem('pd-share-k')||'usa'}catch(e){}
 const own={usa:'usa',cn:'cn',uk:'uk',ae:'ae',jp:'mk_jp'};if(k!=='usa'&&!(OWN[own[k]]||(k==='jp'&&OWN.mk_all)))k='usa';return SHC[k]?k:'usa'}
{const _g=grant;grant=function(k,s){const r=_g.apply(this,arguments);try{if(!s&&SHK[k])localStorage.setItem('pd-share-k',SHK[k])}catch(e){}return r}}
const shImg=src=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=src});
const shMoney=v=>'$'+Math.round(Math.abs(v)).toLocaleString('en-US');
function shRR(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function shMap(c,cfg,cx,cy,W,H){c.save();
 let path,hub,sc,ox,oy;
 if(cfg.map==='us'){const lo0=-125,lo1=-66.5,la0=24.3,la1=49.5,k=Math.cos(38*Math.PI/180),s=Math.min(W/((lo1-lo0)*k),H/(la1-la0));
  ox=cx-(lo1-lo0)*k*s/2;oy=cy-(la1-la0)*s/2;const P=(lo,la)=>[ox+(lo-lo0)*k*s,oy+(la1-la)*s];path=new Path2D();
  for(const a in USST)USST[a][1].forEach(r=>{r.forEach((p,i)=>{const q=P(p[0],p[1]);i?path.lineTo(q[0],q[1]):path.moveTo(q[0],q[1])});path.closePath()});
  hub=P(-87.6,41.9);var pts=[[-122.3,47.6],[-118.2,34.1],[-112.1,33.4],[-104.9,39.7],[-96.8,32.8],[-80.2,25.8],[-84.4,33.7],[-74,40.7],[-71.1,42.4],[-93.3,45],[-122.7,45.5],[-77,38.9]].map(p=>P(p[0],p[1]))}
 else{const M=PWCM[cfg.map];sc=Math.min(W/250,H/165);ox=cx-125*sc;oy=cy-82.5*sc;const raw=new Path2D(M.d);path=new Path2D();path.addPath(raw,new DOMMatrix([sc,0,0,sc,ox,oy]));hub=[ox+M.x*sc,oy+M.y*sc];var pts=[]}
 c.shadowColor='#ffd965';c.shadowBlur=26;c.strokeStyle='#ffd965aa';c.lineWidth=7;c.stroke(path);
 c.shadowBlur=0;c.fillStyle='#ffd96526';c.fill(path);c.strokeStyle='#ffe48a';c.lineWidth=2.6;c.lineJoin='round';c.stroke(path);
 c.strokeStyle=cfg.hue;c.lineWidth=4;c.lineCap='round';c.setLineDash([1,12]);
 pts.forEach(([x,y])=>{c.beginPath();c.moveTo(hub[0],hub[1]);c.quadraticCurveTo((hub[0]+x)/2,(hub[1]+y)/2-Math.abs(x-hub[0])*.2,x,y);c.stroke()});c.setLineDash([]);
 pts.forEach(([x,y])=>{c.beginPath();c.arc(x,y,6,0,7);c.fillStyle=cfg.hue;c.fill();c.lineWidth=2;c.strokeStyle='#fff';c.stroke()});
 c.beginPath();c.arc(hub[0],hub[1],22,0,7);c.fillStyle=cfg.hue+'66';c.fill();c.beginPath();c.arc(hub[0],hub[1],11,0,7);c.fillStyle=cfg.hue;c.fill();c.lineWidth=4;c.strokeStyle='#fff';c.stroke();
 c.restore()}
function shPill(c,t,x,y,bg,fg,fs,cx){c.font=`800 ${fs}px Poppins,Montserrat,sans-serif`;const w=c.measureText(t).width+fs*1.3,h=fs*1.7;const X=cx?x-w/2:x;shRR(c,X,y,w,h,h/2);c.fillStyle=bg;c.fill();c.fillStyle=fg;c.textBaseline='middle';c.fillText(t,X+fs*.65,y+h/2+1);c.textBaseline='alphabetic';return w}
async function shRender(){const k=shKey(),cfg=SHC[k];const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const c=cv.getContext('2d');
 try{await document.fonts.load('800 40px Montserrat');await document.fonts.load('700 40px Poppins')}catch(e){}
 const bg=await shImg(SHP[cfg.bg]),ic=await shImg(SHP.icon);
 c.fillStyle='#05091a';c.fillRect(0,0,1080,1920);if(bg)c.drawImage(bg,0,0,1080,1920);
 let g=c.createLinearGradient(0,0,0,1920);[[0,'#05091ad0'],[.17,'#05091a55'],[.33,'#05091a10'],[.5,'#05091a20'],[.68,'#05091acc'],[1,'#05091af8']].forEach(([o,col])=>g.addColorStop(o,col));c.fillStyle=g;c.fillRect(0,0,1080,1920);
 // header
 if(ic){c.save();shRR(c,64,140,108,108,26);c.clip();c.drawImage(ic,64,140,108,108);c.restore()}
 c.fillStyle='#fff';c.font='800 40px Poppins,sans-serif';c.fillText('Panonia',194,186);c.fillText('Dropshipping',194,230);
 c.fillStyle='#ffd965';c.font='700 22px Poppins,sans-serif';c.fillText('LEARNING GAME',196,262);
 c.font='800 30px Poppins,sans-serif';const gw=c.measureText('🎮 GAME').width+48;shPill(c,'🎮 GAME',1016-gw,166,'#ffffff','#0b1630',30);
 c.textAlign='center';c.fillStyle='#ffd965';c.font='800 30px Poppins,sans-serif';c.save();c.shadowColor='#000';c.shadowBlur=10;
 c.fillText(cfg.kick.split('').join(String.fromCharCode(8202)),540,330);
 c.font='84px sans-serif';c.fillText(cfg.flag,540,430);
 c.font='italic 800 88px Montserrat,Poppins,sans-serif';c.shadowBlur=30;c.shadowColor='#000c';c.fillStyle='#fff';c.fillText(cfg.h[0],540,532);
 c.fillStyle='#ffd965';const fz=cfg.h[1].length>16?74:88;c.font=`italic 800 ${fz}px Montserrat,Poppins,sans-serif`;c.fillText(cfg.h[1],540,630);c.restore();
 // big money
 const prof=S.profit>0;c.save();c.shadowColor='#000';c.shadowBlur=24;c.fillStyle='#fff';c.font='900 112px Poppins,sans-serif';
 c.fillText(prof?shMoney(S.profit):String(S.sales||0),540,786);c.font='700 30px Poppins,sans-serif';c.fillStyle='#ffd965';c.fillText(prof?'GAME PROFIT':'ITEMS SOLD',540,832);c.restore();
 shMap(c,cfg,540,1060,cfg.map==='us'?860:640,cfg.map==='us'?420:420);
 // card
 shRR(c,56,1290,968,236,40);c.fillStyle='#0b1630c8';c.fill();c.lineWidth=2;c.strokeStyle='#ffffff30';c.stroke();
 c.textAlign='center';c.font='700 30px Poppins,sans-serif';c.fillStyle='#ffd965';
 let shop=(S.brand||'My shop')+(S.city?' · '+S.city:'');if(shop.length>34)shop=shop.slice(0,33)+'…';c.fillText('🏪 '+shop,540,1350);
 const st=[[String(S.sales||0),'items sold'],[String((S.orders||[]).length),'imports'],[String(S.day||0),'days in business']];
 st.forEach(([a,b],i)=>{const x=56+968/6*(1+2*i);c.fillStyle='#fff';c.font='900 60px Poppins,sans-serif';c.fillText(a,x,1440);c.fillStyle='#b9c6e4';c.font='600 24px Poppins,sans-serif';c.fillText(b,x,1480);
  if(i){c.fillStyle='#ffffff22';c.fillRect(56+968/3*i,1385,2,110)}});
 // CTA
 c.save();c.shadowColor='#000';c.shadowBlur=14;c.fillStyle='#fff';c.font='900 46px Poppins,sans-serif';c.fillText('Can you beat my game? 👀',540,1612);c.restore();
 c.textAlign='left';const w1=(()=>{c.font='800 30px Poppins,sans-serif';return c.measureText('Free on the App Store').width+39})(),w2=(()=>{c.font='800 30px Poppins,sans-serif';return c.measureText('Free on Google Play').width+39})();
 const gap=22,sx=540-(w1+w2+gap)/2;shPill(c,'Free on the App Store',sx,1650,'#000','#fff',30);shPill(c,'Free on Google Play',sx+w1+gap,1650,'#000','#fff',30);
 c.textAlign='center';c.fillStyle='#dfe6f7';c.font='600 28px Poppins,sans-serif';c.fillText('🔍 Search “Panonia Dropshipping”',540,1772);
 c.fillStyle='#ffffffaa';c.font='600 21px Poppins,sans-serif';c.fillText('Learning game · Game money only · Not legal, tax or financial advice',540,1866);
 return cv.toDataURL('image/jpeg',.9)}
let SHURL='';
async function shOpen(auto){if(!S)return;try{SHURL=await shRender()}catch(e){SHURL=''}
 modal(`<div class="sh"><div class="sh-big">🎉</div><h2>${auto?'Your third sale!':'Share your game'}</h2><p class="mut">Show your friends what you built. We made your Story card:</p>
 ${SHURL?`<img class="sh-prev" src="${SHURL}" alt="">`:''}
 <button class="pri" style="width:100%;margin-top:12px" onclick="IA.shShare()">📸 Share to Instagram Story</button>
 <button style="width:100%;margin-top:8px" onclick="IA.shClose()">Not now</button>
 <p class="sh-fine">Opens your phone's share menu — choose Instagram → Story. Nothing is posted until you do.</p></div>`)}
async function shShare(){if(!SHURL)return;const b64=SHURL.split(',')[1];
 try{if(CAP){const FS=CAP.Plugins.Filesystem||CAP.registerPlugin('Filesystem'),SH=CAP.Plugins.Share||CAP.registerPlugin('Share');
   const w=await FS.writeFile({path:'panonia-story.jpg',data:b64,directory:'CACHE'});
   await SH.share({title:'Panonia Dropshipping',text:'Can you beat my game? Search “Panonia Dropshipping” 🎮',files:[w.uri],dialogTitle:'Share your Story'});}
  else{const bin=atob(b64),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);const f=new File([u],'panonia-story.jpg',{type:'image/jpeg'});
   if(navigator.canShare&&navigator.canShare({files:[f]}))await navigator.share({files:[f],title:'Panonia Dropshipping'});
   else{const a=document.createElement('a');a.href=SHURL;a.download='panonia-story.jpg';document.body.appendChild(a);a.click();a.remove();toast('📥 Story image saved')}}
 }catch(e){}
 shClose()}
function shClose(){closeM();setTimeout(shReview,600)}
function shReview(){let done=false;try{done=localStorage.getItem('pd-rev')==='1'}catch(e){}if(done||!CAP)return;
 try{localStorage.setItem('pd-rev','1');const R=CAP.Plugins.InAppReview||CAP.registerPlugin('InAppReview');R.requestReview().catch(()=>{})}catch(e){}}
{const _ns=daySales;daySales=function(){const a=S&&S.sales||0;const r=_ns.apply(this,arguments);try{if(S&&a<3&&S.sales>=3&&!S.shAsked){S.shAsked=true;save();Q.push(()=>shOpen(true))}}catch(e){}return r}}
