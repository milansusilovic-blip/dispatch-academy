/* ===== 1.5.0: flag fallback – Windows/desktop browsers show "US" letters instead of flag emoji; draw the flags as SVG there ===== */
const FGS={
 US:'<rect width="30" height="20" fill="#fff"/>'+[0,2,4,6,8,10,12].map(i=>`<rect y="${i*20/13}" width="30" height="${20/13}" fill="#b22234"/>`).join('')+'<rect width="13" height="10.8" fill="#3c3b6e"/>'+[[2,2],[5,2],[8,2],[11,2],[3.5,4.5],[6.5,4.5],[9.5,4.5],[2,7],[5,7],[8,7],[11,7],[3.5,9]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r=".55" fill="#fff"/>`).join(''),
 CN:'<rect width="30" height="20" fill="#de2910"/><polygon transform="translate(6,6)" points="0,-3 .9,-.9 3,-.9 1.3,.4 1.9,2.6 0,1.3 -1.9,2.6 -1.3,.4 -3,-.9 -.9,-.9" fill="#ffde00"/>'+[[11,2.5],[13,4.5],[13,7.5],[11,9.5]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r=".8" fill="#ffde00"/>`).join(''),
 GB:'<rect width="30" height="20" fill="#012169"/><path d="M0,0L30,20M30,0L0,20" stroke="#fff" stroke-width="4"/><path d="M0,0L30,20M30,0L0,20" stroke="#c8102e" stroke-width="1.6"/><path d="M15,0V20M0,10H30" stroke="#fff" stroke-width="6"/><path d="M15,0V20M0,10H30" stroke="#c8102e" stroke-width="3.4"/>',
 AU:'<rect width="30" height="20" fill="#012169"/><g transform="scale(.5)"><path d="M0,0L30,20M30,0L0,20" stroke="#fff" stroke-width="4"/><path d="M0,0L30,20M30,0L0,20" stroke="#e4002b" stroke-width="1.6"/><path d="M15,0V20M0,10H30" stroke="#fff" stroke-width="6"/><path d="M15,0V20M0,10H30" stroke="#e4002b" stroke-width="3.4"/></g>'+[[7.5,15.5,1.6],[22.5,4,1],[19,9,1],[26,8,1],[22.5,16,1.1],[24.5,11.5,.6]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/>`).join(''),
 AE:'<rect width="30" height="20" fill="#fff"/><rect width="30" height="6.67" fill="#00732f"/><rect y="13.33" width="30" height="6.67" fill="#000"/><rect width="8" height="20" fill="#ff0000"/>',
 CH:'<rect width="30" height="20" fill="#da291c"/><rect x="13" y="4" width="4" height="12" fill="#fff"/><rect x="9" y="8" width="12" height="4" fill="#fff"/>',
 KR:'<rect width="30" height="20" fill="#fff"/><path d="M11,10a4,4 0 0 1 8,0z" fill="#cd2e3a"/><path d="M11,10a4,4 0 0 0 8,0z" fill="#0047a0"/>'+[[5,4.5,35],[25,4.5,-35],[5,15.5,-35],[25,15.5,35]].map(([x,y,r])=>`<g transform="translate(${x},${y}) rotate(${r})"><rect x="-2.5" y="-2" width="5" height=".9"/><rect x="-2.5" y="-.45" width="5" height=".9"/><rect x="-2.5" y="1.1" width="5" height=".9"/></g>`).join(''),
 JP:'<rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="6" fill="#bc002d"/>',
 BR:'<rect width="30" height="20" fill="#009c3b"/><polygon points="15,2 28,10 15,18 2,10" fill="#ffdf00"/><circle cx="15" cy="10" r="4.6" fill="#002776"/><path d="M10.6,9.2q4.4-1.2 8.8,1.4" stroke="#fff" stroke-width=".8" fill="none"/>',
 CA:'<rect width="30" height="20" fill="#fff"/><rect width="7.5" height="20" fill="#d52b1e"/><rect x="22.5" width="7.5" height="20" fill="#d52b1e"/><polygon points="15,4 16.2,7 18.5,6.3 17.5,9.5 19.5,10 15.6,13 15.6,16 14.4,16 14.4,13 10.5,10 12.5,9.5 11.5,6.3 13.8,7" fill="#d52b1e"/>',
 DE:'<rect width="30" height="20" fill="#ffce00"/><rect width="30" height="13.33" fill="#dd0000"/><rect width="30" height="6.67" fill="#000"/>',
 HK:'<rect width="30" height="20" fill="#de2910"/>'+[0,72,144,216,288].map(a=>`<ellipse cx="15" cy="7" rx="1.6" ry="3" fill="#fff" transform="rotate(${a} 15 10)"/>`).join(''),
 RS:'<rect width="30" height="20" fill="#fff"/><rect width="30" height="13.33" fill="#0c4076"/><rect width="30" height="6.67" fill="#c6363c"/>',
 EU:'<rect width="30" height="20" fill="#039"/>'+Array.from({length:12},(_,i)=>{const a=i*Math.PI/6;return `<circle cx="${(15+6*Math.sin(a)).toFixed(2)}" cy="${(10-6*Math.cos(a)).toFixed(2)}" r=".75" fill="#fc0"/>`}).join('')};
const FG_RE=/[\u{1F1E6}-\u{1F1FF}]{2}/gu;
const fgCode=s=>[...s].map(c=>String.fromCharCode(c.codePointAt(0)-0x1F1E6+65)).join('');
function fgSvg(code){const b=FGS[code];return b?`<svg class="flgx" viewBox="0 0 30 20" aria-label="${code}"><rect width="30" height="20" rx="2" fill="#ccc"/>${b}</svg>`:null}
const fgOk=(()=>{try{const c=document.createElement('canvas');c.width=c.height=24;const x=c.getContext('2d');x.textBaseline='top';x.font='20px sans-serif';x.fillText('\u{1F1FA}\u{1F1F8}',0,0);const d=x.getImageData(0,0,24,24).data;
 for(let i=0;i<d.length;i+=4){if(d[i+3]>40&&(Math.abs(d[i]-d[i+1])>40||Math.abs(d[i+1]-d[i+2])>40))return true}return false}catch(e){return true}})();
function fgText(n){const v=n.nodeValue;FG_RE.lastIndex=0;if(!FG_RE.test(v))return;const p=n.parentNode;if(!p)return;
 if(p.namespaceURI==='http://www.w3.org/2000/svg'){if(p.tagName.toLowerCase()!=='text')return;const code=fgCode((v.match(FG_RE)||[''])[0]),b=FGS[code];if(!b)return;
  const rest=v.replace(FG_RE,'').trim();if(rest){n.nodeValue=rest;return}
  const fs=parseFloat(getComputedStyle(p).fontSize)||16,w=fs*1.25,h=w*2/3;let cx=+(p.getAttribute('x')||0),cy=+(p.getAttribute('y')||0)-fs*.35;try{const bb=p.getBBox();if(bb.width){cx=bb.x+bb.width/2;cy=bb.y+bb.height/2}}catch(e){}const y=cy-h/2;
  const im=document.createElementNS('http://www.w3.org/2000/svg','image');im.setAttribute('href','data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 20">${b}</svg>`));
  im.setAttribute('x',cx-w/2);im.setAttribute('y',y);im.setAttribute('width',w);im.setAttribute('height',h);p.replaceWith(im);return}
 if(/^(SCRIPT|STYLE|TEXTAREA|INPUT|OPTION|TITLE)$/.test(p.tagName))return;
 const sp=document.createElement('span');sp.innerHTML=v.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]).replace(FG_RE,m=>fgSvg(fgCode(m))||m);n.replaceWith(...sp.childNodes)}
function fgScan(root){if(!root)return;if(root.nodeType===3)return fgText(root);if(root.nodeType!==1)return;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),a=[];let t;while(t=w.nextNode()){FG_RE.lastIndex=0;if(FG_RE.test(t.nodeValue))a.push(t)}a.forEach(fgText)}
if(!fgOk||(()=>{try{return localStorage.getItem('pd-noflag')==='1'}catch(e){return false}})()){document.documentElement.classList.add('noflag');
 const go=()=>{fgScan(document.body);let q=new Set(),pend=0;new MutationObserver(ms=>{ms.forEach(m=>{if(m.type==='characterData')q.add(m.target);m.addedNodes.forEach(n=>q.add(n))});if(pend)return;pend=1;requestAnimationFrame(()=>{pend=0;const l=[...q];q=new Set();l.forEach(n=>{if(n.isConnected)fgScan(n)})})}).observe(document.body,{childList:true,subtree:true,characterData:true})};
 if(document.body)go();else document.addEventListener('DOMContentLoaded',go)}
