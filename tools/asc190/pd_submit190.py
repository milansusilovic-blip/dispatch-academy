"""Panonia Dropshipping 1.9.0: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.9.0")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.9.0:\n- New countries: Iberia Pro (Portugal, Spain) and Central Europe (Austria, Hungary, Slovakia, Czechia, Poland).\n- New Outdoor & Ski industry: tap the blue star on Greenland.\n- Brazil Pro is now a full Pro pack with real rules.\n- Weekly challenges under Levels, with star rewards. Calm, no timers.\n- NEWS button: see what's new in every update.\n- Everything pack: every level, country, market and style item in one purchase.\n- Custom Version: our reply now also appears inside the game.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.",
"de": "Neu in 1.9.0:\n- Neue Länder: Iberia Pro (Portugal, Spanien) und Mitteleuropa (Österreich, Ungarn, Slowakei, Tschechien, Polen).\n- Neue Outdoor- und Ski-Branche: Tippe auf den blauen Stern auf Grönland.\n- Brazil Pro ist jetzt ein volles Pro-Paket mit echten Regeln.\n- Wöchentliche Herausforderungen unter Levels, mit Sternen als Belohnung. Ruhig, ohne Timer.\n- NEWS-Taste: Sieh, was in jedem Update neu ist.\n- Alles-Paket: jedes Level, Land, jeder Markt und jedes Style-Item in einem Kauf.\n- Custom Version: Unsere Antwort erscheint jetzt auch im Spiel.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.",
"es": "Novedades en 1.9.0:\n- Nuevos países: Iberia Pro (Portugal, España) y Europa Central (Austria, Hungría, Eslovaquia, Chequia, Polonia).\n- Nueva industria outdoor y esquí: toca la estrella azul en Groenlandia.\n- Brazil Pro ahora es un paquete Pro completo con reglas reales.\n- Desafíos semanales en Niveles, con estrellas de premio. Con calma, sin temporizadores.\n- Botón NOVEDADES: mira qué hay de nuevo en cada actualización.\n- Paquete Todo: todos los niveles, países, mercados y artículos de estilo en una compra.\n- Custom Version: nuestra respuesta ahora también aparece en el juego.\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.",
"fr": "Nouveautés de la 1.9.0 :\n- Nouveaux pays : Iberia Pro (Portugal, Espagne) et Europe centrale (Autriche, Hongrie, Slovaquie, Tchéquie, Pologne).\n- Nouvelle industrie outdoor et ski : touche l’étoile bleue sur le Groenland.\n- Brazil Pro devient un pack Pro complet avec de vraies règles.\n- Défis hebdomadaires sous Niveaux, récompensés en étoiles. Tranquille, sans minuteur.\n- Bouton NOUVEAUTÉS : découvre ce qui change à chaque mise à jour.\n- Pack Tout : chaque niveau, pays, marché et objet de style en un seul achat.\n- Custom Version : notre réponse apparaît aussi dans le jeu.\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
"it": "Novità della 1.9.0:\n- Nuovi paesi: Iberia Pro (Portogallo, Spagna) ed Europa centrale (Austria, Ungheria, Slovacchia, Cechia, Polonia).\n- Nuovo settore outdoor e sci: tocca la stella blu sulla Groenlandia.\n- Brazil Pro ora è un pacchetto Pro completo con regole reali.\n- Sfide settimanali sotto Livelli, con stelle in premio. Con calma, senza timer.\n- Pulsante NOVITÀ: scopri cosa c’è di nuovo in ogni aggiornamento.\n- Pacchetto Tutto: ogni livello, paese, mercato e oggetto di stile in un solo acquisto.\n- Custom Version: la nostra risposta ora appare anche nel gioco.\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
"pt": "Novidades na 1.9.0:\n- Novos países: Iberia Pro (Portugal, Espanha) e Europa Central (Áustria, Hungria, Eslováquia, Tchéquia, Polônia).\n- Nova indústria outdoor e esqui: toque na estrela azul na Groenlândia.\n- Brazil Pro agora é um pacote Pro completo com regras reais.\n- Desafios semanais em Níveis, com estrelas de prêmio. Com calma, sem cronômetro.\n- Botão NOVIDADES: veja o que mudou em cada atualização.\n- Pacote Tudo: todos os níveis, países, mercados e itens de estilo em uma compra.\n- Custom Version: nossa resposta agora também aparece no jogo.\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.",
"ru": "Новое в 1.9.0:\n- Новые страны: Iberia Pro (Португалия, Испания) и Центральная Европа (Австрия, Венгрия, Словакия, Чехия, Польша).\n- Новая индустрия outdoor и лыж: нажмите синюю звезду на Гренландии.\n- Brazil Pro теперь полноценный Pro-пакет с реальными правилами.\n- Еженедельные испытания в разделе Уровни, награды — звёзды. Спокойно, без таймеров.\n- Кнопка НОВОСТИ: что нового в каждом обновлении.\n- Пакет «Всё»: все уровни, страны, рынки и стиль-предметы одной покупкой.\n- Custom Version: наш ответ теперь виден и в игре.\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.",
"uk": "Нове у 1.9.0:\n- Нові країни: Iberia Pro (Португалія, Іспанія) і Центральна Європа (Австрія, Угорщина, Словаччина, Чехія, Польща).\n- Нова індустрія outdoor і лиж: натисніть синю зірку на Гренландії.\n- Brazil Pro тепер повноцінний Pro-пакет зі справжніми правилами.\n- Щотижневі виклики в розділі Рівні, нагороди — зірки. Спокійно, без таймерів.\n- Кнопка НОВИНИ: що нового в кожному оновленні.\n- Пакет «Усе»: усі рівні, країни, ринки та стиль-предмети однією покупкою.\n- Custom Version: наша відповідь тепер видна і в грі.\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
"pl": "Nowości w 1.9.0:\n- Nowe kraje: Iberia Pro (Portugalia, Hiszpania) i Europa Środkowa (Austria, Węgry, Słowacja, Czechy, Polska).\n- Nowa branża outdoor i narciarska: dotknij niebieskiej gwiazdy na Grenlandii.\n- Brazil Pro to teraz pełny pakiet Pro z prawdziwymi zasadami.\n- Cotygodniowe wyzwania pod Poziomami, z gwiazdkami w nagrodę. Spokojnie, bez minutników.\n- Przycisk NOWOŚCI: zobacz, co nowego w każdej aktualizacji.\n- Pakiet Wszystko: każdy poziom, kraj, rynek i przedmiot stylu w jednym zakupie.\n- Custom Version: nasza odpowiedź pojawia się teraz także w grze.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.",
"tr": "1.9.0'daki yenilikler:\n- Yeni ülkeler: Iberia Pro (Portekiz, İspanya) ve Orta Avrupa (Avusturya, Macaristan, Slovakya, Çekya, Polonya).\n- Yeni outdoor ve kayak sektörü: Grönland'daki mavi yıldıza dokun.\n- Brazil Pro artık gerçek kurallarla tam bir Pro paket.\n- Seviyeler altında haftalık görevler, ödül yıldız. Sakin, zamanlayıcı yok.\n- HABERLER düğmesi: her güncellemede neyin yeni olduğunu gör.\n- Her Şey paketi: her seviye, ülke, pazar ve stil eşyası tek satın alımda.\n- Custom Version: yanıtımız artık oyunda da görünüyor.\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
"ja": "1.9.0の新機能:\n- 新しい国：Iberia Pro（ポルトガル、スペイン）と中央ヨーロッパ（オーストリア、ハンガリー、スロバキア、チェコ、ポーランド）。\n- 新しいアウトドア＆スキー業界：グリーンランドの青い星をタップ。\n- Brazil Pro が実際のルール付きの本格的な Pro パックに。\n- レベルの下に毎週のチャレンジ、報酬は星。のんびり、タイマーなし。\n- ニュースボタン：アップデートごとの新機能を確認。\n- すべてパック：すべてのレベル、国、市場、スタイルアイテムを1回の購入で。\n- Custom Version：私たちの返信がゲーム内にも表示されます。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。",
"ko": "1.9.0 새로운 기능:\n- 새 국가: Iberia Pro(포르투갈, 스페인)와 중부 유럽(오스트리아, 헝가리, 슬로바키아, 체코, 폴란드).\n- 새 아웃도어 및 스키 산업: 그린란드의 파란 별을 탭하세요.\n- Brazil Pro가 실제 규칙을 담은 완전한 Pro 팩이 되었어요.\n- 레벨 아래 주간 도전 과제, 보상은 별. 여유롭게, 타이머 없이.\n- 소식 버튼: 업데이트마다 새로운 내용을 확인하세요.\n- 올인원 팩: 모든 레벨, 국가, 시장, 스타일 아이템을 한 번에.\n- Custom Version: 이제 저희 답변이 게임 안에도 표시돼요.\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.",
"zh-Hans": "1.9.0 新内容:\n- 新国家：Iberia Pro（葡萄牙、西班牙）和中欧（奥地利、匈牙利、斯洛伐克、捷克、波兰）。\n- 新的户外与滑雪产业：点击格陵兰岛上的蓝色星星。\n- Brazil Pro 现在是包含真实规则的完整 Pro 礼包。\n- 关卡下的每周挑战，奖励星星。轻松无计时。\n- 新闻按钮：查看每次更新的新内容。\n- 全部礼包：一次购买所有关卡、国家、市场和风格物品。\n- Custom Version：我们的回复现在也会显示在游戏里。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。",
"ar": "الجديد في 1.9.0:\n- دول جديدة: Iberia Pro (البرتغال، إسبانيا) وأوروبا الوسطى (النمسا، المجر، سلوفاكيا، التشيك، بولندا).\n- صناعة جديدة للأنشطة الخارجية والتزلج: اضغط على النجمة الزرقاء في غرينلاند.\n- أصبح Brazil Pro باقة Pro كاملة بقواعد حقيقية.\n- تحديات أسبوعية تحت المستويات، والمكافأة نجوم. بهدوء وبلا مؤقتات.\n- زر الأخبار: اعرف الجديد في كل تحديث.\n- باقة كل شيء: كل مستوى ودولة وسوق وعنصر أناقة في عملية شراء واحدة.\n- Custom Version: يظهر ردنا الآن داخل اللعبة أيضًا.\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية."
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
NEW_PIDS = ["pd_ipt_ib","pd_ies_ib","pd_ib_all","pd_cat_ce","pd_chu_ce","pd_csk_ce","pd_ccz_ce","pd_cpl_ce","pd_ce_all","pd_ocn_od","pd_ovn_od","pd_oit_od","pd_oat_od","pd_ono_od","pd_od_all","pd_everything"]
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
