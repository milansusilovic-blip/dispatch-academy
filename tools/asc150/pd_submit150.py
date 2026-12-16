"""Panonia Dropshipping: rename the Level 5 / bundle in-app purchases, create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.5.0")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": """New in 1.5.0:
- Pro plan cards: after you unlock a Pro country, each step is its own card - open your company, see the key rules, get your first product.
- Nina's advice cards replace the quizzes: what to do, what is not allowed and why it helps you.
- Private Life and Luxury Life: spend your game profit on homes, cars, yachts and trips.
- Share your success: a Story card after your third sale.
- Africa Pro is coming soon - sign up on the map.
- New USA map, photo welcome screens, 3 save slots and all texts in 30 languages.
- Your Custom Version: businesses, schools and courses can request their own version with their name and lessons; Special request for any other idea.

A learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.""",
"de": """Neu in 1.5.0:
- Pro-Plankarten: Nach dem Freischalten eines Pro-Landes hat jeder Schritt eine eigene Karte - Firma gründen, wichtige Regeln, erstes Produkt.
- Ninas Tipps ersetzen die Quiz: was zu tun ist, was verboten ist und warum es hilft.
- Privatleben und Luxusleben: Gib deinen Spielgewinn für Häuser, Autos, Yachten und Reisen aus.
- Teile deinen Erfolg: eine Story-Karte nach deinem dritten Verkauf.
- Africa Pro kommt bald - melde dich auf der Karte an.
- Neue USA-Karte, Foto-Willkommensseiten, 3 Speicherplätze und alle Texte in 30 Sprachen.
- Deine eigene Version: Firmen, Schulen und Kurse können eine eigene Version mit Namen und Lektionen anfragen; Sonderwunsch für jede andere Idee.

Ein Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.""",
"es": """Novedades en 1.5.0:
- Tarjetas del plan Pro: al desbloquear un país Pro, cada paso tiene su propia tarjeta - abre tu empresa, conoce las reglas clave y consigue tu primer producto.
- Los consejos de Nina sustituyen a los cuestionarios: qué hacer, qué no está permitido y por qué te ayuda.
- Vida privada y Vida de lujo: gasta tus ganancias del juego en casas, coches, yates y viajes.
- Comparte tu éxito: una tarjeta para Stories tras tu tercera venta.
- Africa Pro llega pronto - apúntate en el mapa.
- Nuevo mapa de EE. UU., pantallas de bienvenida con fotos, 3 ranuras de guardado y todos los textos en 30 idiomas.
- Tu versión personalizada: empresas, escuelas y cursos pueden pedir su propia versión con su nombre y lecciones; Petición especial para cualquier otra idea.

Un juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.""",
"fr": """Nouveautés de la 1.5.0 :
- Cartes du plan Pro : après avoir débloqué un pays Pro, chaque étape a sa propre carte - créer ta société, voir les règles clés, obtenir ton premier produit.
- Les conseils de Nina remplacent les quiz : quoi faire, ce qui est interdit et pourquoi ça t'aide.
- Vie privée et Vie de luxe : dépense tes gains du jeu en maisons, voitures, yachts et voyages.
- Partage ton succès : une carte Story après ta troisième vente.
- Africa Pro arrive bientôt - inscris-toi sur la carte.
- Nouvelle carte des USA, écrans d'accueil en photos, 3 emplacements de sauvegarde et tous les textes en 30 langues.
- Ta version personnalisée : entreprises, écoles et cours peuvent demander leur version avec leur nom et des leçons ; Demande spéciale pour toute autre idée.

Un jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.""",
"it": """Novità della 1.5.0:
- Schede del piano Pro: dopo aver sbloccato un paese Pro, ogni passo ha la sua scheda - apri la società, scopri le regole chiave, ottieni il primo prodotto.
- I consigli di Nina sostituiscono i quiz: cosa fare, cosa è vietato e perché ti aiuta.
- Vita privata e Vita di lusso: spendi i profitti del gioco in case, auto, yacht e viaggi.
- Condividi il tuo successo: una scheda Story dopo la terza vendita.
- Africa Pro arriva presto - iscriviti sulla mappa.
- Nuova mappa USA, schermate di benvenuto con foto, 3 slot di salvataggio e tutti i testi in 30 lingue.
- La tua versione personalizzata: aziende, scuole e corsi possono richiedere la propria versione con nome e lezioni; Richiesta speciale per ogni altra idea.

Un gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.""",
"pt": """Novidades na 1.5.0:
- Cartões do plano Pro: ao desbloquear um país Pro, cada passo tem o seu cartão - abra a empresa, veja as regras principais e consiga o primeiro produto.
- Os conselhos da Nina substituem os quizzes: o que fazer, o que é proibido e por que ajuda.
- Vida Privada e Vida de Luxo: gaste o lucro do jogo em casas, carros, iates e viagens.
- Compartilhe seu sucesso: um cartão para Stories após a terceira venda.
- Africa Pro chega em breve - inscreva-se no mapa.
- Novo mapa dos EUA, telas de boas-vindas com fotos, 3 espaços de salvamento e todos os textos em 30 idiomas.
- Sua versão personalizada: empresas, escolas e cursos podem pedir a própria versão com nome e lições; Pedido especial para qualquer outra ideia.

Um jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.""",
"ru": """Новое в 1.5.0:
- Карточки плана Pro: после открытия Pro-страны каждый шаг — отдельная карточка: открой компанию, узнай главные правила, получи первый товар.
- Советы Нины вместо викторин: что делать, что запрещено и чем это поможет.
- Личная жизнь и Роскошная жизнь: трать игровую прибыль на дома, машины, яхты и поездки.
- Поделись успехом: карточка для Stories после третьей продажи.
- Africa Pro скоро — запишись на карте.
- Новая карта США, приветственные экраны с фото, 3 слота сохранений и все тексты на 30 языках.
- Своя версия: компании, школы и курсы могут заказать версию со своим названием и уроками; Особый запрос для любой другой идеи.

Обучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.""",
"uk": """Нове у 1.5.0:
- Картки плану Pro: після відкриття Pro-країни кожен крок — окрема картка: відкрий компанію, дізнайся головні правила, отримай перший товар.
- Поради Ніни замість вікторин: що робити, що заборонено і чим це допоможе.
- Приватне життя та Розкішне життя: витрачай ігровий прибуток на будинки, авто, яхти та подорожі.
- Поділися успіхом: картка для Stories після третього продажу.
- Africa Pro незабаром — запишись на мапі.
- Нова мапа США, вітальні екрани з фото, 3 слоти збережень і всі тексти 30 мовами.
- Своя версія: компанії, школи та курси можуть замовити версію зі своєю назвою й уроками; Особливий запит для будь-якої іншої ідеї.

Навчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.""",
"pl": """Nowości w 1.5.0:
- Karty planu Pro: po odblokowaniu kraju Pro każdy krok ma własną kartę - załóż firmę, poznaj kluczowe zasady, zdobądź pierwszy produkt.
- Porady Niny zamiast quizów: co robić, czego nie wolno i dlaczego to pomaga.
- Życie prywatne i Życie w luksusie: wydawaj zysk z gry na domy, auta, jachty i podróże.
- Pochwal się sukcesem: karta do Stories po trzeciej sprzedaży.
- Africa Pro już wkrótce - zapisz się na mapie.
- Nowa mapa USA, ekrany powitalne ze zdjęciami, 3 miejsca zapisu i wszystkie teksty w 30 językach.
- Własna wersja: firmy, szkoły i kursy mogą zamówić wersję ze swoją nazwą i lekcjami; Specjalna prośba na każdy inny pomysł.

Gra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.""",
"tr": """1.5.0'daki yenilikler:
- Pro plan kartları: Bir Pro ülkenin kilidini açınca her adım kendi kartında - şirketini kur, temel kuralları gör, ilk ürününü al.
- Testlerin yerine Nina'nın tavsiye kartları: ne yapmalı, ne yasak ve neden işine yarar.
- Özel Hayat ve Lüks Hayat: oyun kârını evlere, arabalara, yatlara ve seyahatlere harca.
- Başarını paylaş: üçüncü satıştan sonra bir Story kartı.
- Africa Pro yakında - haritadan kaydol.
- Yeni ABD haritası, fotoğraflı karşılama ekranları, 3 kayıt yuvası ve 30 dilde tüm metinler.
- Sana özel sürüm: şirketler, okullar ve kurslar kendi adları ve dersleriyle sürüm isteyebilir; diğer her fikir için Özel istek.

Bir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.""",
"ja": """1.5.0の新機能:
- Proプランカード: Pro国をアンロックすると、各ステップが1枚のカードに - 会社設立、大切なルール、最初の商品。
- クイズの代わりにニーナのアドバイスカード: やるべきこと、禁止事項、そのメリット。
- プライベートライフとラグジュアリーライフ: ゲームの利益で家、車、ヨット、旅行を。
- 成功をシェア: 3回目の販売後にストーリー用カード。
- Africa Proは近日公開 - マップから登録。
- 新しいアメリカ地図、写真付きの歓迎画面、セーブ枠3つ、全テキスト30言語対応。
- カスタム版：企業・学校・講座が名前とレッスン入りの専用版をリクエストできます。その他のアイデアは特別リクエストへ。

学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。""",
"ko": """1.5.0 새로운 기능:
- Pro 플랜 카드: Pro 국가를 잠금 해제하면 각 단계가 카드 한 장 - 회사 설립, 핵심 규칙, 첫 상품.
- 퀴즈 대신 니나의 조언 카드: 해야 할 일, 금지된 것, 도움이 되는 이유.
- 프라이빗 라이프와 럭셔리 라이프: 게임 수익으로 집, 자동차, 요트, 여행을.
- 성공 공유: 세 번째 판매 후 스토리 카드.
- Africa Pro 곧 출시 - 지도에서 신청하세요.
- 새 미국 지도, 사진 환영 화면, 저장 슬롯 3개, 모든 텍스트 30개 언어.
- 맞춤 버전: 회사, 학교, 강좌가 이름과 레슨이 담긴 전용 버전을 요청할 수 있습니다. 다른 아이디어는 특별 요청으로.

학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.""",
"zh-Hans": """1.5.0 新内容:
- Pro 计划卡片：解锁 Pro 国家后，每一步都是一张卡片 - 成立公司、了解关键规则、获得第一个产品。
- 用 Nina 的建议卡片取代测验：该做什么、哪些禁止、为什么对你有帮助。
- 私人生活和奢华生活：用游戏利润购买房子、汽车、游艇和旅行。
- 分享你的成功：第三次销售后生成 Story 卡片。
- Africa Pro 即将推出 - 在地图上报名。
- 新的美国地图、带照片的欢迎界面、3 个存档位，所有文字支持 30 种语言。
- 定制版：公司、学校和课程可申请带有自己名称和课程的专属版本；其他想法可用特别请求。

学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。""",
"ar": """الجديد في 1.5.0:
- بطاقات خطة Pro: بعد فتح دولة Pro تصبح كل خطوة بطاقة مستقلة - افتح شركتك، تعرّف على القواعد الأساسية، واحصل على منتجك الأول.
- بطاقات نصائح نينا بدلًا من الاختبارات: ماذا تفعل، وما الممنوع، ولماذا يفيدك.
- الحياة الخاصة والحياة الفاخرة: أنفق أرباح اللعبة على المنازل والسيارات واليخوت والرحلات.
- شارك نجاحك: بطاقة Story بعد بيعك الثالث.
- Africa Pro قريبًا - سجّل من الخريطة.
- خريطة أمريكية جديدة، شاشات ترحيب بالصور، 3 خانات حفظ وكل النصوص بـ 30 لغة.
- نسختك المخصصة: يمكن للشركات والمدارس والدورات طلب نسخة باسمها ودروسها؛ وطلب خاص لأي فكرة أخرى.

لعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية.""",
}
def wn_for(locale):
    l = locale.lower()
    for k in (locale, l.split("-")[0]):
        if k in WN: return WN[k]
    if l.startswith("zh"): return WN["zh-Hans"]
    return WN["en"]
WHATS_NEW = WN["en"]
IAP = {}
NEW_PIDS = ["pd_luxury_life", "pd_custom", "pd_seat"]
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
