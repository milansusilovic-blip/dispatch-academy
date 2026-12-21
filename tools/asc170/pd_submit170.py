"""Panonia Dropshipping 1.7.0: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.7.0")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.7.0:\n- Fashion industry: tap the pink button on the map - China, Italy, Turkey, France, Spain and Portugal light up. Bags, leather, denim, perfume, shoes - with real rules: labels, origin, no fake brands.\n- New market packs: Flowers (Colombia), Holland, Yachts, Car Trade and Serbia Pro.\n- Smart offer to open a company abroad after your first imports.\n- 'Write to us' button: ask, suggest a product or a country.\n- The date now sits under the game name, so the map is freer.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.",
"de": "Neu in 1.7.0:\n- Modeindustrie: Tippe auf den rosa Knopf auf der Karte - China, Italien, Türkei, Frankreich, Spanien und Portugal leuchten auf. Taschen, Leder, Denim, Parfüm, Schuhe - mit echten Regeln: Etiketten, Herkunft, keine Fälschungen.\n- Neue Marktpakete: Blumen (Kolumbien), Holland, Yachten, Autohandel und Serbia Pro.\n- Kluges Angebot für eine Firma im Ausland nach deinen ersten Importen.\n- Knopf „Schreib uns“: frage oder schlage ein Produkt oder Land vor.\n- Das Datum steht jetzt unter dem Spielnamen, die Karte ist freier.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.",
"es": "Novedades en 1.7.0:\n- Industria de la moda: toca el botón rosa del mapa y se iluminan China, Italia, Turquía, Francia, España y Portugal. Bolsos, piel, denim, perfume, zapatos - con reglas reales: etiquetas, origen, sin falsificaciones.\n- Nuevos paquetes: Flores (Colombia), Holanda, Yates, Comercio de coches y Serbia Pro.\n- Oferta inteligente para abrir una empresa en el extranjero tras tus primeras importaciones.\n- Botón «Escríbenos»: pregunta o sugiere un producto o país.\n- La fecha ahora está bajo el nombre del juego y el mapa queda más libre.\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.",
"fr": "Nouveautés de la 1.7.0 :\n- Industrie de la mode : touche le bouton rose sur la carte - la Chine, l'Italie, la Turquie, la France, l'Espagne et le Portugal s'allument. Sacs, cuir, denim, parfum, chaussures - avec les vraies règles : étiquettes, origine, pas de contrefaçons.\n- Nouveaux packs : Fleurs (Colombie), Hollande, Yachts, Commerce de voitures et Serbia Pro.\n- Offre intelligente pour créer une société à l'étranger après tes premiers imports.\n- Bouton « Écris-nous » : pose une question ou propose un produit ou un pays.\n- La date est maintenant sous le nom du jeu, la carte est plus libre.\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
"it": "Novità della 1.7.0:\n- Industria della moda: tocca il pulsante rosa sulla mappa - si accendono Cina, Italia, Turchia, Francia, Spagna e Portogallo. Borse, pelle, denim, profumi, scarpe - con regole vere: etichette, origine, niente falsi.\n- Nuovi pacchetti: Fiori (Colombia), Olanda, Yacht, Commercio auto e Serbia Pro.\n- Offerta intelligente per aprire un'azienda all'estero dopo le prime importazioni.\n- Pulsante «Scrivici»: fai una domanda o proponi un prodotto o un paese.\n- La data ora è sotto il nome del gioco, la mappa è più libera.\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
"pt": "Novidades na 1.7.0:\n- Indústria da moda: toque no botão rosa do mapa - China, Itália, Turquia, França, Espanha e Portugal se acendem. Bolsas, couro, jeans, perfume, sapatos - com regras reais: etiquetas, origem, sem falsificações.\n- Novos pacotes: Flores (Colômbia), Holanda, Iates, Comércio de carros e Serbia Pro.\n- Oferta inteligente para abrir uma empresa no exterior depois das primeiras importações.\n- Botão «Escreva para nós»: pergunte ou sugira um produto ou país.\n- A data agora fica sob o nome do jogo e o mapa fica mais livre.\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.",
"ru": "Новое в 1.7.0:\n- Индустрия моды: нажми розовую кнопку на карте — загорятся Китай, Италия, Турция, Франция, Испания и Португалия. Сумки, кожа, деним, парфюм, обувь — с настоящими правилами: этикетки, происхождение, никаких подделок.\n- Новые пакеты: Цветы (Колумбия), Голландия, Яхты, Торговля автомобилями и Serbia Pro.\n- Умное предложение открыть компанию за границей после первых импортов.\n- Кнопка «Напиши нам»: задай вопрос или предложи товар или страну.\n- Дата теперь под названием игры, карта стала свободнее.\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.",
"uk": "Нове у 1.7.0:\n- Індустрія моди: натисни рожеву кнопку на мапі — засвітяться Китай, Італія, Туреччина, Франція, Іспанія та Португалія. Сумки, шкіра, денім, парфуми, взуття — зі справжніми правилами: етикетки, походження, жодних підробок.\n- Нові пакети: Квіти (Колумбія), Голландія, Яхти, Торгівля авто та Serbia Pro.\n- Розумна пропозиція відкрити компанію за кордоном після перших імпортів.\n- Кнопка «Напиши нам»: постав питання або запропонуй товар чи країну.\n- Дата тепер під назвою гри, мапа вільніша.\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
"pl": "Nowości w 1.7.0:\n- Przemysł mody: dotknij różowego przycisku na mapie - podświetlą się Chiny, Włochy, Turcja, Francja, Hiszpania i Portugalia. Torebki, skóra, denim, perfumy, buty - z prawdziwymi zasadami: metki, pochodzenie, żadnych podróbek.\n- Nowe pakiety: Kwiaty (Kolumbia), Holandia, Jachty, Handel autami i Serbia Pro.\n- Mądra oferta otwarcia firmy za granicą po pierwszych importach.\n- Przycisk „Napisz do nas”: zapytaj lub zaproponuj produkt albo kraj.\n- Data jest teraz pod nazwą gry, mapa jest wolniejsza.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.",
"tr": "1.7.0'daki yenilikler:\n- Moda endüstrisi: haritadaki pembe düğmeye dokun - Çin, İtalya, Türkiye, Fransa, İspanya ve Portekiz yanar. Çanta, deri, denim, parfüm, ayakkabı - gerçek kurallarla: etiket, menşe, sahte yok.\n- Yeni paketler: Çiçek (Kolombiya), Hollanda, Yatlar, Araba Ticareti ve Serbia Pro.\n- İlk ithalatlarından sonra yurt dışında şirket açmak için akıllı teklif.\n- «Bize yaz» düğmesi: soru sor ya da ürün veya ülke öner.\n- Tarih artık oyun adının altında, harita daha ferah.\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
"ja": "1.7.0の新機能:\n- ファッション業界：地図のピンクのボタンをタップすると、中国、イタリア、トルコ、フランス、スペイン、ポルトガルが光ります。バッグ、レザー、デニム、香水、靴 — ラベル、原産地、偽物禁止など本物のルール付き。\n- 新しい市場パック：フラワー（コロンビア）、オランダ、ヨット、自動車取引、Serbia Pro。\n- 最初の輸入の後、海外で会社を開くお得なオファー。\n- 「お問い合わせ」ボタン：質問や商品・国の提案ができます。\n- 日付はゲーム名の下に移動し、地図が見やすくなりました。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。",
"ko": "1.7.0 새로운 기능:\n- 패션 산업: 지도의 분홍 버튼을 누르면 중국, 이탈리아, 튀르키예, 프랑스, 스페인, 포르투갈이 빛나요. 가방, 가죽, 데님, 향수, 신발 — 라벨, 원산지, 가품 금지 등 실제 규칙과 함께.\n- 새 마켓 팩: 꽃(콜롬비아), 네덜란드, 요트, 자동차 무역, Serbia Pro.\n- 첫 수입 후 해외 회사 설립 스마트 제안.\n- '문의하기' 버튼: 질문하거나 상품·국가를 제안하세요.\n- 날짜가 게임 이름 아래로 이동해 지도가 더 넓어졌어요.\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.",
"zh-Hans": "1.7.0 新内容:\n- 时尚产业：点击地图上的粉色按钮，中国、意大利、土耳其、法国、西班牙和葡萄牙会亮起。包、皮革、牛仔、香水、鞋 — 附带真实规则：标签、原产地、禁止假货。\n- 新市场包：鲜花（哥伦比亚）、荷兰、游艇、汽车贸易和 Serbia Pro。\n- 完成首批进口后，可获得在海外开公司的智能优惠。\n- “联系我们”按钮：提问或建议商品、国家。\n- 日期移到游戏名称下方，地图更开阔。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。",
"ar": "الجديد في 1.7.0:\n- صناعة الأزياء: اضغط الزر الوردي على الخريطة فتضيء الصين وإيطاليا وتركيا وفرنسا وإسبانيا والبرتغال. حقائب وجلد ودنيم وعطور وأحذية - مع القواعد الحقيقية: الملصقات والمنشأ ولا تقليد.\n- حزم جديدة: الزهور (كولومبيا) وهولندا واليخوت وتجارة السيارات وSerbia Pro.\n- عرض ذكي لفتح شركة في الخارج بعد أولى عمليات الاستيراد.\n- زر «راسلنا»: اسأل أو اقترح منتجًا أو دولة.\n- التاريخ الآن تحت اسم اللعبة، فأصبحت الخريطة أوسع.\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية."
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
NEW_PIDS = ['pd_mk_flowers','pd_mk_holland','pd_mk_yachts','pd_mk_cartrade','pd_mk_serbia','pd_fs_china','pd_fs_italy','pd_fs_turkey','pd_fs_france','pd_fs_spain','pd_fs_portugal','pd_fs_all','pd_level_swiss_d','pd_level_uk_d','pd_level5_usa_d','pd_level_china_d','pd_level_uae_d','pd_level_africa_d']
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
