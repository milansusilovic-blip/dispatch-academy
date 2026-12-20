"""Panonia Dropshipping 1.6.1: new subtitle + keywords, create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.6.1")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
'en': 'New in 1.6.1:\n- Taiwan · Tech & Gaming market pack: import game consoles, graphics cards, RAM, SSDs, headsets and gaming laptops. Nina explains FCC rules, lithium batteries, tariffs and how to spot fakes. Level 4 owners get it 33% off. Idea from one of our players - thank you!\n- Optional anonymous usage statistics (you choose) to help us improve the game.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.',
'de': 'Neu in 1.6.1:\n- Marktpaket Taiwan · Technik & Gaming: Importiere Spielkonsolen, Grafikkarten, RAM, SSDs, Headsets und Gaming-Laptops. Nina erklärt FCC-Regeln, Lithium-Akkus, Zölle und wie man Fälschungen erkennt. Level-4-Besitzer erhalten 33 % Rabatt. Die Idee kam von einem unserer Spieler - danke!\n- Optionale anonyme Nutzungsstatistik (du entscheidest), damit wir das Spiel verbessern können.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.',
'es': 'Novedades en 1.6.1:\n- Paquete de mercado Taiwán · Tecnología y gaming: importa consolas, tarjetas gráficas, RAM, SSD, auriculares y portátiles gaming. Nina explica las reglas de la FCC, las baterías de litio, los aranceles y cómo detectar falsificaciones. Los dueños del Nivel 4 lo tienen con 33 % de descuento. Idea de uno de nuestros jugadores - ¡gracias!\n- Estadísticas de uso anónimas y opcionales (tú decides) para ayudarnos a mejorar el juego.\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.',
'fr': "Nouveautés de la 1.6.1 :\n- Pack de marché Taïwan · Tech & gaming : importe des consoles, cartes graphiques, RAM, SSD, casques et PC portables gaming. Nina explique les règles FCC, les batteries au lithium, les droits de douane et comment repérer les contrefaçons. -33 % pour les détenteurs du Niveau 4. Idée d'un de nos joueurs - merci !\n- Statistiques d'utilisation anonymes et facultatives (tu choisis) pour nous aider à améliorer le jeu.\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
'it': "Novità della 1.6.1:\n- Pacchetto mercato Taiwan · Tech e gaming: importa console, schede grafiche, RAM, SSD, cuffie e portatili da gaming. Nina spiega le regole FCC, le batterie al litio, i dazi e come riconoscere i falsi. -33% per chi ha il Livello 4. Idea di uno dei nostri giocatori - grazie!\n- Statistiche d'uso anonime e facoltative (scegli tu) per aiutarci a migliorare il gioco.\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
'pt': 'Novidades na 1.6.1:\n- Pacote de mercado Taiwan · Tecnologia e games: importe consoles, placas de vídeo, RAM, SSDs, headsets e notebooks gamer. Nina explica as regras da FCC, baterias de lítio, tarifas e como identificar falsificações. -33% para quem tem o Nível 4. Ideia de um dos nossos jogadores - obrigado!\n- Estatísticas de uso anônimas e opcionais (você escolhe) para nos ajudar a melhorar o jogo.\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.',
'ru': 'Новое в 1.6.1:\n- Рыночный пакет «Тайвань · Техника и гейминг»: импортируй игровые консоли, видеокарты, RAM, SSD, гарнитуры и игровые ноутбуки. Нина объясняет правила FCC, литиевые аккумуляторы, пошлины и как распознать подделки. Владельцам уровня 4 скидка 33%. Идея одного из наших игроков — спасибо!\n- Необязательная анонимная статистика использования (решаешь ты), чтобы мы могли улучшать игру.\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.',
'uk': "Нове у 1.6.1:\n- Ринковий пакет «Тайвань · Техніка та геймінг»: імпортуй ігрові консолі, відеокарти, RAM, SSD, гарнітури й ігрові ноутбуки. Ніна пояснює правила FCC, літієві акумулятори, мита і як розпізнати підробки. Власникам рівня 4 знижка 33%. Ідея одного з наших гравців — дякуємо!\n- Необов'язкова анонімна статистика використання (вирішуєш ти), щоб ми могли покращувати гру.\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
'pl': 'Nowości w 1.6.1:\n- Pakiet rynku Tajwan · Technika i gaming: importuj konsole, karty graficzne, RAM, dyski SSD, słuchawki i laptopy gamingowe. Nina wyjaśnia zasady FCC, baterie litowe, cła i jak rozpoznać podróbki. Posiadacze poziomu 4 mają 33% zniżki. Pomysł jednego z naszych graczy - dziękujemy!\n- Opcjonalne anonimowe statystyki użycia (ty decydujesz), które pomagają nam ulepszać grę.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.',
'tr': "1.6.1'deki yenilikler:\n- Tayvan · Teknoloji ve oyun pazar paketi: oyun konsolları, ekran kartları, RAM, SSD, kulaklıklar ve oyun dizüstüleri ithal et. Nina FCC kurallarını, lityum pilleri, gümrük vergilerini ve sahte ürünleri nasıl tanıyacağını anlatıyor. Seviye 4 sahiplerine %33 indirim. Fikir oyuncularımızdan birinden - teşekkürler!\n- Oyunu geliştirmemize yardım eden isteğe bağlı anonim kullanım istatistikleri (sen seçersin).\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
'ja': '1.6.1の新機能:\n- 台湾 · テック＆ゲーミング市場パック：ゲーム機、グラボ、RAM、SSD、ヘッドセット、ゲーミングノートPCを輸入。ニーナがFCCの規則、リチウム電池、関税、偽物の見分け方を説明します。レベル4所有者は33%オフ。プレイヤーの方のアイデアです - ありがとう！\n- ゲーム改善のための任意の匿名利用統計（選択できます）。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。',
'ko': '1.6.1 새로운 기능:\n- 대만 · 테크 & 게이밍 마켓 팩: 게임 콘솔, 그래픽카드, RAM, SSD, 헤드셋, 게이밍 노트북을 수입하세요. 니나가 FCC 규정, 리튬 배터리, 관세, 위조품 구별법을 설명해요. 레벨 4 보유자는 33% 할인. 플레이어 한 분의 아이디어예요 - 감사합니다!\n- 게임 개선을 위한 선택형 익명 사용 통계(직접 선택).\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.',
'zh-Hans': '1.6.1 新内容:\n- 台湾 · 科技与游戏市场包：进口游戏主机、显卡、内存、固态硬盘、耳机和游戏笔记本。Nina 讲解 FCC 规定、锂电池、关税以及如何识别假货。拥有第 4 级可享 33% 折扣。创意来自一位玩家 - 谢谢！\n- 可选的匿名使用统计（由你决定），帮助我们改进游戏。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。',
'ar': 'الجديد في 1.6.1:\n- حزمة سوق تايوان · تقنية وألعاب: استورد أجهزة الألعاب وبطاقات الرسوميات وRAM وSSD والسماعات وحواسيب الألعاب المحمولة. نينا تشرح قواعد FCC وبطاريات الليثيوم والرسوم الجمركية وكيف تكتشف التقليد. خصم 33% لمالكي المستوى 4. الفكرة من أحد لاعبينا - شكرًا!\n- إحصاءات استخدام مجهولة واختيارية (أنت تقرر) لمساعدتنا على تحسين اللعبة.\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية.',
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
NEW_PIDS = ['pd_mk_tech', 'pd_mk_tech_l4']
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
    if loc["attributes"]["locale"] == "en-US":
        call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
              "id": loc["id"], "attributes": {"keywords": KEYWORDS}}}, soft=True)
        print("keywords en-US set")
for ai in call("GET", f"/v1/apps/{APP_ID}/appInfos")["data"]:
    if ai["attributes"].get("appStoreState") in ("READY_FOR_DISTRIBUTION", "READY_FOR_SALE"): continue
    for l in call("GET", f"/v1/appInfos/{ai['id']}/appInfoLocalizations", params={"limit": 50})["data"]:
        if l["attributes"]["locale"] == "en-US":
            call("PATCH", f"/v1/appInfoLocalizations/{l['id']}", {"data": {"type": "appInfoLocalizations", "id": l["id"],
                  "attributes": {"subtitle": SUBTITLE}}}, soft=True)
            print("subtitle en-US set on appInfo", ai["id"], ai["attributes"].get("appStoreState"))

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
