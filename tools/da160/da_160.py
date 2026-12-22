"""Dispatch Academy 1.6.0 — dispatcher points, unlimited loads. No new IAPs.
Waits for the 1.6.0 build, creates version 1.6.0 (or replaces a WAITING one), sets What's New + review notes, submits."""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.6.0"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def save():
    open("status.txt", "w").write("\n".join(OUT) + "\n")

WN = {
"en": "• Unlimited free dry van loads across the USA - no daily limit.\n• Dispatcher points ★: every delivered load gives 1 ★ (up to 6 a day). Unlock trucks, trailers, your agency and even PRO just by playing - or right away with a purchase.\n• A calm daily bonus row, a goal of the day and occasional messages from your driver - Ray explains the best answer.\n• Share your load, smoother map, all new texts in 27 languages.\nTraining game: game money only.",
"es": "• Cargas dry van gratis e ilimitadas por todo EE. UU., sin límite diario.\n• Puntos de despachador ★: cada carga entregada da 1 ★ (hasta 6 al día). Desbloquea camiones, remolques, tu agencia e incluso PRO solo jugando, o al instante con una compra.\n• Bonus diario discreto, objetivo del día y mensajes de tu conductor; Ray explica la mejor respuesta.\n• Comparte tu carga, mapa más fluido y textos nuevos en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
"pt": "• Cargas dry van grátis e ilimitadas por todos os EUA, sem limite diário.\n• Pontos de despachante ★: cada carga entregue dá 1 ★ (até 6 por dia). Desbloqueie caminhões, reboques, sua agência e até o PRO só jogando, ou na hora com uma compra.\n• Bônus diário discreto, meta do dia e mensagens do seu motorista; Ray explica a melhor resposta.\n• Compartilhe sua carga, mapa mais suave e textos novos em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
"ru": "• Бесплатные грузы dry van по всем США без дневного лимита.\n• Очки диспетчера ★: каждый доставленный груз даёт 1 ★ (до 6 в день). Открывай грузовики, прицепы, своё агентство и даже PRO просто играя — или сразу покупкой.\n• Спокойная строка ежедневного бонуса, цель дня и сообщения от водителя — Рэй объясняет лучший ответ.\n• Делись грузом, карта стала плавнее, новые тексты на 27 языках.\nУчебная игра: только игровые деньги.",
"uk": "• Безкоштовні вантажі dry van по всіх США без денного ліміту.\n• Диспетчерські бали ★: кожен доставлений вантаж дає 1 ★ (до 6 на день). Відкривай вантажівки, причепи, свою агенцію й навіть PRO просто граючи — або одразу покупкою.\n• Спокійний рядок щоденного бонусу, ціль дня та повідомлення від водія — Рей пояснює найкращу відповідь.\n• Ділись вантажем, плавніша мапа, нові тексти 27 мовами.\nНавчальна гра: лише ігрові гроші.",
"pl": "• Darmowe, nielimitowane ładunki dry van w całych USA - bez dziennego limitu.\n• Punkty dyspozytora ★: każdy dostarczony ładunek daje 1 ★ (do 6 dziennie). Odblokuj ciężarówki, naczepy, swoją agencję, a nawet PRO po prostu grając - albo od razu zakupem.\n• Spokojny dzienny bonus, cel dnia i wiadomości od kierowcy - Ray wyjaśnia najlepszą odpowiedź.\n• Udostępnij ładunek, płynniejsza mapa, nowe teksty w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
"ro": "• Curse dry van gratuite și nelimitate în toată SUA - fără limită zilnică.\n• Puncte de dispecer ★: fiecare cursă livrată aduce 1 ★ (până la 6 pe zi). Deblochează camioane, remorci, agenția ta și chiar PRO doar jucând - sau imediat cu o cumpărare.\n• Bonus zilnic discret, obiectivul zilei și mesaje de la șofer - Ray explică cel mai bun răspuns.\n• Distribuie cursa, hartă mai fluidă, texte noi în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
"de": "• Unbegrenzt kostenlose Dry-Van-Ladungen in den ganzen USA - ohne Tageslimit.\n• Disponenten-Punkte ★: Jede gelieferte Ladung bringt 1 ★ (bis zu 6 pro Tag). Schalte Trucks, Trailer, deine Agentur und sogar PRO einfach durch Spielen frei - oder sofort per Kauf.\n• Ruhige Tagesbonus-Zeile, Tagesziel und Nachrichten deines Fahrers - Ray erklärt die beste Antwort.\n• Ladung teilen, flüssigere Karte, alle neuen Texte in 27 Sprachen.\nLernspiel: nur Spielgeld.",
"fr": "• Chargements dry van gratuits et illimités partout aux USA, sans limite par jour.\n• Points de dispatcher ★ : chaque chargement livré rapporte 1 ★ (jusqu'à 6 par jour). Débloque camions, remorques, ton agence et même PRO en jouant, ou tout de suite par un achat.\n• Bonus quotidien discret, objectif du jour et messages de ton chauffeur ; Ray explique la meilleure réponse.\n• Partage ton chargement, carte plus fluide, nouveaux textes en 27 langues.\nJeu d'entraînement : argent du jeu uniquement.",
"it": "• Carichi dry van gratuiti e illimitati in tutti gli USA, senza limite giornaliero.\n• Punti dispatcher ★: ogni carico consegnato dà 1 ★ (fino a 6 al giorno). Sblocca camion, rimorchi, la tua agenzia e persino PRO giocando, oppure subito con un acquisto.\n• Bonus giornaliero discreto, obiettivo del giorno e messaggi dal tuo autista; Ray spiega la risposta migliore.\n• Condividi il carico, mappa più fluida, nuovi testi in 27 lingue.\nGioco di formazione: solo denaro di gioco.",
"tr": "• Tüm ABD'de ücretsiz ve sınırsız dry van yükleri, günlük limit yok.\n• Dispeçer puanı ★: teslim edilen her yük 1 ★ verir (günde en fazla 6). Kamyonları, dorseleri, ajansını ve hatta PRO'yu sadece oynayarak ya da hemen satın alarak aç.\n• Sakin günlük bonus satırı, günün hedefi ve sürücünden mesajlar; Ray en iyi cevabı açıklar.\n• Yükünü paylaş, daha akıcı harita, 27 dilde yeni metinler.\nEğitim oyunu: yalnızca oyun parası.",
"ja": "• 全米でドライバンの荷物が無料・無制限に。1日の上限はありません。\n• ディスパッチャーポイント★：配送1件ごとに1★（1日最大6個）。トラック、トレーラー、代理店、PROまでプレイだけで解放、または購入ですぐに解放。\n• 控えめなデイリーボーナス、今日の目標、ドライバーからのメッセージ。レイが最善の答えを解説。\n• 荷物をシェア、よりなめらかな地図、新しいテキストを27言語で。\nトレーニングゲーム：ゲーム内マネーのみ。",
"ko": "• 미국 전역에서 드라이 밴 화물 무료·무제한, 하루 제한 없음.\n• 디스패처 포인트 ★: 배송한 화물마다 1 ★(하루 최대 6개). 트럭, 트레일러, 에이전시, PRO까지 플레이만으로 잠금 해제하거나 구매로 바로 해제하세요.\n• 차분한 일일 보너스, 오늘의 목표, 기사에게서 오는 메시지 — 레이가 최선의 답을 설명해요.\n• 화물 공유, 더 부드러운 지도, 27개 언어로 된 새 텍스트.\n트레이닝 게임: 게임 머니 전용.",
"zh": "• 全美干货厢式车货单免费且无限，不再有每日限制。\n• 调度点★：每送达一单获得1★（每天最多6个）。只要玩就能解锁卡车、挂车、你的代理甚至PRO，也可以购买立即解锁。\n• 安静的每日奖金、今日目标，以及司机发来的消息——Ray会讲解最佳回答。\n• 分享你的货单，地图更流畅，新文本支持27种语言。\n培训游戏：仅限游戏币。"
}
MIN_BUILD = 38
def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISS, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, PEM,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})

def call(method, path, body=None, params=None, ok=(200, 201, 204), fatal=True):
    url = path if path.startswith("http") else API + path
    for attempt in range(5):
        r = requests.request(method, url, json=body, params=params,
                             headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(5 * (attempt + 1)); continue
        break
    if r.status_code not in ok:
        log("ERR", method, path.split("?")[0][-60:], r.status_code, r.text[:600])
        if fatal: save(); raise SystemExit(1)
        return None
    return r.json() if r.text else {}

def get_all(path, params):
    out = []; d = call("GET", path, params=params); out += d["data"]
    while d.get("links", {}).get("next"):
        d = call("GET", d["links"]["next"]); out += d["data"]
    return out

# ---------- 2. build ----------
build = None
for i in range(100):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= MIN_BUILD]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    print("waiting for build", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    time.sleep(60)
if not build: log("No processed 1.6.0 build yet"); save(); raise SystemExit(1)
bid = build["id"]; log("build", build["attributes"]["version"])
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# ---------- 3. version ----------
def vstate(vid):
    a = call("GET", f"/v1/appStoreVersions/{vid}")["data"]["attributes"]; return a.get("appStoreState")
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 10})["data"]
for v in vs: log("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
if any(v["attributes"]["appStoreState"] == "IN_REVIEW" for v in vs):
    log("A version is IN REVIEW right now - nothing submitted. Run again after Apple finishes."); save(); raise SystemExit(2)
waiting = [v for v in vs if v["attributes"]["appStoreState"] == "WAITING_FOR_REVIEW"]
editable = [v for v in vs if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED")]
if waiting:
    vid = waiting[0]["id"]; old_v = waiting[0]["attributes"]["versionString"]
    old_build = call("GET", f"/v1/appStoreVersions/{vid}/build")["data"]["id"]
    for s in call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS",
                                                         "filter[state]": "WAITING_FOR_REVIEW", "limit": 10})["data"]:
        call("PATCH", f"/v1/reviewSubmissions/{s['id']}", {"data": {"type": "reviewSubmissions", "id": s["id"], "attributes": {"canceled": True}}})
    for i in range(40):
        if vstate(vid) in ("DEVELOPER_REJECTED", "PREPARE_FOR_SUBMISSION"): break
        time.sleep(20)
    log("canceled waiting", old_v, "-> becomes", NEW_V)
elif editable:
    vid = editable[0]["id"]
else:
    vid = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": NEW_V, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
    log("version created", NEW_V)
call("PATCH", f"/v1/appStoreVersions/{vid}", {"data": {"type": "appStoreVersions", "id": vid, "attributes": {"versionString": NEW_V}}}, fatal=False)
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    l = loc["attributes"]["locale"]; txt = WN.get(l.split("-")[0], WN["en"])
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": txt}}}, fatal=False)
rd = call("GET", f"/v1/appStoreVersions/{vid}/appStoreReviewDetail", ok=(200, 404), fatal=False)
ADD = ("\n\n1.6.0 - no new purchases. Free players now have unlimited dry van loads. New 'dispatcher points': every delivered load gives 1 point (max 6 per day); "
       "points can be spent in the game to unlock trucks, trailers, agency items and PRO - the same items can still be bought with the existing in-app purchases. "
       "Also: a calm daily bonus row (game money), a goal of the day, occasional driver messages with multiple-choice answers, and a Share button (system share sheet). All game money - no real earnings.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.6.0 -" not in old:
        call("PATCH", f"/v1/appStoreReviewDetails/{rd['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": rd["data"]["id"],
              "attributes": {"notes": (old + ADD)[-3990:]}}}, fatal=False)
    log("review notes updated")

# ---------- 4. submit ----------
for iid in []:
    call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
          "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, ok=(200, 201, 409), fatal=False)
rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
rid = rs["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
log("SUBMITTED:", r["data"]["attributes"].get("state"), "· version state:", vstate(vid))
for iid in []:
    d = call("GET", f"/v2/inAppPurchases/{iid}", fatal=False)
    if d: log("iap", d["data"]["attributes"]["productId"], d["data"]["attributes"].get("state"))
save()
