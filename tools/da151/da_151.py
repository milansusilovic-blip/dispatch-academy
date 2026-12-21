"""Dispatch Academy 1.5.1 — daily gift/streak, hot load, opt-in reminder. No new IAPs.
Waits for the 1.5.1 build, creates version 1.5.1 (or replaces a WAITING one), sets What's New + review notes, submits."""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.5.1"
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
 "en": "• Daily gift: come back every day for a 7-day streak — extra free practice loads and bonuses.\n• Hot load of the day: one load on the board pays +25%.\n• Optional daily reminder (you choose).\n• All new texts in 27 languages.\nTraining game: game money only.",
 "es": "• Regalo diario: vuelve cada día y completa una racha de 7 días con cargas de práctica gratis y bonos.\n• Carga caliente del día: una carga del tablero paga +25%.\n• Recordatorio diario opcional (tú decides).\n• Textos nuevos en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
 "pt": "• Presente diário: volte todo dia e complete uma sequência de 7 dias com cargas de treino grátis e bônus.\n• Carga quente do dia: uma carga do painel paga +25%.\n• Lembrete diário opcional (você escolhe).\n• Textos novos em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
 "ru": "• Ежедневный подарок: заходи каждый день — серия из 7 дней с бесплатными учебными грузами и бонусами.\n• Горячий груз дня: один груз на бирже платит +25%.\n• Необязательное ежедневное напоминание (на твой выбор).\n• Новые тексты на 27 языках.\nУчебная игра: только игровые деньги.",
 "uk": "• Щоденний подарунок: заходь щодня — серія з 7 днів із безкоштовними навчальними вантажами та бонусами.\n• Гарячий вантаж дня: один вантаж на біржі платить +25%.\n• Необов'язкове щоденне нагадування (на твій вибір).\n• Нові тексти 27 мовами.\nНавчальна гра: лише ігрові гроші.",
 "pl": "• Codzienny prezent: wracaj codziennie po 7-dniową serię z darmowymi ładunkami treningowymi i bonusami.\n• Gorący ładunek dnia: jeden ładunek na giełdzie płaci +25%.\n• Opcjonalne codzienne przypomnienie (Ty decydujesz).\n• Nowe teksty w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
 "ro": "• Cadou zilnic: revino în fiecare zi pentru o serie de 7 zile cu curse de exercițiu gratuite și bonusuri.\n• Cursa fierbinte a zilei: o cursă de pe bursă plătește +25%.\n• Memento zilnic opțional (tu alegi).\n• Texte noi în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
 "de": "• Tägliches Geschenk: Komm jeden Tag wieder — 7-Tage-Serie mit Gratis-Übungsladungen und Boni.\n• Heiße Ladung des Tages: eine Ladung auf der Börse zahlt +25%.\n• Optionale tägliche Erinnerung (du entscheidest).\n• Neue Texte in 27 Sprachen.\nLernspiel: nur Spielgeld.",
 "fr": "• Cadeau quotidien : reviens chaque jour pour une série de 7 jours avec chargements d'entraînement gratuits et bonus.\n• Chargement chaud du jour : un chargement de la bourse paie +25%.\n• Rappel quotidien facultatif (tu choisis).\n• Nouveaux textes en 27 langues.\nJeu d'entraînement : argent du jeu uniquement.",
 "it": "• Regalo giornaliero: torna ogni giorno per una serie di 7 giorni con carichi di pratica gratis e bonus.\n• Carico caldo del giorno: un carico in bacheca paga +25%.\n• Promemoria giornaliero facoltativo (scegli tu).\n• Nuovi testi in 27 lingue.\nGioco di allenamento: solo denaro di gioco.",
 "tr": "• Günlük hediye: her gün gel, ücretsiz alıştırma yükleri ve bonuslarla 7 günlük seri.\n• Günün sıcak yükü: borsadaki bir yük +%25 öder.\n• İsteğe bağlı günlük hatırlatma (sen seçersin).\n• 27 dilde yeni metinler.\nEğitim oyunu: yalnızca oyun parası.",
 "ja": "• デイリーギフト：毎日ログインで7日間の連続ボーナス（無料の練習ロードとボーナス）。\n• 今日のホットロード：ボードの1件が+25%。\n• 任意のデイリーリマインダー（選択できます）。\n• 27言語の新テキスト。\n練習ゲーム：ゲーム内通貨のみ。",
 "ko": "• 일일 선물: 매일 접속해 7일 연속 보상(무료 연습 화물과 보너스)을 받으세요.\n• 오늘의 핫 화물: 보드의 화물 하나가 +25%.\n• 선택형 일일 알림(직접 선택).\n• 27개 언어의 새 텍스트.\n연습 게임: 게임 머니 전용.",
 "zh": "• 每日礼物：每天回来，完成7天连签，获得免费练习货单和奖金。\n• 今日热门货单：货板上一单运价+25%。\n• 可选的每日提醒（由你决定）。\n• 27种语言的新文本。\n练习游戏：仅限游戏币。",
}
MIN_BUILD = 0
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
if not build: log("No processed 1.5.1 build yet"); save(); raise SystemExit(1)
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
ADD = ("\n\n1.5.1 - no new purchases. New: a once-a-day gift with a 7-day streak (extra free practice loads and game-money bonus), a 'Hot load of the day' (+25% rate) on the load board, "
       "and an optional local reminder (max one per day at 18:00) that the player can accept or decline; iOS asks for notification permission only after the player taps 'Yes, remind me'. "
       "The analytics consent question now appears right after the language choice. All game money - no real earnings.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.5.1 -" not in old:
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
