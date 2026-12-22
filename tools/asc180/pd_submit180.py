"""Panonia Dropshipping 1.8.0: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.8.0")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.8.0:\n- Unlimited free imports from China, Vietnam, India, Serbia, Italy, Portugal, Poland, Mexico and the USA.\n- Trade points ★: every finished import worth $1,500 or more gives 1 ★ (up to 6 a day). Unlock every country, level and market just by playing - or right away with a purchase.\n- New 'Your trading path' screen.\n- Smoother screens: no more flickering cards and popups.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.",
"de": "Neu in 1.8.0:\n- Unbegrenzte kostenlose Importe aus China, Vietnam, Indien, Serbien, Italien, Portugal, Polen, Mexiko und den USA.\n- Handelspunkte ★: Jeder abgeschlossene Import ab $1.500 bringt 1 ★ (bis zu 6 pro Tag). Schalte jedes Land, jedes Level und jeden Markt einfach durch Spielen frei - oder sofort per Kauf.\n- Neuer Bildschirm „Dein Handelsweg“.\n- Flüssigere Bildschirme: kein Flackern mehr bei Karten und Fenstern.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.",
"es": "Novedades en 1.8.0:\n- Importaciones gratis e ilimitadas desde China, Vietnam, India, Serbia, Italia, Portugal, Polonia, México y EE. UU.\n- Puntos de comercio ★: cada importación terminada de $1,500 o más da 1 ★ (hasta 6 al día). Desbloquea cada país, nivel y mercado solo jugando, o al instante con una compra.\n- Nueva pantalla «Tu camino comercial».\n- Pantallas más fluidas: sin parpadeos en tarjetas y ventanas.\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.",
"fr": "Nouveautés de la 1.8.0 :\n- Importations gratuites et illimitées depuis la Chine, le Vietnam, l'Inde, la Serbie, l'Italie, le Portugal, la Pologne, le Mexique et les USA.\n- Points commerce ★ : chaque importation terminée de 1 500 $ ou plus rapporte 1 ★ (jusqu'à 6 par jour). Débloque chaque pays, niveau et marché en jouant, ou tout de suite par un achat.\n- Nouvel écran « Ton parcours de commerçant ».\n- Écrans plus fluides : plus de clignotement des cartes et fenêtres.\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
"it": "Novità della 1.8.0:\n- Importazioni gratuite e illimitate da Cina, Vietnam, India, Serbia, Italia, Portogallo, Polonia, Messico e USA.\n- Punti commercio ★: ogni importazione completata da $1.500 o più dà 1 ★ (fino a 6 al giorno). Sblocca ogni paese, livello e mercato giocando, oppure subito con un acquisto.\n- Nuova schermata «Il tuo percorso commerciale».\n- Schermate più fluide: niente più sfarfallio di schede e finestre.\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
"pt": "Novidades na 1.8.0:\n- Importações grátis e ilimitadas da China, Vietnã, Índia, Sérvia, Itália, Portugal, Polônia, México e EUA.\n- Pontos de comércio ★: cada importação concluída de $1.500 ou mais dá 1 ★ (até 6 por dia). Desbloqueie cada país, nível e mercado só jogando, ou na hora com uma compra.\n- Nova tela «Seu caminho no comércio».\n- Telas mais suaves: sem cartões e janelas piscando.\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.",
"ru": "Новое в 1.8.0:\n- Бесплатный и неограниченный импорт из Китая, Вьетнама, Индии, Сербии, Италии, Португалии, Польши, Мексики и США.\n- Торговые очки ★: каждый завершённый импорт от $1500 даёт 1 ★ (до 6 в день). Открывай любую страну, уровень и рынок просто играя — или сразу покупкой.\n- Новый экран «Твой торговый путь».\n- Экраны стали плавнее: карточки и окна больше не мигают.\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.",
"uk": "Нове у 1.8.0:\n- Безкоштовний і необмежений імпорт з Китаю, В'єтнаму, Індії, Сербії, Італії, Португалії, Польщі, Мексики та США.\n- Торгові бали ★: кожен завершений імпорт від $1500 дає 1 ★ (до 6 на день). Відкривай кожну країну, рівень і ринок просто граючи — або одразу покупкою.\n- Новий екран «Твій торговий шлях».\n- Плавніші екрани: картки й вікна більше не блимають.\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
"pl": "Nowości w 1.8.0:\n- Darmowy i nielimitowany import z Chin, Wietnamu, Indii, Serbii, Włoch, Portugalii, Polski, Meksyku i USA.\n- Punkty handlowe ★: każdy zakończony import za co najmniej $1500 daje 1 ★ (do 6 dziennie). Odblokuj każdy kraj, poziom i rynek po prostu grając - albo od razu zakupem.\n- Nowy ekran „Twoja ścieżka handlowa”.\n- Płynniejsze ekrany: karty i okna już nie migają.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.",
"tr": "1.8.0'daki yenilikler:\n- Çin, Vietnam, Hindistan, Sırbistan, İtalya, Portekiz, Polonya, Meksika ve ABD'den ücretsiz ve sınırsız ithalat.\n- Ticaret puanı ★: $1.500 veya üzeri her tamamlanan ithalat 1 ★ verir (günde en fazla 6). Her ülkeyi, seviyeyi ve pazarı sadece oynayarak ya da hemen satın alarak aç.\n- Yeni «Ticaret yolun» ekranı.\n- Daha akıcı ekranlar: kartlar ve pencereler artık titremiyor.\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
"ja": "1.8.0の新機能:\n- 中国、ベトナム、インド、セルビア、イタリア、ポルトガル、ポーランド、メキシコ、アメリカから無料で無制限に輸入。\n- トレードポイント★：$1,500以上の輸入を完了するごとに1★（1日最大6個）。すべての国、レベル、市場をプレイだけで解放、または購入ですぐに解放。\n- 新しい「貿易ロード」画面。\n- 画面がよりスムーズに：カードやポップアップのちらつきを解消。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。",
"ko": "1.8.0 새로운 기능:\n- 중국, 베트남, 인도, 세르비아, 이탈리아, 포르투갈, 폴란드, 멕시코, 미국에서 무료 무제한 수입.\n- 무역 포인트 ★: $1,500 이상 수입을 완료할 때마다 1 ★(하루 최대 6개). 모든 국가, 레벨, 마켓을 플레이만으로 잠금 해제하거나 구매로 바로 해제하세요.\n- 새로운 '나의 무역 로드' 화면.\n- 더 부드러운 화면: 카드와 팝업 깜빡임 해결.\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.",
"zh-Hans": "1.8.0 新内容:\n- 从中国、越南、印度、塞尔维亚、意大利、葡萄牙、波兰、墨西哥和美国免费无限进口。\n- 贸易点 ★：每完成一笔 $1,500 及以上的进口获得 1 ★（每天最多 6 个）。只要玩就能解锁所有国家、等级和市场，也可以购买立即解锁。\n- 全新“你的贸易之路”界面。\n- 界面更流畅：卡片和弹窗不再闪烁。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。",
"ar": "الجديد في 1.8.0:\n- استيراد مجاني وغير محدود من الصين وفيتنام والهند وصربيا وإيطاليا والبرتغال وبولندا والمكسيك والولايات المتحدة.\n- نقاط التجارة ★: كل عملية استيراد مكتملة بقيمة 1500$ أو أكثر تمنح 1 ★ (حتى 6 يوميًا). افتح كل دولة ومستوى وسوق باللعب فقط، أو فورًا بعملية شراء.\n- شاشة جديدة «طريقك التجاري».\n- شاشات أكثر سلاسة: لا وميض بعد الآن في البطاقات والنوافذ.\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية."
}
def wn_for(locale):
    l = locale.lower()
    for k in (locale, l.split("-")[0]):
        if k in WN: return WN[k]
    if l.startswith("zh"): return WN["zh-Hans"]
    return WN["en"]
WHATS_NEW = WN["en"]
KEYWORDS = "ecommerce,tycoon,shop,store,wholesale,sourcing,china,trade,cargo,logistics,entrepreneur,customs"
SUBTITLE = "Import & Sell Business Sim"
IAP = {}
NEW_PIDS = []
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
