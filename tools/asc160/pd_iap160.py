"""Panonia Dropshipping 1.6.0: create Africa Pro (+14 single countries), the offers (Levels 2+3+4, All Countries Pro,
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
 ("af","pd_level_africa",N,"Africa Pro","Africa Pro","14 African countries: companies, AGOA, ports","14.99"),
 ("afc","pd_af_za",N,"Africa Pro South Africa","Africa Pro · South Africa"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ng",N,"Africa Pro Nigeria","Africa Pro · Nigeria"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ke",N,"Africa Pro Kenya","Africa Pro · Kenya"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_eg",N,"Africa Pro Egypt","Africa Pro · Egypt"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ma",N,"Africa Pro Morocco","Africa Pro · Morocco"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_gh",N,"Africa Pro Ghana","Africa Pro · Ghana"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_et",N,"Africa Pro Ethiopia","Africa Pro · Ethiopia"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ci",N,"Africa Pro Cote d'Ivoire","Africa Pro · Cote d'Ivoire"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_tz",N,"Africa Pro Tanzania","Africa Pro · Tanzania"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_mg",N,"Africa Pro Madagascar","Africa Pro · Madagascar"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ug",N,"Africa Pro Uganda","Africa Pro · Uganda"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_rw",N,"Africa Pro Rwanda","Africa Pro · Rwanda"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_tn",N,"Africa Pro Tunisia","Africa Pro · Tunisia"[:30],"One African country in Africa Pro","3.99"),
 ("afc","pd_af_ls",N,"Africa Pro Lesotho","Africa Pro · Lesotho"[:30],"One African country in Africa Pro","3.99"),
 ("of_free","pd_offer_l234",N,"Offer Levels 2 3 4","Levels 2 + 3 + 4","Levels 2, 3 and 4 in one purchase","5.99"),
 ("of_all","pd_all_pro",N,"All Countries Pro","All Countries Pro","Every Country Pro pack in one purchase","29.99"),
 ("of_lny","pd_lny27",N,"Lunar New Year Pack 2027","Lunar New Year Pack","Game money, 2 Trend Reports, 24h boost","1.99"),
 ("ty","pd_ty_usa",N,"Thank-you USA Online Sale Pro","USA Online Sale Pro −30%"[:30],"USA Online Sale Pro at the thank-you price","6.99"),
 ("ty","pd_ty_china",N,"Thank-you China Sourcing Pro","China Sourcing Pro −30%"[:30],"China Sourcing Pro at the thank-you price","6.99"),
 ("ty","pd_ty_uk",N,"Thank-you UK Business Pro","UK Business Pro −30%"[:30],"UK Business Pro at the thank-you price","6.99"),
 ("ty","pd_ty_au",N,"Thank-you Australia Business Pro","Australia Business Pro −30%"[:30],"Australia Business Pro at the thank-you price","6.99"),
 ("ty","pd_ty_uae",N,"Thank-you Dubai Business Pro","Dubai Business Pro −30%"[:30],"Dubai Business Pro at the thank-you price","6.99"),
 ("ty","pd_ty_swiss",N,"Thank-you Swiss Banking Pro","Swiss Banking Pro −30%"[:30],"Swiss Banking Pro at the thank-you price","10.49"),
 ("ty","pd_ty_africa",N,"Thank-you Africa Pro","Africa Pro −30%"[:30],"Africa Pro at the thank-you price","10.49"),
]
NOTE_AF = ("Africa Pro is a learning pack inside Panonia Dropshipping: 14 African countries, company setup cards, AGOA duty rules and ports. "
           "To test: tap the gold Shop button > Country Pro > Africa Pro, or the Africa star on the map. Single countries can also be bought one by one. Game money only.")
NOTE_OF = ("Offer screens: 'Levels 2+3+4' appears when the 2 free imports are used (Shop > Offers strip at the top). 'All Countries Pro' unlocks every Country Pro pack "
           "(Shop > Offers). 'Lunar New Year Pack' is a seasonal pack sold until 28 Feb 2027. Game money only; no real income is promised.")
NOTE_TY = ("Thank-you price: after a player buys their first Country Pro, the next Country Pro is offered at -30% for 7 days (Shop > Offers > Thank-you price). "
           "It unlocks the same content as the normal pack. Game money only.")
NOTES = {"pd_custom": NOTE_CV, "pd_seat": NOTE_SEAT}
for _k, _p, *_r in ITEMS:
    NOTES[_p] = NOTE_AF if _k in ("af", "afc") else NOTE_TY if _k == "ty" else NOTE_OF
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
    if not ss or not ss.get("data"):
        fn = f"tools/asc160/iapshots/{key}.jpg"; data = open(fn, "rb").read()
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
open("iap_log.txt", "w").write("\n".join(LOG) + "\n")
