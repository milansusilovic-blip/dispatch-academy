"""Dispatch Academy 1.4.6 — Custom Version, team training, 27 languages.
1) Creates the new in-app purchases (name, price, availability, review screenshot, en-US text).
2) Waits for the processed 1.4.6 build.
3) If 1.4.5 is still WAITING_FOR_REVIEW: cancels it and renames the version to 1.4.6 (1.4.6 contains 1.4.5).
   If a version is IN_REVIEW: stops and changes nothing. Otherwise creates 1.4.6.
4) Attaches the build, sets What's New, sends the new in-app purchases and the version to review.
Writes a short report to status.txt.
"""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.4.6"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def save():
    open("status.txt", "w").write("\n".join(OUT) + "\n")

REVIEW_CODE = "R7QM2X"
NOTE = ("Shop (yellow button, bottom-left) > Top > 'Your Custom Version'. Fill the short form and tap 'Send request - free' "
        "(it opens Mail with the request to our studio; you may cancel the email). Then tap 'I have a code' and enter the review code "
        + REVIEW_CODE + ". The preview of the custom version appears; tap 'Unlock my version' to buy. Training game, game money only.")
NOTE_S = ("Team seat. First unlock a Custom Version (see da_custom note, review code " + REVIEW_CODE + "), then tap the company badge "
          "at the top-left > Team > 'Send the team code' (copies the code). Open Shop > 'I have a code', paste the team code, enter a name "
          "and tap 'Join the team'. Opens the team training course (lessons, practice, final test, certificate). Not an official license.")
P = [
 ("da_custom", "Custom Version", "Your Custom Version", "Your company, lanes, phrases + full game", "29.99", "NON_CONSUMABLE"),
 ("da_seat", "Team Seat", "Team Training Seat", "Your company's dispatcher course + game", "9.99", "NON_CONSUMABLE"),
]
WN = {
 "en": "• Your Custom Version: we build the game around your company — name, truck color, equipment, home base, your lanes and 40 broker phrases, plus the full game. Send your idea free, pay only when it's ready.\n• Train my new dispatchers: a team course with lessons, practice calls, final test and certificate.\n• The game is now in 27 languages.\nTraining game: game money only, not an official license.",
 "es": "• Tu versión personalizada: el juego con tu empresa — nombre, color del camión, equipo, base, tus rutas y 40 frases de bróker, más el juego completo. Envía tu idea gratis y paga solo cuando esté lista.\n• Entrena a tus nuevos despachadores: curso con lecciones, práctica, examen y certificado.\n• El juego ahora está en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
 "pt": "• Sua versão personalizada: o jogo com a sua empresa — nome, cor do caminhão, equipamento, base, suas rotas e 40 frases de bróker, mais o jogo completo. Envie sua ideia grátis e pague só quando estiver pronta.\n• Treine seus novos despachantes: curso com aulas, prática, prova e certificado.\n• O jogo agora está em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
 "ru": "• Ваша версия игры: игра под вашу компанию — название, цвет грузовика, оборудование, база, ваши направления и 40 фраз для брокеров, плюс полная игра. Идею отправить бесплатно, оплата — когда версия готова.\n• Обучение новых диспетчеров: курс с уроками, практикой, тестом и сертификатом.\n• Игра теперь на 27 языках.\nУчебная игра: только игровые деньги.",
 "uk": "• Ваша версія гри: гра під вашу компанію — назва, колір вантажівки, обладнання, база, ваші напрямки та 40 фраз для брокерів, плюс повна гра. Ідею надіслати безкоштовно, оплата — коли версія готова.\n• Навчання нових диспетчерів: курс з уроками, практикою, тестом і сертифікатом.\n• Гра тепер 27 мовами.\nНавчальна гра: лише ігрові гроші.",
 "pl": "• Twoja wersja gry: gra pod Twoją firmę — nazwa, kolor ciężarówki, sprzęt, baza, Twoje trasy i 40 zwrotów do brokera, plus pełna gra. Pomysł wyślij za darmo, płacisz, gdy wersja jest gotowa.\n• Szkolenie nowych dyspozytorów: kurs z lekcjami, ćwiczeniami, testem i certyfikatem.\n• Gra jest teraz w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
 "ro": "• Versiunea ta personalizată: jocul făcut pentru firma ta — nume, culoarea camionului, echipament, bază, rutele tale și 40 de fraze pentru broker, plus jocul complet. Trimiți ideea gratuit și plătești doar când e gata.\n• Instruirea noilor dispeceri: curs cu lecții, exerciții, test și certificat.\n• Jocul este acum în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
}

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

# ---------- 1. in-app purchases ----------
existing = {i["attributes"]["productId"]: i["id"] for i in get_all(f"/v1/apps/{APP_ID}/inAppPurchasesV2", {"limit": 200})}
territories = [t["id"] for t in get_all("/v1/territories", {"limit": 200})]
NEW = []
for pid, ref, name, desc, price, kind in P:
    if pid in existing:
        iid = existing[pid]; log("iap exists", pid)
    else:
        d = call("POST", "/v2/inAppPurchases", {"data": {"type": "inAppPurchases",
            "attributes": {"name": ref, "productId": pid, "inAppPurchaseType": kind,
                           "reviewNote": NOTE_S if pid == "da_seat" else NOTE, "familySharable": False},
            "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
        iid = d["data"]["id"]; log("iap created", pid)
    NEW.append(iid)
    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]
    if not any(l["attributes"]["locale"] == "en-US" for l in locs):
        call("POST", "/v1/inAppPurchaseLocalizations", {"data": {"type": "inAppPurchaseLocalizations",
            "attributes": {"locale": "en-US", "name": name, "description": desc},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
    sched = call("GET", f"/v2/inAppPurchases/{iid}/iapPriceSchedule", ok=(200, 404), fatal=False)
    has_price = False
    if sched and sched.get("data"):
        mp = call("GET", f"/v1/inAppPurchasePriceSchedules/{sched['data']['id']}/manualPrices", ok=(200, 404), fatal=False)
        has_price = bool(mp and mp.get("data"))
    if not has_price:
        pts = get_all(f"/v2/inAppPurchases/{iid}/pricePoints", {"filter[territory]": "USA", "limit": 200})
        pp = [p for p in pts if p["attributes"]["customerPrice"] in (price, price + "0")]
        if not pp: log("no price point", pid, price); save(); raise SystemExit(1)
        call("POST", "/v1/inAppPurchasePriceSchedules", {"data": {"type": "inAppPurchasePriceSchedules",
            "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                              "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                              "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${p0}"}]}}},
            "included": [{"type": "inAppPurchasePrices", "id": "${p0}", "attributes": {"startDate": None},
                          "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": pp[0]["id"]}},
                                            "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}]})
    call("POST", "/v1/inAppPurchaseAvailabilities", {"data": {"type": "inAppPurchaseAvailabilities",
        "attributes": {"availableInNewTerritories": True},
        "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                          "availableTerritories": {"data": [{"type": "territories", "id": t} for t in territories]}}}},
         ok=(200, 201, 409), fatal=False)
    rs = call("GET", f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot", ok=(200, 404), fatal=False)
    if not (rs and rs.get("data")):
        shot = open(os.path.join(HERE, "shots", pid + ".png"), "rb").read()
        d = call("POST", "/v1/inAppPurchaseAppStoreReviewScreenshots", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "attributes": {"fileName": pid + ".png", "fileSize": len(shot)},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
        sid = d["data"]["id"]
        for op in d["data"]["attributes"]["uploadOperations"]:
            requests.request(op["method"], op["url"], data=shot[op["offset"]:op["offset"] + op["length"]],
                             headers={h["name"]: h["value"] for h in op["requestHeaders"]}).raise_for_status()
        call("PATCH", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "id": sid, "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(shot).hexdigest()}}})
    log("  ready", pid, price, kind)
save()

# ---------- 2. build ----------
build = None
for i in range(100):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    print("waiting for build", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    time.sleep(60)
if not build: log("No processed 1.4.5 build yet"); save(); raise SystemExit(1)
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
ADD = ("\n\n1.4.6 — Custom Version (da_custom) and Team seat (da_seat): " + NOTE + " " + NOTE_S)
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.4.6 — Custom Version" not in old:
        call("PATCH", f"/v1/appStoreReviewDetails/{rd['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": rd["data"]["id"],
              "attributes": {"notes": (old + ADD)[-3990:]}}}, fatal=False)
    log("review notes updated")

# ---------- 4. submit ----------
for iid in NEW:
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
for iid in NEW:
    d = call("GET", f"/v2/inAppPurchases/{iid}", fatal=False)
    if d: log("iap", d["data"]["attributes"]["productId"], d["data"]["attributes"].get("state"))
save()
