import json,os,subprocess,sys
subprocess.run(['python3','/home/claude/nina/build.py'],check=True,cwd='/home/claude/nina')
F='/home/claude/import-academy/index.html'
s=open(F).read()
en=json.load(open('en.json'));keys=[k for k,_ in en]
T={k:{'en':v} for k,v in en}
for f in sorted(os.listdir('tr')):
    lg=f[:-5];arr=json.load(open('tr/'+f))
    assert len(arr)==len(keys),(lg,len(arr),len(keys))
    for k,v in zip(keys,arr):T[k][lg]=v
js=open('boost.js').read().replace('/*BST*/{}/*BST_END*/',json.dumps(T,ensure_ascii=False))
import base64
PH={}
for n in ['of1','of2','of3','wh1','wh2','wh3','mapold','mapnew']:
    p='/home/claude/boost/photos/'+n+'.jpg'
    if os.path.exists(p):PH[n]='data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
js=js.replace('/*BXPH*/{}/*BXPH_END*/',json.dumps(PH))+'\n'+open('china.js').read()+'\n'+open('uk.js').read()+'\n'+open('au.js').read()+'\n'+open('cp.js').read()+'\n'+open('usmap.js').read().replace('/*USST*/{}/*USST_END*/',open('usst.json').read()).replace('USBAN_IMG',"'data:image/jpeg;base64,"+base64.b64encode(open('plphotos_chi_ban.jpg','rb').read()).decode()+"'").replace('${USBAN_SVG}',open('usban_svg.txt').read().replace('`','').replace('${','$ {'))+'\n'+open('pl.js').read().replace('/*PLPH*/{}/*PLPH_END*/',json.dumps({f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('plphotos/'+f,'rb').read()).decode() for f in os.listdir('plphotos')}))+'\n'+open('prowel.js').read()+'\n'+open('pwc.js').read().replace('/*PWCP*/{}/*PWCP_END*/',json.dumps({f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('pwcphotos/'+f,'rb').read()).decode() for f in os.listdir('pwcphotos')})).replace('/*PWCM*/{}/*PWCM_END*/',open('pwc_maps.json').read())+'\n'+open('af.js').read().replace('/*AFP*/[]/*AFP_END*/',open('af_polys.json').read())+'\n'+open('prohub.js').read()+'\n'+open('afpro.js').read()+'\n'+open('noquiz.js').read()+'\n'+open('share.js').read().replace('/*SHP*/{}/*SHP_END*/',json.dumps({f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('sharephotos/'+f,'rb').read()).decode() for f in os.listdir('sharephotos')}))+'\n'+open('cv.js').read()+'\n'+open('flagfix.js').read()+'\n'+open('tx.js').read().replace('/*TXD*/{}/*TXD_END*/',(open('tr150/txd_all.json').read() if os.path.exists('tr150/txd_all.json') else open('tr140/txd.json').read()))
css=open('boost.css').read()+open('china.css').read()+open('au.css').read()+open('pl.css').read()+open('usmap.css').read()+open('prowel.css').read()+open('pwc.css').read()+open('af.css').read()+open('share.css').read()+open('noquiz.css').read()+open('prohub.css').read()+open('cv.css').read()+open('afpro.css').read()
i=s.find('</style>');s=s[:i]+css+s[i:]
i=s.find('window.IA={');s=s[:i]+js+'\n'+s[i:]
ex='hubOpen,hubGo,hubBack,hubClose,hubSet,hubCoGo,hubInfoGo,hubNextPack,nqUsa,shOpen,shShare,shClose,afOpen,afChip,afSend,afOffer,afPick,afCity,afCoGo,pwcNext,pwcSetup,pwcPick,pwcSet,pwcGo,pwcWelcome,bxItem,bxLookPick:bxLookPickGet,bxBuyLook,bxUseLook,bxShop,bxShopClose,bxBuy,bxGrant,bxLvl,bxPlay,bxTrend,bxTrendUse,bxPhotos,bxPhotoUse,bxW2Pick,bxW2Open,bxSplitInfo,bxUsa,bxUsaCity,bxUsaAns,bxUsaNext,bxUsaPrice,bxCityList,bxLook,bxOfficeNext,bxMapSet,toast,cnOpen,cnClose,cnHome,cnTap,cnStart,cnPick,cnNeg,cnTerms,cnSet,cnChecks,cnTog,cnRoute,cnGo,cnHK,cnAns,cnFair,cnSchool,cnPack,cnS,cnZoom,cnFit,cnBrand,cnBr,cnBrNext,ukOpen,ukClose,ukHome,ukStep,ukNext,ukAns,ukOff,ukReg,ukCity,ukImport,ukPick,ukPlug,ukRoute,ukGo,ukSetP,ukSell,ukAns2,ukCert,ukZoom,ukFit,ukS,bxStarTap,cpOpen,cpClose,cpHome,cpStep,cpNext,cpAns,cpCity,cpNameGo,cpFinal,cpCert,cpZoom,cpFit,aeImport,aePick,aeGo,aeSetP,aeSell,aeAns2,chPick,chNext,roClose,roBuy,auOpen,auClose,auHome,auStep,auNext,auAns,auOff,auReg,auCity,auImport,auPick,auPlug,auDoc,auGo,auSetP,auSell,auAns2,auCert,auZoom,auFit,auS,plOpen,plClose,plTab,plItem,plBuy,plSell,plLux,plLuxBuy,plSheetClose,slots,slotSave,slotLoad,ngSave,plToUsa,pwSetup,pwCity,pwShip,pwOther,pwGo,pwWelcome,'
s=s.replace('window.IA={','window.IA={'+ex,1)
s=s.replace('maxW=window.__nnFit?FW+160:Math.min(FW+240,(FH+180)/asp)','maxW=FW+240') # FIXMAXW
open(F,'w').write(s)
print('ok langs',len(os.listdir('tr')),'keys',len(keys))
