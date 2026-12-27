"""Panonia Dropshipping 1.9.1: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.9.1")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.9.1:\n- Neon night map: a new dark map look, now the default. Tap the paint button next to the zoom buttons to choose Neon, Classic or Bright.\n- New players get a welcome gift: Florence fashion from Italy and a short guided first trade.\n- New optional purchase All of Italy: Florence fashion and Italian espresso machines without waiting for Level 4. Also in News.\n- Small fixes. Game money only.",
"de": "Neu in 1.9.1:\n- Neon-Nachtkarte: ein neuer dunkler Kartenlook, jetzt Standard. Tippe auf den Farb-Button neben den Zoom-Tasten für Neon, Klassisch oder Hell.\n- Neue Spieler bekommen ein Willkommensgeschenk: Mode aus Florenz und einen kurzen geführten ersten Handel.\n- Neuer optionaler Kauf Ganz Italien: Mode aus Florenz und italienische Espressomaschinen ohne Warten auf Level 4. Auch in den News.\n- Kleine Verbesserungen. Nur Spielgeld.",
"es": "Novedades en 1.9.1:\n- Mapa noche neón: un nuevo aspecto oscuro, ahora por defecto. Toca el botón de pintura junto a los botones de zoom para elegir Neón, Clásico o Claro.\n- Los jugadores nuevos reciben un regalo: moda de Florencia y un breve primer comercio guiado.\n- Nueva compra opcional Toda Italia: moda de Florencia y cafeteras espresso italianas sin esperar al Nivel 4. También en Noticias.\n- Pequeñas mejoras. Solo dinero del juego.",
"fr": "Nouveautés de la 1.9.1 :\n- Carte nuit néon : un nouveau look sombre, désormais par défaut. Touche le bouton peinture à côté des boutons de zoom pour choisir Néon, Classique ou Clair.\n- Les nouveaux joueurs reçoivent un cadeau : la mode de Florence et un court premier échange guidé.\n- Nouvel achat facultatif Toute l’Italie : mode de Florence et machines à espresso italiennes sans attendre le Niveau 4. Aussi dans les Nouveautés.\n- Petites corrections. Argent du jeu uniquement.",
"it": "Novità della 1.9.1:\n- Mappa notte al neon: un nuovo look scuro, ora predefinito. Tocca il pulsante colore accanto ai pulsanti dello zoom per scegliere Neon, Classica o Chiara.\n- I nuovi giocatori ricevono un regalo: la moda di Firenze e un breve primo scambio guidato.\n- Nuovo acquisto facoltativo Tutta l’Italia: moda di Firenze e macchine espresso italiane senza aspettare il Livello 4. Anche nelle Novità.\n- Piccole correzioni. Solo denaro di gioco.",
"pt": "Novidades na 1.9.1:\n- Mapa noite neon: um novo visual escuro, agora padrão. Toque no botão de cor ao lado dos botões de zoom para escolher Neon, Clássico ou Claro.\n- Novos jogadores ganham um presente: moda de Florença e uma primeira troca guiada curta.\n- Nova compra opcional Itália inteira: moda de Florença e máquinas de espresso italianas sem esperar o Nível 4. Também em Novidades.\n- Pequenas correções. Apenas dinheiro do jogo.",
"ru": "Новое в 1.9.1:\n- Неоновая ночная карта: новый тёмный вид, теперь по умолчанию. Нажмите кнопку палитры рядом с кнопками масштаба: Неон, Классика или Светлая.\n- Новые игроки получают подарок: моду Флоренции и короткую первую сделку с подсказками.\n- Новая необязательная покупка «Вся Италия»: мода Флоренции и итальянские кофемашины без ожидания уровня 4. Также в Новостях.\n- Мелкие исправления. Только игровые деньги.",
"uk": "Нове у 1.9.1:\n- Неонова нічна мапа: новий темний вигляд, тепер за замовчуванням. Натисніть кнопку палітри біля кнопок масштабу: Неон, Класика або Світла.\n- Нові гравці отримують подарунок: моду Флоренції та коротку першу угоду з підказками.\n- Нова необов’язкова покупка «Уся Італія»: мода Флоренції та італійські кавомашини без очікування рівня 4. Також у Новинах.\n- Дрібні виправлення. Лише ігрові гроші.",
"pl": "Nowości w 1.9.1:\n- Neonowa nocna mapa: nowy ciemny wygląd, teraz domyślny. Stuknij przycisk palety obok przycisków powiększenia: Neon, Klasyczna lub Jasna.\n- Nowi gracze dostają prezent: modę z Florencji i krótką pierwszą transakcję z przewodnikiem.\n- Nowy opcjonalny zakup Całe Włochy: moda z Florencji i włoskie ekspresy bez czekania na Poziom 4. Także w Nowościach.\n- Drobne poprawki. Tylko pieniądze z gry.",
"tr": "1.9.1'deki yenilikler:\n- Neon gece haritası: yeni koyu görünüm, artık varsayılan. Neon, Klasik veya Parlak için yakınlaştırma düğmelerinin yanındaki palet düğmesine dokun.\n- Yeni oyunculara hediye: Floransa modası ve kısa, rehberli ilk ticaret.\n- Yeni isteğe bağlı satın alma Tüm İtalya: Seviye 4'ü beklemeden Floransa modası ve İtalyan espresso makineleri. Haberler'de de var.\n- Küçük düzeltmeler. Yalnızca oyun parası.",
"ja": "1.9.1の新機能:\n- ネオンナイトマップ：新しいダークな見た目が標準に。ズームボタンの横のパレットボタンでネオン、クラシック、ブライトを選べます。\n- 新しいプレイヤーへのプレゼント：フィレンツェのファッションと短いガイド付きの最初の取引。\n- 新しい任意の購入「イタリアすべて」：レベル4を待たずにフィレンツェのファッションとイタリアのエスプレッソマシン。ニュースからも。\n- 細かな修正。ゲーム内のお金のみ。",
"ko": "1.9.1 새로운 기능:\n- 네온 나이트 지도: 새로운 어두운 지도가 기본값이 되었습니다. 확대 버튼 옆 팔레트 버튼에서 네온, 클래식, 밝게를 고르세요.\n- 새 플레이어 선물: 피렌체 패션과 짧은 안내형 첫 거래.\n- 새 선택 구매 이탈리아 전체: 레벨 4를 기다리지 않고 피렌체 패션과 이탈리아 에스프레소 머신. 뉴스에서도 볼 수 있어요.\n- 작은 수정. 게임 머니만 사용.",
"zh-Hans": "1.9.1 新内容:\n- 霓虹夜间地图：全新深色外观，现为默认。点击缩放按钮旁的调色板按钮可选霓虹、经典或明亮。\n- 新玩家礼物：佛罗伦萨时尚和一次简短的引导式首笔交易。\n- 新的可选购买“意大利全部”：无需等到第4级即可获得佛罗伦萨时尚和意大利咖啡机。也可在新闻中找到。\n- 小幅修复。仅限游戏货币。",
"ar": "الجديد في 1.9.1:\n- خريطة ليل النيون: مظهر داكن جديد أصبح الافتراضي. اضغط زر الألوان بجانب أزرار التكبير لاختيار نيون أو كلاسيكي أو فاتح.\n- هدية للاعبين الجدد: أزياء فلورنسا وأول صفقة قصيرة بإرشاد.\n- شراء اختياري جديد «إيطاليا كاملة»: أزياء فلورنسا وآلات الإسبريسو الإيطالية دون انتظار المستوى 4. متاح أيضًا في الأخبار.\n- إصلاحات صغيرة. أموال اللعبة فقط."
}

def wn_for(locale):
    l = locale.lower()
    for k in (locale, l.split("-")[0]):
        if k in WN: return WN[k]
    if l.startswith("zh"): return WN["zh-Hans"]
    return WN["en"]
WHATS_NEW = WN["en"]
KEYWORDS = "tycoon,ecommerce,store,trade,cargo,shipping,logistics,customs,wholesale,startup,simulator,export"
SUBTITLE = "Import & Sell Business Game"
DESC = "Ever wondered how small sellers bring products from China, India or Europe and sell them online? Panonia Dropshipping is a dropshipping and import business game where you play the whole journey – step by step, in simple words.\n\nHOW IT WORKS\n• Pick where to sell: USA, UK, China, Australia, Dubai, Africa and more.\n• Choose a product and a factory, agree the price and pay the deposit.\n• Watch production, then ship by plane, ship, train or truck – and follow your goods live on the world map.\n• Learn the real documents and rules: proforma invoice, packing list, Bill of Lading, customs, duties and product safety – each explained in one sentence.\n• Publish in Panonia, the in-game shop, and watch orders roll in across the country.\n• Grow from your first container to a global trade company.\n\nPLAY FOR FREE, UNLOCK BY PLAYING\nStart free. Every country and market can also be unlocked with stars you earn by playing. If you don't want to wait, you can unlock levels and packs with one-time purchases – no subscription.\n\nWHAT'S INSIDE\n• Levels: Scale Up, Own Brand, Big Store, USA Online Sale\n• Country Pro packs: USA, China, UK, Australia, Dubai, Switzerland, Korea, Japan, Brazil Pro and Africa Pro\n• New in Europe: Iberia Pro (Portugal, Spain) and Central Europe (Austria, Hungary, Slovakia, Czechia, Poland)\n• Markets: Fashion industry, Outdoor & Ski, Flowers, Holland, Yachts, Car trade, Tech & Gaming, Seafood and more\n• Weekly challenges with star rewards – calm, no timers\n• Everything pack: every level, country, market and style item in one purchase\n• Your Custom Version: a version of the game with your brand and products for your class, school or team\n\nYOUR LANGUAGE\nThe game is in English, with a translation in your own language – 30 languages, including Spanish, Portuguese, Russian, Serbian, Arabic, Hindi, Japanese and Korean.\n\nPLEASE NOTE\nPanonia Dropshipping is an educational game played with game money only. Panonia is a fictional shop; suppliers, prices, freight and duty rates are simplified examples. The game does not promise any real earnings. Before a real import, check official sources (for example hts.usitc.gov and cbp.gov) and talk to a licensed customs broker."
PROMO = "New: the Everything pack – every level, country and market in one purchase. Pick where to sell – USA, UK, China or Africa – ship it and watch the orders roll in."
NEWLOC = {"en-GB": ("Import & Sell Business Game", "empire,manager,company,factory,warehouse,container,supplier,seller,profit,money,entrepreneur,china"), "es-MX": ("Importa y vende – juego", "negocio,tienda,emprendedor,importar,comercio,simulador,empresa,envios,aduana,ventas,mayoreo,juego")}
IAP = {}
NEW_PIDS = ["pd_italy_all"]
def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISS, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, PEM,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})
def call(method, path, body=None, params=None, ok=(200, 201, 204), soft=False):
    url = path if path.startswith("http") else API + path
    for attempt in range(5):
        r = requests.request(method, url, json=body, params=params,
                             headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(5 * (attempt + 1)); continue
        break
    if r.status_code not in ok:
        print("ERR", method, path, r.status_code, r.text[:1500])
        if soft: return None
        raise SystemExit(1)
    return r.json() if r.text else {}

# 0. state of existing versions
for v in call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 5})["data"]:
    print("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])

# 1. rename the two in-app purchases (English display name + description)
for iid, (name, desc) in IAP.items():
    st = call("GET", f"/v2/inAppPurchases/{iid}", soft=True)
    print("iap", iid, st and st["data"]["attributes"].get("state"))
    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations", soft=True)
    for loc in (locs or {}).get("data", []):
        call("PATCH", f"/v1/inAppPurchaseLocalizations/{loc['id']}", {"data": {"type": "inAppPurchaseLocalizations",
             "id": loc["id"], "attributes": {"name": name, "description": desc}}}, soft=True)
        print("  renamed", loc["attributes"]["locale"], "->", name)

# 2. wait for the processed build
build = None
for i in range(90):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": VERSION,
                                          "sort": "-uploadedDate", "limit": 5})
    print("builds:", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= int(os.environ.get("MIN_BUILD", "0"))]
    if valid: build = valid[0]; break
    time.sleep(60)
if not build: print("No processed build"); raise SystemExit(1)
bid = build["id"]
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# 3. version
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": VERSION, "filter[platform]": "IOS"})["data"]
if vs: vid = vs[0]["id"]
else:
    vid = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": VERSION, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
print("version", VERSION, vid, "build", build["attributes"]["version"])
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": wn_for(loc["attributes"]["locale"])}}})
    print("whats new:", loc["attributes"]["locale"])

nn = lambda d: {k: v for k, v in d.items() if v is not None}
# 3b. store texts (ASO 1.9.0): en-US description/keywords/promo, subtitle; new en-GB + es-MX localizations
locs = call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]
have = {l["attributes"]["locale"]: l for l in locs}
if "en-US" in have:
    call("PATCH", f"/v1/appStoreVersionLocalizations/{have['en-US']['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": have["en-US"]["id"],
         "attributes": {"description": DESC, "keywords": KEYWORDS, "promotionalText": PROMO}}}, soft=True); print("aso en-US")
infos = call("GET", f"/v1/apps/{APP_ID}/appInfos")["data"]
info = next((i for i in infos if i["attributes"].get("appStoreState") in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "WAITING_FOR_REVIEW") or i["attributes"].get("state") in ("PREPARE_FOR_SUBMISSION",)), infos[0])
ilocs = {l["attributes"]["locale"]: l for l in call("GET", f"/v1/appInfos/{info['id']}/appInfoLocalizations", params={"limit": 50})["data"]}
if "en-US" in ilocs:
    call("PATCH", f"/v1/appInfoLocalizations/{ilocs['en-US']['id']}", {"data": {"type": "appInfoLocalizations", "id": ilocs["en-US"]["id"], "attributes": {"subtitle": SUBTITLE}}}, soft=True); print("subtitle en-US")
for loc, (sub, kw) in NEWLOC.items():
    if loc not in ilocs:
        call("POST", "/v1/appInfoLocalizations", {"data": {"type": "appInfoLocalizations", "attributes": nn({"locale": loc, "name": "Panonia Dropshipping", "subtitle": sub,
             "privacyPolicyUrl": (ilocs.get("en-US") or {}).get("attributes", {}).get("privacyPolicyUrl")}),
             "relationships": {"appInfo": {"data": {"type": "appInfos", "id": info["id"]}}}}}, soft=True); print("app info loc", loc)
    have2 = {l["attributes"]["locale"]: l for l in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]}
    if loc in have2:
        call("PATCH", f"/v1/appStoreVersionLocalizations/{have2[loc]['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": have2[loc]["id"],
             "attributes": nn({"description": DESC, "keywords": kw, "whatsNew": wn_for(loc), "promotionalText": PROMO,
             "supportUrl": (have.get("en-US") or {}).get("attributes", {}).get("supportUrl"), "marketingUrl": (have.get("en-US") or {}).get("attributes", {}).get("marketingUrl")})}}, soft=True); print("version loc patched", loc)
    elif loc not in have:
        call("POST", "/v1/appStoreVersionLocalizations", {"data": {"type": "appStoreVersionLocalizations", "attributes": nn({"locale": loc, "description": DESC,
             "keywords": kw, "whatsNew": wn_for(loc), "promotionalText": PROMO,
             "supportUrl": (have.get("en-US") or {}).get("attributes", {}).get("supportUrl"), "marketingUrl": (have.get("en-US") or {}).get("attributes", {}).get("marketingUrl")}),
             "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}}, soft=True); print("version loc", loc)

# 4. submit
ex = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[state]": "READY_FOR_REVIEW", "filter[platform]": "IOS"})["data"]
if ex:
    rid = ex[0]["id"]; print("reusing draft submission", rid)
else:
    rid = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
print("SUBMITTED for review:", r["data"]["attributes"].get("state"))
# renamed in-app purchases go to review too (ignored if Apple doesn't need it)
for iid in IAP:
    call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
          "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
# new country packs + any purchase still waiting to be submitted go to review with this version
allp = {}
nxt = f"/v1/apps/{APP_ID}/inAppPurchasesV2"; params = {"limit": 200}
while nxt:
    d = call("GET", nxt, params=params); params = None
    for x in d["data"]: allp[x["attributes"]["productId"]] = x
    nxt = d.get("links", {}).get("next")
for pid, x in sorted(allp.items()):
    st = x["attributes"].get("state")
    if pid in NEW_PIDS or st in ("READY_TO_SUBMIT",):
        call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
              "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": x["id"]}}}}}, soft=True)
        st2 = call("GET", f"/v2/inAppPurchases/{x['id']}", soft=True)
        print("iap", pid, st, "->", st2 and st2["data"]["attributes"].get("state"))
    else:
        print("iap", pid, st)
print("done")
