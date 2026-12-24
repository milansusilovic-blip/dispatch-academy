/* ===== 1.8.2: calm "New version available" card (iPhone) — shown once per new App Store version, never forced ===== */
const UPD_APP='6845047880';
const UPDT={
en:['New version available','Version #1 is ready in the App Store, with new packs and fixes.','Update','Not now'],
ar:['يتوفر إصدار جديد','الإصدار #1 جاهز في App Store، مع حزم جديدة وإصلاحات.','تحديث','ليس الآن'],
bg:['Има нова версия','Версия #1 е готова в App Store, с нови пакети и поправки.','Обнови','Не сега'],
bn:['নতুন সংস্করণ এসেছে','সংস্করণ #1 App Store-এ প্রস্তুত, নতুন প্যাক ও সংশোধনসহ।','আপডেট','এখন নয়'],
de:['Neue Version verfügbar','Version #1 ist im App Store bereit – mit neuen Paketen und Verbesserungen.','Aktualisieren','Nicht jetzt'],
el:['Νέα έκδοση διαθέσιμη','Η έκδοση #1 είναι έτοιμη στο App Store, με νέα πακέτα και διορθώσεις.','Ενημέρωση','Όχι τώρα'],
es:['Nueva versión disponible','La versión #1 ya está en la App Store, con nuevos paquetes y mejoras.','Actualizar','Ahora no'],
fil:['May bagong bersyon','Handa na ang bersyon #1 sa App Store, may bagong pack at mga ayos.','I-update','Hindi muna'],
fr:['Nouvelle version disponible','La version #1 est prête sur l’App Store, avec de nouveaux packs et des corrections.','Mettre à jour','Plus tard'],
hi:['नया संस्करण उपलब्ध है','संस्करण #1 App Store में तैयार है, नए पैक और सुधारों के साथ।','अपडेट करें','अभी नहीं'],
hu:['Új verzió érhető el','A #1 verzió elérhető az App Store-ban, új csomagokkal és javításokkal.','Frissítés','Most nem'],
id:['Versi baru tersedia','Versi #1 sudah siap di App Store, dengan paket baru dan perbaikan.','Perbarui','Nanti saja'],
it:['Nuova versione disponibile','La versione #1 è pronta nell’App Store, con nuovi pacchetti e correzioni.','Aggiorna','Non ora'],
ja:['新しいバージョンがあります','バージョン#1がApp Storeで公開中です。新しいパックと修正を含みます。','アップデート','今はしない'],
kk:['Жаңа нұсқа бар','#1 нұсқасы App Store-да дайын: жаңа пакеттер мен түзетулер.','Жаңарту','Қазір емес'],
ko:['새 버전이 있습니다','버전 #1이 App Store에 나왔습니다. 새 팩과 수정 사항이 포함되어 있어요.','업데이트','나중에'],
mk:['Достапна е нова верзија','Верзијата #1 е подготвена во App Store, со нови пакети и поправки.','Ажурирај','Не сега'],
pl:['Dostępna nowa wersja','Wersja #1 jest gotowa w App Store – z nowymi pakietami i poprawkami.','Aktualizuj','Nie teraz'],
pt:['Nova versão disponível','A versão #1 já está na App Store, com novos pacotes e correções.','Atualizar','Agora não'],
ro:['Versiune nouă disponibilă','Versiunea #1 e gata în App Store, cu pachete noi și remedieri.','Actualizează','Nu acum'],
ru:['Доступна новая версия','Версия #1 уже в App Store: новые пакеты и исправления.','Обновить','Не сейчас'],
sq:['Ka version të ri','Versioni #1 është gati në App Store, me paketa të reja dhe rregullime.','Përditëso','Jo tani'],
sr:['Dostupna je nova verzija','Verzija #1 je spremna u App Store-u, sa novim paketima i ispravkama.','Ažuriraj','Ne sada'],
sw:['Toleo jipya lipo','Toleo #1 liko tayari kwenye App Store, likiwa na vifurushi vipya na marekebisho.','Sasisha','Si sasa'],
th:['มีเวอร์ชันใหม่','เวอร์ชัน #1 พร้อมแล้วใน App Store มีแพ็กใหม่และการแก้ไข','อัปเดต','ไว้ทีหลัง'],
tr:['Yeni sürüm mevcut','#1 sürümü App Store’da hazır; yeni paketler ve düzeltmelerle.','Güncelle','Şimdi değil'],
uk:['Доступна нова версія','Версія #1 уже в App Store: нові пакети та виправлення.','Оновити','Не зараз'],
ur:['نیا ورژن دستیاب ہے','ورژن #1 App Store پر تیار ہے، نئے پیکس اور اصلاحات کے ساتھ۔','اپ ڈیٹ کریں','ابھی نہیں'],
uz:['Yangi versiya chiqdi','#1 versiyasi App Store’da tayyor: yangi paketlar va tuzatishlar bilan.','Yangilash','Hozir emas'],
vi:['Đã có phiên bản mới','Phiên bản #1 đã có trên App Store, với gói mới và các bản sửa lỗi.','Cập nhật','Để sau'],
zh:['有新版本可用','#1 版本已在 App Store 上线，包含新内容包和修复。','更新','以后再说']};
function updT(i,v){const a=UPDT[LANG]||UPDT.en;return String(a[i]||UPDT.en[i]).replace('#1',v||'')}
function updCmp(a,b){a=String(a).split('.').map(n=>parseInt(n,10)||0);b=String(b).split('.').map(n=>parseInt(n,10)||0);for(let i=0;i<3;i++){const x=a[i]||0,y=b[i]||0;if(x!==y)return x>y?1:-1}return 0}
function updLookup(){return new Promise(res=>{const cb='__pdUpd'+Date.now();const s=document.createElement('script');let done=false;
 const end=v=>{if(done)return;done=true;try{delete window[cb]}catch(e){window[cb]=undefined}s.remove();res(v)};
 window[cb]=j=>{try{end(j&&j.results&&j.results[0]&&j.results[0].version||null)}catch(e){end(null)}};
 s.src=`https://itunes.apple.com/lookup?id=${UPD_APP}&country=us&callback=${cb}&t=${Math.floor(Date.now()/36e5)}`;s.onerror=()=>end(null);setTimeout(()=>end(null),8000);document.head.appendChild(s)})}
function updShow(v){if($('#pdUpd'))return;const rtl=['ar','ur'].includes(LANG);const d=document.createElement('div');d.id='pdUpd';d.setAttribute('role','dialog');if(rtl)d.dir='rtl';
 d.innerHTML=`<div class="upd-i">✨</div><div class="upd-x"><b>${esc(updT(0,v))}</b><span>${esc(updT(1,v))}</span><div class="upd-b"><button class="upd-go" onclick="pdUpdGo()">${esc(updT(2,v))}</button><button class="upd-no" onclick="pdUpdLater()">${esc(updT(3,v))}</button></div></div>`;
 d.dataset.v=v;document.body.appendChild(d);requestAnimationFrame(()=>requestAnimationFrame(()=>d.classList.add('on')));try{pdTrack('update_card_show',{v:String(v)})}catch(e){}}
function updHide(){const d=$('#pdUpd');if(!d)return;d.classList.remove('on');setTimeout(()=>d.remove(),350)}
window.pdUpdLater=function(){const d=$('#pdUpd');try{if(d)localStorage.setItem('pd-upd-skip',d.dataset.v)}catch(e){}updHide()};
window.pdUpdGo=function(){const d=$('#pdUpd');try{if(d)localStorage.setItem('pd-upd-skip',d.dataset.v);pdTrack('update_card_go',{v:String(d&&d.dataset.v)})}catch(e){}updHide();
 const u='itms-apps://apps.apple.com/app/id'+UPD_APP;try{window.location.href=u}catch(e){window.open('https://apps.apple.com/app/id'+UPD_APP,'_blank')}};
/* waits for a quiet moment: no open window, no first-run language sheet, not in the middle of an order */
function updWhenQuiet(v,n){n=n||0;if(n>40)return;const m=$('#modal'),busy=(m&&m.style.display==='flex')||$('#bxShop.on')||$('#tpMini')||document.body.classList.contains('tpcap');
 if(busy)return setTimeout(()=>updWhenQuiet(v,n+1),5000);updShow(v)}
async function updCheck(){try{const C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform()||C.getPlatform()!=='ios')return;
 const A=C.Plugins&&C.Plugins.App;if(!A||!A.getInfo)return;const info=await A.getInfo();const cur=info&&info.version;if(!cur)return;
 const store=await updLookup();if(!store||updCmp(store,cur)<=0)return;
 let skip='';try{skip=localStorage.getItem('pd-upd-skip')||''}catch(e){}if(skip===store)return;
 setTimeout(()=>updWhenQuiet(store),6000)}catch(e){}}
window.pdUpdTest=function(v){try{localStorage.removeItem('pd-upd-skip')}catch(e){}updShow(v||'1.8.2')};
setTimeout(updCheck,3000);
