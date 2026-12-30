"""Dispatch Academy 1.6.1 — fix: start could get stuck on the analytics question. No new IAPs.
Waits for the 1.6.0 build, creates version 1.6.0 (or replaces a WAITING one), sets What's New + review notes, submits."""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.6.1"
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
"en": "Fixed: on some iPhones the game could stay stuck on the \"Help us improve the game\" screen after choosing a language. The game now always continues. Thank you for your patience!\nTraining game: game money only.",
"es": "Corregido: en algunos iPhone el juego podía quedarse bloqueado en la pantalla \"Ayúdanos a mejorar el juego\" tras elegir el idioma. Ahora el juego siempre continúa. ¡Gracias por tu paciencia!\nJuego de práctica: solo dinero del juego.",
"pt": "Corrigido: em alguns iPhones o jogo podia ficar travado na tela \"Ajude-nos a melhorar o jogo\" depois de escolher o idioma. Agora o jogo sempre continua. Obrigado pela paciência!\nJogo de treino: só dinheiro do jogo.",
"ru": "Исправлено: на некоторых iPhone игра могла зависать на экране «Помогите нам улучшить игру» после выбора языка. Теперь игра всегда продолжается. Спасибо за терпение!\nУчебная игра: только игровые деньги.",
"uk": "Виправлено: на деяких iPhone гра могла зависати на екрані «Допоможіть нам покращити гру» після вибору мови. Тепер гра завжди продовжується. Дякуємо за терпіння!\nНавчальна гра: лише ігрові гроші.",
"pl": "Poprawka: na niektórych iPhone'ach gra mogła się zatrzymać na ekranie \"Pomóż nam ulepszyć grę\" po wyborze języka. Teraz gra zawsze działa dalej. Dziękujemy za cierpliwość!\nGra szkoleniowa: tylko pieniądze z gry.",
"ro": "Remediat: pe unele iPhone-uri jocul putea rămâne blocat pe ecranul \"Ajută-ne să îmbunătățim jocul\" după alegerea limbii. Acum jocul continuă mereu. Mulțumim pentru răbdare!\nJoc de antrenament: doar bani din joc.",
"de": "Behoben: Auf manchen iPhones konnte das Spiel nach der Sprachwahl auf dem Bildschirm \"Hilf uns, das Spiel zu verbessern\" hängen bleiben. Jetzt geht es immer weiter. Danke für deine Geduld!\nLernspiel: nur Spielgeld.",
"fr": "Corrigé : sur certains iPhone, le jeu pouvait rester bloqué sur l'écran « Aide-nous à améliorer le jeu » après le choix de la langue. Le jeu continue désormais toujours. Merci de ta patience !\nJeu d'entraînement : argent du jeu uniquement.",
"it": "Corretto: su alcuni iPhone il gioco poteva bloccarsi sulla schermata \"Aiutaci a migliorare il gioco\" dopo la scelta della lingua. Ora il gioco continua sempre. Grazie per la pazienza!\nGioco di formazione: solo denaro di gioco.",
"tr": "Düzeltildi: bazı iPhone'larda dil seçildikten sonra oyun \"Oyunu geliştirmemize yardım et\" ekranında takılı kalabiliyordu. Artık oyun her zaman devam ediyor. Sabrın için teşekkürler!\nEğitim oyunu: yalnızca oyun parası.",
"ja": "修正：一部のiPhoneで、言語を選んだ後に「ゲーム改善にご協力ください」画面で止まることがありました。現在は必ず先に進みます。ご不便をおかけしました。\nトレーニングゲーム：ゲーム内マネーのみ。",
"ko": "수정: 일부 iPhone에서 언어를 고른 뒤 '게임 개선에 도움을 주세요' 화면에서 멈추는 문제가 있었습니다. 이제 항상 계속 진행됩니다. 기다려 주셔서 감사합니다!\n트레이닝 게임: 게임 머니 전용.",
"zh": "修复：在部分 iPhone 上，选择语言后游戏可能卡在“帮助我们改进游戏”页面。现在游戏总能继续。感谢你的耐心！\n培训游戏：仅限游戏币。"
}

MIN_BUILD = 39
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
if not build: log("No processed 1.6.1 build yet"); save(); raise SystemExit(1)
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
ADD = ("\n\n1.6.1 - bug fix only, no new purchases: the analytics consent question could stay on screen under the language menu on some devices; it is now asked after the language menu closes and the game never waits for the analytics plugin. Previous: 1.6.0 - no new purchases. Free players now have unlimited dry van loads. New 'dispatcher points': every delivered load gives 1 point (max 6 per day); "
       "points can be spent in the game to unlock trucks, trailers, agency items and PRO - the same items can still be bought with the existing in-app purchases. "
       "Also: a calm daily bonus row (game money), a goal of the day, occasional driver messages with multiple-choice answers, and a Share button (system share sheet). All game money - no real earnings.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.6.1 -" not in old:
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
