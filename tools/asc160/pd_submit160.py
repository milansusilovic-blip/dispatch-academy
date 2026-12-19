"""Panonia Dropshipping 1.6.0: rename the Level 5 / bundle in-app purchases, create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.6.0")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": """New in 1.6.0:
- New start screen: pick where you live and work with one tap on a photo.
- Africa Pro: 14 African countries - open a company, AGOA duty-free rules, ports and products. Buy all 14 or one country.
- The map is lighter: Nina, Private Life and the map buttons moved into the bottom bar.
- New offers: Levels 2+3+4 together, All Countries Pro, a Lunar New Year pack, and a thank-you price on your next Country Pro.
- Share a Story card after your first sale and after your first Pro country.
- Smoother cards, no flicker, all texts in 30 languages.

A learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.""",
"de": """Neu in 1.6.0:
- Neuer Startbildschirm: Wähle mit einem Tipp auf ein Foto, wo du lebst und arbeitest.
- Africa Pro: 14 afrikanische Länder - Firma gründen, zollfreie AGOA-Regeln, Häfen und Produkte. Alle 14 oder ein Land kaufen.
- Die Karte ist freier: Nina, Privatleben und die Kartenknöpfe sind in die untere Leiste gewandert.
- Neue Angebote: Level 2+3+4 zusammen, Alle Länder Pro, ein Mondneujahrs-Paket und ein Dankeschön-Preis für dein nächstes Country Pro.
- Teile eine Story-Karte nach deinem ersten Verkauf und nach deinem ersten Pro-Land.
- Flüssigere Karten ohne Flackern, alle Texte in 30 Sprachen.

Ein Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.""",
"es": """Novedades en 1.6.0:
- Nueva pantalla de inicio: elige dónde vives y trabajas con un toque en una foto.
- Africa Pro: 14 países africanos - abre una empresa, reglas AGOA sin aranceles, puertos y productos. Compra los 14 o un solo país.
- El mapa está más despejado: Nina, Vida privada y los botones del mapa pasan a la barra inferior.
- Nuevas ofertas: Niveles 2+3+4 juntos, Todos los países Pro, un paquete de Año Nuevo Lunar y un precio de agradecimiento en tu próximo Country Pro.
- Comparte una tarjeta para Stories tras tu primera venta y tu primer país Pro.
- Tarjetas más fluidas, sin parpadeos, todos los textos en 30 idiomas.

Un juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.""",
"fr": """Nouveautés de la 1.6.0 :
- Nouvel écran de départ : choisis où tu vis et travailles d'un simple toucher sur une photo.
- Africa Pro : 14 pays africains - créer une société, règles AGOA sans droits de douane, ports et produits. Achète les 14 ou un seul pays.
- La carte est plus dégagée : Nina, Vie privée et les boutons de la carte passent dans la barre du bas.
- Nouvelles offres : Niveaux 2+3+4 ensemble, Tous les pays Pro, un pack du Nouvel An lunaire et un prix de remerciement sur ton prochain Country Pro.
- Partage une carte Story après ta première vente et ton premier pays Pro.
- Cartes plus fluides, sans scintillement, tous les textes en 30 langues.

Un jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.""",
"it": """Novità della 1.6.0:
- Nuova schermata iniziale: scegli dove vivi e lavori con un tocco su una foto.
- Africa Pro: 14 paesi africani - apri una società, regole AGOA senza dazi, porti e prodotti. Compra tutti i 14 o un solo paese.
- Mappa più libera: Nina, Vita privata e i pulsanti della mappa passano nella barra in basso.
- Nuove offerte: Livelli 2+3+4 insieme, Tutti i Paesi Pro, un pacchetto per il Capodanno lunare e un prezzo di ringraziamento sul prossimo Country Pro.
- Condividi una scheda Story dopo la prima vendita e il primo paese Pro.
- Schede più fluide, niente sfarfallio, tutti i testi in 30 lingue.

Un gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.""",
"pt": """Novidades na 1.6.0:
- Nova tela inicial: escolha onde você vive e trabalha com um toque numa foto.
- Africa Pro: 14 países africanos - abra uma empresa, regras AGOA sem tarifas, portos e produtos. Compre os 14 ou um só país.
- O mapa está mais livre: Nina, Vida Privada e os botões do mapa foram para a barra de baixo.
- Novas ofertas: Níveis 2+3+4 juntos, Todos os Países Pro, um pacote de Ano Novo Lunar e um preço de agradecimento no próximo Country Pro.
- Compartilhe um cartão para Stories após a primeira venda e o primeiro país Pro.
- Cartões mais suaves, sem piscar, todos os textos em 30 idiomas.

Um jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.""",
"ru": """Новое в 1.6.0:
- Новый стартовый экран: выбери, где живёшь и работаешь, одним нажатием на фото.
- Africa Pro: 14 стран Африки — открой компанию, беспошлинные правила AGOA, порты и товары. Купи все 14 или одну страну.
- Карта стала свободнее: Нина, Личная жизнь и кнопки карты переехали в нижнюю панель.
- Новые предложения: уровни 2+3+4 вместе, Все страны Pro, набор на Лунный Новый год и цена благодарности на следующий Country Pro.
- Поделись карточкой для Stories после первой продажи и первой Pro-страны.
- Карточки открываются плавнее, без мерцания, все тексты на 30 языках.

Обучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.""",
"uk": """Нове у 1.6.0:
- Новий стартовий екран: обери, де живеш і працюєш, одним дотиком до фото.
- Africa Pro: 14 країн Африки — відкрий компанію, безмитні правила AGOA, порти й товари. Купи всі 14 або одну країну.
- Мапа стала вільнішою: Ніна, Приватне життя і кнопки мапи переїхали в нижню панель.
- Нові пропозиції: рівні 2+3+4 разом, Усі країни Pro, набір на Місячний Новий рік і ціна подяки на наступний Country Pro.
- Поділися карткою для Stories після першого продажу та першої Pro-країни.
- Картки відкриваються плавніше, без мерехтіння, усі тексти 30 мовами.

Навчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.""",
"pl": """Nowości w 1.6.0:
- Nowy ekran startowy: wybierz, gdzie mieszkasz i pracujesz, jednym dotknięciem zdjęcia.
- Africa Pro: 14 krajów Afryki - załóż firmę, bezcłowe zasady AGOA, porty i produkty. Kup wszystkie 14 albo jeden kraj.
- Mapa jest lżejsza: Nina, Życie prywatne i przyciski mapy trafiły na dolny pasek.
- Nowe oferty: poziomy 2+3+4 razem, Wszystkie kraje Pro, pakiet na Nowy Rok Księżycowy i cena podziękowania na kolejny Country Pro.
- Udostępnij kartę do Stories po pierwszej sprzedaży i pierwszym kraju Pro.
- Płynniejsze karty bez migania, wszystkie teksty w 30 językach.

Gra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.""",
"tr": """1.6.0'daki yenilikler:
- Yeni başlangıç ekranı: nerede yaşayıp çalıştığını bir fotoğrafa tek dokunuşla seç.
- Africa Pro: 14 Afrika ülkesi - şirket kur, gümrüksüz AGOA kuralları, limanlar ve ürünler. 14'ünü birden ya da tek ülke al.
- Harita ferahladı: Nina, Özel Hayat ve harita düğmeleri alt çubuğa taşındı.
- Yeni fırsatlar: Seviye 2+3+4 birlikte, Tüm Ülkeler Pro, Ay Yeni Yılı paketi ve sonraki Country Pro için teşekkür fiyatı.
- İlk satışından ve ilk Pro ülkenden sonra bir Story kartı paylaş.
- Daha akıcı kartlar, titreme yok, tüm metinler 30 dilde.

Bir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.""",
"ja": """1.6.0の新機能:
- 新しいスタート画面：写真をタップするだけで住んで働く場所を選べます。
- Africa Pro：アフリカ14か国 - 会社設立、関税ゼロのAGOAルール、港と商品。14か国まとめて、または1か国ずつ購入できます。
- 地図がすっきり：ニーナ、プライベートライフ、地図ボタンが下のバーへ移動。
- 新しいオファー：レベル2+3+4セット、全カントリーPro、旧正月パック、次のCountry Proの感謝価格。
- 初めての販売と初めてのPro国の後にストーリー用カードをシェア。
- カードがなめらかに、ちらつきなし、全テキスト30言語対応。

学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。""",
"ko": """1.6.0 새로운 기능:
- 새 시작 화면: 사진을 한 번 눌러 사는 곳과 일하는 곳을 고르세요.
- Africa Pro: 아프리카 14개국 - 회사 설립, 무관세 AGOA 규칙, 항구와 상품. 14개국 전체 또는 한 나라씩 구매.
- 지도가 가벼워졌어요: 니나, 프라이빗 라이프, 지도 버튼이 아래 바로 이동했어요.
- 새 혜택: 레벨 2+3+4 묶음, 모든 국가 Pro, 음력 설 팩, 다음 Country Pro 감사 가격.
- 첫 판매와 첫 Pro 국가 후 스토리 카드 공유.
- 더 부드러운 카드, 깜박임 없음, 모든 텍스트 30개 언어.

학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.""",
"zh-Hans": """1.6.0 新内容:
- 全新开始界面：点一下照片，选择你生活和工作的地方。
- Africa Pro：非洲 14 国 - 成立公司、AGOA 免关税规则、港口和产品。可一次买全 14 国，也可单买一国。
- 地图更清爽：Nina、私人生活和地图按钮移到了底部栏。
- 新优惠：等级 2+3+4 套装、全部国家 Pro、农历新年礼包，以及下一个 Country Pro 的感谢价。
- 第一次销售和第一个 Pro 国家后可分享 Story 卡片。
- 卡片更流畅、不再闪烁，所有文字支持 30 种语言。

学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。""",
"ar": """الجديد في 1.6.0:
- شاشة بداية جديدة: اختر مكان إقامتك وعملك بلمسة واحدة على صورة.
- Africa Pro: 14 دولة أفريقية - افتح شركة، قواعد AGOA المعفاة من الرسوم، الموانئ والمنتجات. اشترِ الـ14 كلها أو دولة واحدة.
- الخريطة أخف: نينا والحياة الخاصة وأزرار الخريطة انتقلت إلى الشريط السفلي.
- عروض جديدة: المستويات 2+3+4 معًا، كل الدول Pro، باقة رأس السنة القمرية، وسعر شكر على Country Pro التالي.
- شارك بطاقة Story بعد أول بيع وبعد أول دولة Pro.
- بطاقات أكثر سلاسة بلا وميض، وكل النصوص بـ 30 لغة.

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
NEW_PIDS = ['pd_level_africa', 'pd_af_za', 'pd_af_ng', 'pd_af_ke', 'pd_af_eg', 'pd_af_ma', 'pd_af_gh', 'pd_af_et', 'pd_af_ci', 'pd_af_tz', 'pd_af_mg', 'pd_af_ug', 'pd_af_rw', 'pd_af_tn', 'pd_af_ls', 'pd_offer_l234', 'pd_all_pro', 'pd_lny27', 'pd_ty_usa', 'pd_ty_china', 'pd_ty_uk', 'pd_ty_au', 'pd_ty_uae', 'pd_ty_swiss', 'pd_ty_africa']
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
