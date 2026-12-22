"""Panonia Dropshipping 1.8.1: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.8.1")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.8.1:\n- Your company abroad comes alive: imports to Australia, the UK and the UAE, and China Sourcing orders to the USA, now travel on the world map and then sell a few every day.\n- Planes leave a glowing trail, ships an orange one. The map no longer jumps when crossing the Pacific.\n- Realistic costs abroad: ads, returns, storage and a customs broker.\n- Cleaner world map: tap a flag for a small card with photo, price and Show all.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.",
"de": "Neu in 1.8.1:\n- Deine Firma im Ausland wird lebendig: Importe nach Australien, Großbritannien und in die VAE sowie China-Sourcing-Bestellungen in die USA reisen jetzt über die Weltkarte und verkaufen sich dann jeden Tag ein wenig.\n- Flugzeuge ziehen eine leuchtende Spur, Schiffe eine orange. Die Karte springt beim Überqueren des Pazifiks nicht mehr.\n- Realistische Kosten im Ausland: Werbung, Retouren, Lager und Zollagent.\n- Übersichtlichere Weltkarte: Tippe auf eine Flagge für eine kleine Karte mit Foto, Preis und „Alle anzeigen“.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.",
"es": "Novedades en 1.8.1:\n- Tu empresa en el extranjero cobra vida: las importaciones a Australia, Reino Unido y EAU, y los pedidos de China Sourcing a EE. UU., ahora viajan por el mapa del mundo y luego se venden poco a poco cada día.\n- Los aviones dejan una estela luminosa y los barcos una naranja. El mapa ya no salta al cruzar el Pacífico.\n- Costes realistas en el extranjero: anuncios, devoluciones, almacén y agente de aduanas.\n- Mapa del mundo más limpio: toca una bandera para ver una tarjeta con foto, precio y «Ver todo».\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.",
"fr": "Nouveautés de la 1.8.1 :\n- Ton entreprise à l'étranger prend vie : les importations vers l'Australie, le Royaume-Uni et les Émirats, ainsi que les commandes China Sourcing vers les USA, voyagent sur la carte du monde puis se vendent un peu chaque jour.\n- Les avions laissent une traînée lumineuse, les navires une traînée orange. La carte ne saute plus en traversant le Pacifique.\n- Coûts réalistes à l'étranger : publicité, retours, stockage et commissionnaire en douane.\n- Carte du monde plus claire : touche un drapeau pour une petite fiche avec photo, prix et « Tout voir ».\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
"it": "Novità della 1.8.1:\n- La tua azienda all'estero prende vita: le importazioni in Australia, Regno Unito ed Emirati e gli ordini China Sourcing verso gli USA ora viaggiano sulla mappa del mondo e poi si vendono un po' ogni giorno.\n- Gli aerei lasciano una scia luminosa, le navi una arancione. La mappa non salta più attraversando il Pacifico.\n- Costi realistici all'estero: pubblicità, resi, magazzino e spedizioniere doganale.\n- Mappa del mondo più ordinata: tocca una bandiera per una piccola scheda con foto, prezzo e «Mostra tutto».\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
"pt": "Novidades na 1.8.1:\n- Sua empresa no exterior ganha vida: importações para Austrália, Reino Unido e Emirados, e pedidos do China Sourcing para os EUA, agora viajam pelo mapa-múndi e depois vendem um pouco a cada dia.\n- Aviões deixam um rastro brilhante, navios um laranja. O mapa não pula mais ao cruzar o Pacífico.\n- Custos realistas no exterior: anúncios, devoluções, armazenagem e despachante aduaneiro.\n- Mapa-múndi mais limpo: toque numa bandeira para ver um cartão com foto, preço e «Ver tudo».\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.",
"ru": "Новое в 1.8.1:\n- Твоя компания за рубежом оживает: импорт в Австралию, Великобританию и ОАЭ, а также заказы China Sourcing в США теперь движутся по карте мира, а затем понемногу продаются каждый день.\n- Самолёты оставляют светящийся след, корабли — оранжевый. Карта больше не прыгает при пересечении Тихого океана.\n- Реальные расходы за рубежом: реклама, возвраты, хранение и таможенный брокер.\n- Более чистая карта мира: нажми на флаг, чтобы открыть карточку с фото, ценой и «Показать всё».\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.",
"uk": "Нове у 1.8.1:\n- Твоя компанія за кордоном оживає: імпорт до Австралії, Великої Британії та ОАЕ, а також замовлення China Sourcing до США тепер рухаються картою світу, а потім потроху продаються щодня.\n- Літаки залишають світний слід, кораблі — помаранчевий. Карта більше не стрибає під час перетину Тихого океану.\n- Реальні витрати за кордоном: реклама, повернення, зберігання та митний брокер.\n- Чистіша карта світу: торкнися прапора, щоб відкрити картку з фото, ціною та «Показати все».\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
"pl": "Nowości w 1.8.1:\n- Twoja firma za granicą ożywa: import do Australii, Wielkiej Brytanii i ZEA oraz zamówienia China Sourcing do USA podróżują teraz po mapie świata, a potem sprzedają się po trochu każdego dnia.\n- Samoloty zostawiają świecący ślad, statki pomarańczowy. Mapa nie przeskakuje już przy przekraczaniu Pacyfiku.\n- Realistyczne koszty za granicą: reklamy, zwroty, magazyn i agencja celna.\n- Czytelniejsza mapa świata: dotknij flagi, aby zobaczyć kartę ze zdjęciem, ceną i „Pokaż wszystko”.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.",
"tr": "1.8.1'deki yenilikler:\n- Yurt dışındaki şirketin canlanıyor: Avustralya, Birleşik Krallık ve BAE'ye ithalatlar ile ABD'ye China Sourcing siparişleri artık dünya haritasında yolculuk ediyor, sonra her gün biraz satılıyor.\n- Uçaklar parlak bir iz, gemiler turuncu bir iz bırakıyor. Pasifik'i geçerken harita artık zıplamıyor.\n- Yurt dışında gerçekçi maliyetler: reklam, iadeler, depolama ve gümrük müşaviri.\n- Daha sade dünya haritası: fotoğraf, fiyat ve «Tümünü göster» içeren küçük kart için bir bayrağa dokun.\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
"ja": "1.8.1の新機能:\n- 海外の会社が動き出します：オーストラリア、イギリス、UAEへの輸入と、China Sourcingからアメリカへの注文が世界地図の上を移動し、到着後は毎日少しずつ売れていきます。\n- 飛行機は光る軌跡を、船はオレンジの軌跡を残します。太平洋を渡るときに地図がジャンプしなくなりました。\n- 海外のリアルなコスト：広告、返品、保管、通関業者。\n- すっきりした世界地図：国旗をタップすると写真・価格・「すべて表示」付きの小さなカードが開きます。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。",
"ko": "1.8.1 새로운 기능:\n- 해외 회사가 살아 움직입니다: 호주, 영국, UAE로의 수입과 China Sourcing의 미국행 주문이 이제 세계 지도 위를 이동하고, 도착 후 매일 조금씩 판매됩니다.\n- 비행기는 빛나는 궤적을, 배는 주황색 궤적을 남깁니다. 태평양을 건널 때 지도가 더 이상 튀지 않습니다.\n- 해외의 현실적인 비용: 광고, 반품, 보관, 관세사.\n- 더 깔끔한 세계 지도: 국기를 탭하면 사진, 가격, '모두 보기'가 있는 작은 카드가 열립니다.\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.",
"zh-Hans": "1.8.1 新内容:\n- 你的海外公司活起来了：发往澳大利亚、英国和阿联酋的进口，以及 China Sourcing 发往美国的订单，现在会在世界地图上运输，到达后每天卖出一些。\n- 飞机留下发光的航迹，轮船留下橙色航线。穿越太平洋时地图不再跳动。\n- 海外的真实成本：广告、退货、仓储和报关行。\n- 更清爽的世界地图：点击国旗即可打开带照片、价格和“查看全部”的小卡片。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。",
"ar": "الجديد في 1.8.1:\n- شركتك في الخارج تنبض بالحياة: الواردات إلى أستراليا والمملكة المتحدة والإمارات، وطلبات China Sourcing إلى الولايات المتحدة، تتحرك الآن على خريطة العالم ثم تُباع قليلًا كل يوم.\n- تترك الطائرات أثرًا مضيئًا والسفن أثرًا برتقاليًا. لم تعد الخريطة تقفز عند عبور المحيط الهادئ.\n- تكاليف واقعية في الخارج: إعلانات ومرتجعات وتخزين ومخلّص جمركي.\n- خريطة عالم أوضح: اضغط على علم لفتح بطاقة صغيرة بصورة وسعر و«عرض الكل».\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية."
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
