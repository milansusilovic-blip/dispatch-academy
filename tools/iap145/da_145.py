"""Dispatch Academy 1.4.5 — Shop update.
1) Creates the new in-app purchases (name, price, availability, review screenshot, en-US text).
2) Waits for the processed 1.4.5 build.
3) If 1.4.4 is still WAITING_FOR_REVIEW: cancels it and renames the version to 1.4.5 (1.4.5 contains 1.4.4).
   If a version is IN_REVIEW: stops and changes nothing. Otherwise creates 1.4.5.
4) Attaches the build, sets What's New, sends the new in-app purchases and the version to review.
Writes a short report to status.txt.
"""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.4.5"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def save():
    open("status.txt", "w").write("\n".join(OUT) + "\n")

NOTE = ("Open the game, tap the yellow SHOP button (bottom-left of the home screen), pick a tab "
        "(Top / Learn / Agency / Style / Boosts) and tap this item, then 'Get it'. Restore is in the Shop header. "
        "Training game with fictional companies and game money only — no real earnings, no job offers.")
NOTE_C = ("Consumable. " + NOTE + " +5 loads adds 5 extra loads for today for free players; Second Chance replays a broker call "
          "after the player passes on the final offer; Double Pay doubles in-game money for 48 hours.")
# productId, reference name (<=64), display name (<=30), description (<=45), USD price, type
P = [
 ("da_kit", "Survival Kit", "Survival Kit", "100 broker phrases, rate checker, emails", "2.99", "NON_CONSUMABLE"),
 ("da_agency", "Dispatch Agency", "Your Dispatch Agency", "Run your own agency with 3 client trucks", "1.99", "NON_CONSUMABLE"),
 ("da_ag6", "Agency 6 trucks", "Growing Agency", "Agency grows to 6 client trucks", "0.99", "NON_CONSUMABLE"),
 ("da_ag10", "Agency 10 trucks", "Big Agency", "Agency grows to 10 client trucks", "1.99", "NON_CONSUMABLE"),
 ("da_ag15", "Agency 15 trucks", "Dispatch Empire", "15 client trucks + assistant dispatcher", "2.99", "NON_CONSUMABLE"),
 ("da_roads", "Roads and Rules", "Roads & Rules", "Highways, truck signs, state rules, quiz", "1.99", "NON_CONSUMABLE"),
 ("da_tz", "Time Zones", "Time Zones", "US time zones on the map, in your own time", "0.99", "NON_CONSUMABLE"),
 ("da_lanes", "Hot Lanes", "Hot Lanes", "Best freight lanes by season", "1.49", "NON_CONSUMABLE"),
 ("da_cert", "Certificate", "Certificate", "Game certificate with your name", "1.99", "NON_CONSUMABLE"),
 ("da_ray", "Ray Unlimited", "Ray Unlimited", "Unlimited questions for Ray, your mentor", "0.99", "NON_CONSUMABLE"),
 ("da_themes", "Themes", "Themes", "Night Shift, Chrome & Red, Desert Highway", "1.49", "NON_CONSUMABLE"),
 ("da_horn", "Horn and CB Radio", "Horn & CB Radio", "Truck horn, CB radio and your call sign", "1.49", "NON_CONSUMABLE"),
 ("da_starter", "Starter Pack", "Starter Pack", "+10 loads, Night Shift theme, Horn & CB", "1.99", "NON_CONSUMABLE"),
 ("da_plus5", "Plus 5 loads today", "+5 Loads Today", "5 extra loads for today", "0.99", "CONSUMABLE"),
 ("da_sc", "Second Chance", "Second Chance", "Replay one broker call", "0.99", "CONSUMABLE"),
 ("da_sc5", "Five Second Chances", "5 Second Chances", "Replay five broker calls", "2.99", "CONSUMABLE"),
 ("da_dp", "Double Pay Weekend", "Double Pay Weekend", "2x game money and XP for 48 hours", "0.99", "CONSUMABLE"),
]
WN = {
 "en": "• New Shop with small one-time purchases\n• Survival Kit: 100 broker phrases with audio, rate checker, email templates, day-one checklists\n• Open your own Dispatch Agency\n• Roads & Rules, Time Zones, Hot Lanes, game certificate\n• Themes, truck horn and CB radio sounds\n• Translations for every new screen\nTraining game: fictional companies, game money only.",
 "es": "• Nueva tienda con compras únicas pequeñas\n• Survival Kit: 100 frases de bróker con audio, calculadora de tarifa, correos y listas\n• Abre tu propia agencia de despacho\n• Caminos y reglas, zonas horarias, rutas calientes, certificado del juego\n• Temas, bocina y radio CB\nJuego de práctica: empresas ficticias, solo dinero del juego.",
 "pt": "• Nova loja com pequenas compras únicas\n• Survival Kit: 100 frases de bróker com áudio, calculadora de frete, e-mails e listas\n• Abra sua própria agência de despacho\n• Estradas e regras, fusos horários, rotas quentes, certificado do jogo\n• Temas, buzina e rádio PX\nJogo de treino: empresas fictícias, só dinheiro do jogo.",
 "ru": "• Новый магазин с небольшими разовыми покупками\n• Survival Kit: 100 брокерских фраз со звуком, калькулятор ставки, письма и чек-листы\n• Открой своё диспетчерское агентство\n• Дороги и правила, часовые пояса, горячие направления, сертификат игры\n• Темы, гудок и рация CB\nУчебная игра: вымышленные компании, только игровые деньги.",
 "uk": "• Новий магазин з невеликими разовими покупками\n• Survival Kit: 100 брокерських фраз зі звуком, калькулятор ставки, листи й чек-листи\n• Відкрий свою диспетчерську агенцію\n• Дороги й правила, часові пояси, гарячі напрямки, сертифікат гри\n• Теми, гудок і рація CB\nНавчальна гра: вигадані компанії, лише ігрові гроші.",
 "pl": "• Nowy sklep z małymi jednorazowymi zakupami\n• Survival Kit: 100 zwrotów brokerskich z dźwiękiem, kalkulator stawki, maile i listy\n• Otwórz własną agencję dyspozytorską\n• Drogi i przepisy, strefy czasowe, gorące trasy, certyfikat z gry\n• Motywy, klakson i CB radio\nGra szkoleniowa: zmyślone firmy, tylko pieniądze z gry.",
 "ro": "• Magazin nou cu cumpărături mici unice\n• Survival Kit: 100 de fraze de broker cu sunet, calculator de tarif, e-mailuri și liste\n• Deschide-ți propria agenție de dispecerat\n• Drumuri și reguli, fusuri orare, rute fierbinți, certificat din joc\n• Teme, claxon și stație CB\nJoc de antrenament: firme inventate, doar bani din joc.",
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
                           "reviewNote": NOTE_C if kind == "CONSUMABLE" else NOTE, "familySharable": False},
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
