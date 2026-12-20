"""Panonia Dropshipping 1.6.1: create the Taiwan Tech & Gaming packs. (was 1.6.0: Africa Pro (+14 single countries), the offers (Levels 2+3+4, All Countries Pro,
Lunar New Year) and the thank-you -30% Country Pro products. Idempotent: skips what already exists. Run only after Milan says yes."""
import os, time, hashlib, json
import jwt, requests
APP_ID = "6845047880"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]; PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); LOG.append(s)
def tok():
    n = int(time.time())
    return jwt.encode({"iss": ISS, "iat": n, "exp": n + 1100, "aud": "appstoreconnect-v1"}, PEM, algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})
def call(m, p, body=None, params=None, ok=(200, 201, 204), soft=False):
    url = p if p.startswith("http") else API + p
    for a in range(5):
        r = requests.request(m, url, json=body, params=params, headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500: time.sleep(5 * (a + 1)); continue
        break
    if r.status_code not in ok:
        log("ERR", m, p, r.status_code, r.text[:800])
        if soft: return None
        raise SystemExit(1)
    return r.json() if r.text else {}
NOTE = ("Panonia Dropshipping is an educational import/export game. Open the gold Shop button in the middle of the bottom bar "
        "(or the Unlock button at the top right / Levels). Tap any item to see what it does, then Buy. "
        "All money in the game is game money; no real income is promised.")
C, N = "CONSUMABLE", "NON_CONSUMABLE"
TEAM_CODE = "PDT-eyJjIjoiUmV2aWV3IEFjYWRlbXkiLCJzIjpbIlVTIiwiVUsiXSwiYiI6WyJDTiJdLCJ0IjpbInByb2QiLCJzdXAiLCJwcmljZSJdfQ-7X9DGX"
NOTE_CV = ("Panonia Dropshipping is an educational game. Custom Version = a version of the game prepared for a business, school or course "
           "(their name, chosen topics with Nina's lessons, full game). To test: open the gold Shop button, tap 'I have a code', enter PD7RVW, "
           "you see the preview, then tap 'Unlock for $39.99'. The request form only opens the user's own email app to office@panonia-games.com; "
           "nothing is paid before the user sees the version. Game money only; no real income is promised.")
NOTE_SEAT = ("Team seat = one person joins the custom version of their company or school (lessons + all levels + chosen Pro countries). "
             "To test: open Shop, tap 'I have a code', paste this team code: " + TEAM_CODE + " then tap 'Join the team - $9.99'. "
             "One-time purchase per person, no subscription. Game money only.")
ITEMS = [
 ("tech","pd_mk_tech",N,"Taiwan Tech and Gaming","Taiwan · Tech & Gaming","New Taiwan factory + 9 tech products","2.99"),
 ("tech","pd_mk_tech_l4",N,"Taiwan Tech and Gaming L4","Tech & Gaming (Level 4 price)","Tech & Gaming pack for Level 4 owners","1.99"),
]
NOTE_TECH = ("Taiwan · Tech & Gaming is a learning market pack inside Panonia Dropshipping: a new Taiwan factory and 9 tech products "
             "(consoles, graphics cards, RAM, SSDs, headsets, gaming laptops) with Nina's lessons on FCC rules, lithium batteries, tariffs and fakes. "
             "To test: tap the gold Shop button > Markets > Taiwan · Tech & Gaming, then Buy. Players who own Level 4 see the same pack at the "
             "discounted Level 4 price (pd_mk_tech_l4); it unlocks identical content. Game money only; no real income is promised.")
NOTES = {"pd_custom": NOTE_CV, "pd_seat": NOTE_SEAT}
for _k, _p, *_r in ITEMS:
    NOTES[_p] = NOTE_TECH
for v in call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 4})["data"]:
    log("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
existing = {}
nxt = f"/v1/apps/{APP_ID}/inAppPurchasesV2"; params = {"limit": 200}
while nxt:
    d = call("GET", nxt, params=params); params = None
    for x in d["data"]: existing[x["attributes"]["productId"]] = x
    nxt = d.get("links", {}).get("next")
log("existing:", sorted(existing))
terr = []
nxt = "/v1/territories"; params = {"limit": 200}
while nxt:
    d = call("GET", nxt, params=params); params = None
    terr += [t["id"] for t in d["data"]]; nxt = d.get("links", {}).get("next")
log("territories", len(terr))
def price_point(iid, usd):
    nxt = f"/v2/inAppPurchases/{iid}/pricePoints"; params = {"filter[territory]": "USA", "limit": 200}
    while nxt:
        d = call("GET", nxt, params=params); params = None
        for p in d["data"]:
            if p["attributes"]["customerPrice"] in (usd, usd + "0"): return p["id"]
        nxt = d.get("links", {}).get("next")
    return None
def set_price(iid, usd):
    pp = price_point(iid, usd)
    if not pp: log("  no price point", usd); return
    call("POST", "/v1/inAppPurchasePriceSchedules", {"data": {"type": "inAppPurchasePriceSchedules",
        "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                          "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                          "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${p0}"}]}}},
        "included": [{"type": "inAppPurchasePrices", "id": "${p0}", "attributes": {"startDate": None},
                      "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": pp}}}}]}, soft=True)
    log("  price", usd)
for key, pid, typ, ref, name, desc, usd in ITEMS:
    x = existing.get(pid)
    if x: iid = x["id"]; log(pid, "exists", x["attributes"].get("state"))
    else:
        r = call("POST", "/v2/inAppPurchases", {"data": {"type": "inAppPurchases", "attributes": {"name": ref, "productId": pid,
             "inAppPurchaseType": typ, "reviewNote": NOTES.get(pid, NOTE), "familySharable": False},
             "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}}, soft=True)
        if not r: continue
        iid = r["data"]["id"]; log(pid, "created", iid)
    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations", soft=True) or {"data": []}
    if not locs["data"]:
        call("POST", "/v1/inAppPurchaseLocalizations", {"data": {"type": "inAppPurchaseLocalizations", "attributes": {"locale": "en-US", "name": name, "description": desc},
             "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True); log("  loc en-US")
    sch = call("GET", f"/v2/inAppPurchases/{iid}/iapPriceSchedule", soft=True)
    has_price = False
    if sch:
        mp = call("GET", f"/v1/inAppPurchasePriceSchedules/{sch['data']['id']}/manualPrices", params={"limit": 5}, soft=True)
        has_price = bool(mp and mp.get("data"))
    if not has_price: set_price(iid, usd)
    av = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseAvailability", soft=True, ok=(200,))
    if not av:
        call("POST", "/v1/inAppPurchaseAvailabilities", {"data": {"type": "inAppPurchaseAvailabilities", "attributes": {"availableInNewTerritories": True},
             "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                               "availableTerritories": {"data": [{"type": "territories", "id": t} for t in terr]}}}}, soft=True); log("  availability")
    ss = call("GET", f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot", soft=True, ok=(200,))
    if ss and ss.get("data"):
        ds = (ss["data"]["attributes"].get("assetDeliveryState") or {}).get("state")
        log("  screenshot state", ds)
        if ds != "COMPLETE":
            call("DELETE", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{ss['data']['id']}", soft=True); ss = None; log("  deleted broken screenshot")
    if not ss or not ss.get("data"):
        fn = f"tools/asc161/iapshots/{key}.jpg"; data = open(fn, "rb").read()
        r = call("POST", "/v1/inAppPurchaseAppStoreReviewScreenshots", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
             "attributes": {"fileName": key + ".jpg", "fileSize": len(data)},
             "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
        if r:
            sid = r["data"]["id"]
            for op in r["data"]["attributes"]["uploadOperations"]:
                chunk = data[op["offset"]:op["offset"] + op["length"]]
                requests.request(op["method"], op["url"], data=chunk, headers={h["name"]: h["value"] for h in op["requestHeaders"]})
            call("PATCH", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots", "id": sid,
                 "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(data).hexdigest()}}}, soft=True)
            log("  screenshot")
    time.sleep(20)
    st = call("GET", f"/v2/inAppPurchases/{iid}", soft=True)
    log("  state", st and st["data"]["attributes"].get("state"))
    if os.environ.get("SUBMIT_IAP") == "yes":
        r = call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
              "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
        st = call("GET", f"/v2/inAppPurchases/{iid}", soft=True)
        log("  submitted ->", st and st["data"]["attributes"].get("state"))
open("iap_log.txt", "w").write("\n".join(LOG) + "\n")
