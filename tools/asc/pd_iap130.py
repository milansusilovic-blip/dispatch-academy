"""Panonia Dropshipping 1.3.0: create new in-app purchases (type, en-US name/description, USD price, all territories,
review screenshot + note) and change the bundle price to $14.99. Idempotent: skips what already exists."""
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
ITEMS = [
 # key, productId, type, reference name, display name, description, price
 ("usa","pd_level5_usa",N,"Level 5 USA Online Sale","Level 5: USA Online Sale","Sell inside the USA + Pro Sales Coach","9.99"),
 ("usaup","pd_l5_upgrade",N,"Level 5 upgrade for Coach owners","Level 5 upgrade","Level 5 for Pro Sales Coach owners","4.99"),
 ("mk_kr","pd_mk_korea",N,"Market South Korea","South Korea · K-Beauty","New factory in Busan + K-beauty products","0.99"),
 ("mk_jp","pd_mk_japan",N,"Market Japan","Japan · Electronics","New factory in Osaka + electronics","1.99"),
 ("mk_br","pd_mk_brazil",N,"Market Brazil","Brazil · Coffee","New farm near São Paulo + coffee","0.99"),
 ("mk_all","pd_mk_all",N,"All 3 markets","All 3 markets","Korea, Japan and Brazil markets","2.49"),
 ("cap","pd_capital",C,"Extra Capital","Extra Capital","+$5,000 game money (not real money)","0.99"),
 ("boost","pd_boost24",C,"Sales Boost 24h","Sales Boost 24h","+30% game sales for 24 hours","0.99"),
 ("starter","pd_starter",N,"Starter Pack","Starter Pack","Game money, 1 Trend Report, Modern office","1.99"),
 ("bigwh","pd_big_warehouse",N,"Bigger Warehouse","Bigger Warehouse","Storage costs in the game cut in half","1.99"),
 ("off_mod","pd_office_modern",N,"Office Modern","Office · Modern","Choose a modern office for your Desk","0.99"),
 ("off_big","pd_office_bigwh",N,"Office Big warehouse","Office · Big warehouse","Choose a big warehouse for your Desk","1.99"),
 ("fleet","pd_fleet_gold",N,"Navy Gold ship and plane","Navy & Gold ship and plane","Navy & Gold ship, plane and truck look","0.99"),
 ("trend1","pd_trend1",C,"Trend Report","Trend Report","Shows a trending product for 30 game days","0.99"),
 ("trend5","pd_trend5",C,"5 Trend Reports","5 Trend Reports","Five Trend Reports for the price of four","3.99"),
 ("photos","pd_photos",C,"Pro Photos","Pro Photos","Studio photos for one product in the game","0.99"),
 ("wh2","pd_warehouse2",N,"Second warehouse","Second warehouse","Warehouse in a second country (game)","2.99"),
 ("tip1","pd_tip_small",C,"Tip small","Small tip","Support Panonia Games. Unlocks nothing.","0.99"),
 ("tip3","pd_tip_big",C,"Tip big","Big tip","Support Panonia Games. Unlocks nothing.","2.99"),
 ("tip5","pd_tip_huge",C,"Tip huge","Huge tip","Support Panonia Games. Unlocks nothing.","4.99"),
]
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
             "inAppPurchaseType": typ, "reviewNote": NOTE, "familySharable": False},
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
    if not ss or not ss.get("data"):
        fn = f"tools/asc/iapshots/{key}.jpg"; data = open(fn, "rb").read()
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
    st = call("GET", f"/v2/inAppPurchases/{iid}", soft=True)
    log("  state", st and st["data"]["attributes"].get("state"))
# bundle price -> 14.99 and new description
b = existing.get("pd_bundle")
if b:
    set_price(b["id"], "14.99")
    for loc in (call("GET", f"/v2/inAppPurchases/{b['id']}/inAppPurchaseLocalizations", soft=True) or {"data": []})["data"]:
        call("PATCH", f"/v1/inAppPurchaseLocalizations/{loc['id']}", {"data": {"type": "inAppPurchaseLocalizations", "id": loc["id"],
             "attributes": {"name": "All levels", "description": "Levels 2, 3, 4 and 5 with Pro Sales Coach"}}}, soft=True)
    log("bundle updated")
open("iap_log.txt", "w").write("\n".join(LOG) + "\n")
