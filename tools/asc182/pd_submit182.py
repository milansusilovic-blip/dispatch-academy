"""Panonia Dropshipping 1.8.2: create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.8.2")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WN = {
"en": "New in 1.8.2:\n- Seafood Pro: import shrimp, salmon, cod and tuna to the USA with the cold chain, FDA and SIMP rules. Look for the fishing boats on the map.\n- Your business keeps going while you are away, a little slower, with a short summary and your next steps when you return.\n- Reminders you choose yourself: at most 1 a day, never at night.\n- 20 achievements and a Your 2026 Story card.\n- A calm note when a new version is available.\n\nA learning game. Game money only. No income guaranteed. Not legal, tax or financial advice.",
"de": "Neu in 1.8.2:\n- Seafood Pro: Importiere Garnelen, Lachs, Kabeljau und Thunfisch in die USA – mit Kühlkette, FDA- und SIMP-Regeln. Achte auf die Fischerboote auf der Karte.\n- Dein Geschäft läuft weiter, während du weg bist – etwas langsamer –, mit einer kurzen Übersicht und deinen nächsten Schritten.\n- Erinnerungen, die du selbst auswählst: höchstens 1 pro Tag, nie nachts.\n- 20 Erfolge und eine „Dein 2026“-Story-Karte.\n- Ein ruhiger Hinweis, wenn eine neue Version da ist.\n\nEin Lernspiel. Nur Spielgeld. Kein garantiertes Einkommen. Keine Rechts-, Steuer- oder Finanzberatung.",
"es": "Novedades en 1.8.2:\n- Seafood Pro: importa camarón, salmón, bacalao y atún a EE. UU. con cadena de frío y normas de la FDA y SIMP. Busca los barcos pesqueros en el mapa.\n- Tu negocio sigue mientras no estás, algo más lento, con un resumen y tus próximos pasos al volver.\n- Recordatorios que eliges tú: máximo 1 al día, nunca de noche.\n- 20 logros y una tarjeta de Story «Tu 2026».\n- Un aviso tranquilo cuando hay una versión nueva.\n\nUn juego educativo. Solo dinero del juego. Sin ingresos garantizados. No es asesoramiento legal, fiscal ni financiero.",
"fr": "Nouveautés de la 1.8.2 :\n- Seafood Pro : importe crevettes, saumon, cabillaud et thon aux USA avec chaîne du froid et règles FDA et SIMP. Cherche les bateaux de pêche sur la carte.\n- Ton entreprise continue pendant ton absence, un peu plus lentement, avec un résumé et tes prochaines étapes à ton retour.\n- Des rappels que tu choisis : 1 par jour maximum, jamais la nuit.\n- 20 succès et une carte Story « Ton 2026 ».\n- Un message discret quand une nouvelle version est disponible.\n\nUn jeu éducatif. Argent du jeu uniquement. Aucun revenu garanti. Pas un conseil juridique, fiscal ou financier.",
"it": "Novità della 1.8.2:\n- Seafood Pro: importa gamberi, salmone, merluzzo e tonno negli USA con catena del freddo e regole FDA e SIMP. Cerca i pescherecci sulla mappa.\n- La tua attività continua mentre sei via, un po’ più lenta, con un riepilogo e i prossimi passi al ritorno.\n- Promemoria che scegli tu: al massimo 1 al giorno, mai di notte.\n- 20 obiettivi e una card per le Storie «Il tuo 2026».\n- Un avviso discreto quando c’è una nuova versione.\n\nUn gioco educativo. Solo denaro di gioco. Nessun guadagno garantito. Non è consulenza legale, fiscale o finanziaria.",
"pt": "Novidades na 1.8.2:\n- Seafood Pro: importe camarão, salmão, bacalhau e atum para os EUA com cadeia de frio e regras da FDA e do SIMP. Procure os barcos de pesca no mapa.\n- Seu negócio continua enquanto você está fora, um pouco mais devagar, com um resumo e os próximos passos na volta.\n- Lembretes que você escolhe: no máximo 1 por dia, nunca à noite.\n- 20 conquistas e um card de Story «Seu 2026».\n- Um aviso tranquilo quando houver uma nova versão.\n\nUm jogo educativo. Apenas dinheiro do jogo. Sem renda garantida. Não é aconselhamento jurídico, fiscal ou financeiro.",
"ru": "Новое в 1.8.2:\n- Seafood Pro: импорт креветок, лосося, трески и тунца в США с холодовой цепью и правилами FDA и SIMP. Ищите рыболовные суда на карте.\n- Бизнес работает, пока вас нет, чуть медленнее, а по возвращении — короткая сводка и следующие шаги.\n- Напоминания, которые вы выбираете сами: не чаще 1 в день, никогда ночью.\n- 20 достижений и карточка для Stories «Ваш 2026».\n- Спокойное уведомление о новой версии.\n\nОбучающая игра. Только игровые деньги. Доход не гарантирован. Не юридическая, налоговая или финансовая консультация.",
"uk": "Нове у 1.8.2:\n- Seafood Pro: імпорт креветок, лосося, тріски й тунця до США з холодовим ланцюгом і правилами FDA та SIMP. Шукайте рибальські судна на карті.\n- Бізнес працює, поки вас немає, трохи повільніше, а після повернення — коротке зведення й наступні кроки.\n- Нагадування, які ви обираєте самі: не частіше 1 на день, ніколи вночі.\n- 20 досягнень і картка для Stories «Ваш 2026».\n- Спокійне повідомлення про нову версію.\n\nНавчальна гра. Лише ігрові гроші. Дохід не гарантовано. Не юридична, податкова чи фінансова порада.",
"pl": "Nowości w 1.8.2:\n- Seafood Pro: importuj krewetki, łososia, dorsza i tuńczyka do USA z łańcuchem chłodniczym i zasadami FDA oraz SIMP. Szukaj kutrów na mapie.\n- Twój biznes działa, gdy cię nie ma, trochę wolniej, a po powrocie widzisz podsumowanie i kolejne kroki.\n- Przypomnienia, które wybierasz sam: najwyżej 1 dziennie, nigdy w nocy.\n- 20 osiągnięć i karta do relacji „Twój 2026”.\n- Spokojna informacja, gdy jest nowa wersja.\n\nGra edukacyjna. Tylko pieniądze z gry. Brak gwarancji dochodu. To nie porada prawna, podatkowa ani finansowa.",
"tr": "1.8.2'deki yenilikler:\n- Seafood Pro: soğuk zincir, FDA ve SIMP kurallarıyla ABD'ye karides, somon, morina ve ton ithal et. Haritadaki balıkçı teknelerine bak.\n- Sen yokken işin devam ediyor, biraz daha yavaş; dönünce kısa bir özet ve sonraki adımların seni bekliyor.\n- Kendi seçtiğin hatırlatmalar: günde en fazla 1, gece asla.\n- 20 başarım ve «Senin 2026'n» Story kartı.\n- Yeni sürüm çıkınca sakin bir bildirim.\n\nBir öğrenme oyunu. Yalnızca oyun parası. Gelir garantisi yoktur. Hukuki, vergi veya finansal tavsiye değildir.",
"ja": "1.8.2の新機能:\n- Seafood Pro：エビ、サーモン、タラ、マグロをアメリカへ輸入。コールドチェーン、FDA、SIMPのルールも学べます。地図上の漁船を探してください。\n- 留守の間もビジネスは少しゆっくり続き、戻ると短いまとめと次のステップが表示されます。\n- 自分で選べるリマインダー：1日最大1件、夜間は送りません。\n- 20の実績と「あなたの2026年」ストーリーカード。\n- 新しいバージョンが出たときの控えめなお知らせ。\n\n学習ゲームです。ゲーム内マネーのみ。収入の保証はありません。法律・税務・金融のアドバイスではありません。",
"ko": "1.8.2 새로운 기능:\n- Seafood Pro: 콜드체인, FDA·SIMP 규정과 함께 새우, 연어, 대구, 참치를 미국으로 수입하세요. 지도에서 어선을 찾아보세요.\n- 자리를 비운 동안에도 사업이 조금 느리게 이어지고, 돌아오면 요약과 다음 할 일을 보여 줍니다.\n- 직접 고르는 알림: 하루 최대 1개, 밤에는 보내지 않아요.\n- 업적 20개와 '나의 2026' 스토리 카드.\n- 새 버전이 나오면 조용히 알려 드려요.\n\n학습용 게임입니다. 게임 머니 전용. 수익을 보장하지 않습니다. 법률, 세무 또는 금융 조언이 아닙니다.",
"zh-Hans": "1.8.2 新内容:\n- Seafood Pro：按照冷链、FDA 和 SIMP 规则向美国进口虾、三文鱼、鳕鱼和金枪鱼。在地图上找找渔船吧。\n- 你离开时生意仍在继续（稍慢一些），回来时会看到简要总结和下一步。\n- 自己选择的提醒：每天最多1条，夜间不打扰。\n- 20个成就和“你的2026”快拍卡片。\n- 有新版本时的温和提示。\n\n学习类游戏。仅限游戏币。不保证收入。不构成法律、税务或财务建议。",
"ar": "الجديد في 1.8.2:\n- Seafood Pro: استورد الروبيان والسلمون والقد والتونة إلى الولايات المتحدة مع سلسلة التبريد وقواعد FDA وSIMP. ابحث عن قوارب الصيد على الخريطة.\n- يستمر عملك أثناء غيابك ببطء أكبر قليلًا، ومع عودتك ترى ملخصًا قصيرًا وخطواتك التالية.\n- تذكيرات تختارها بنفسك: واحد يوميًا على الأكثر، وليس ليلًا أبدًا.\n- 20 إنجازًا وبطاقة ستوري «عامك 2026».\n- تنبيه هادئ عند توفر إصدار جديد.\n\nلعبة تعليمية. أموال اللعبة فقط. لا دخل مضمون. ليست نصيحة قانونية أو ضريبية أو مالية."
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
NEW_PIDS = ["pd_mk_seafood"]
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
