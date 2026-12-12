import json, os, time, hashlib, sys
import jwt, requests

APP_ID = "6845933174"
PREFIX = "com.panoniagames.jetsetique."
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW_NOTE_C = ("Consumable: one purchase gives 3 sunset yacht cruises, one per visit to Monaco. Fly to Monaco (a free city) > Shop tab > 'Yachts in Monaco' > Rent. "
               "A 'Real-money purchase' screen with the USD price and a Cancel button appears before the App Store sheet.")
REVIEW_NOTE = ("One-time non-consumable unlock. Open the title screen > Premium (or the Fly tab) and tap the item. "
               "A 'Real-money purchase' screen with the USD price and a Cancel button appears before the App Store sheet. "
               "Restore purchases is on the title screen.")

def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISS, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, PEM,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})

def call(method, path, body=None, params=None, ok=(200, 201, 204)):
    url = path if path.startswith("http") else API + path
    for attempt in range(4):
        r = requests.request(method, url, json=body, params=params,
                             headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(5 * (attempt + 1)); continue
        break
    if r.status_code not in ok:
        print("ERR", method, path, r.status_code, r.text[:800]); raise SystemExit(1)
    return r.json() if r.text else {}

def get_all(path, params):
    out = []; d = call("GET", path, params=params)
    out += d["data"]
    while d.get("links", {}).get("next"):
        d = call("GET", d["links"]["next"]); out += d["data"]
    return out

products = json.load(open(os.path.join(HERE, "products.json")))
existing = {i["attributes"]["productId"]: i["id"] for i in get_all(f"/v1/apps/{APP_ID}/inAppPurchasesV2", {"limit": 200})}
territories = [t["id"] for t in get_all("/v1/territories", {"limit": 200}) if t["id"] != "CHN"]
print("territories:", len(territories), "existing IAPs:", len(existing))
shot = open(os.path.join(HERE, "review.png"), "rb").read()

for pid, name, price, desc, *rest in products:
    kind = rest[0] if rest else "NON_CONSUMABLE"
    shotp = os.path.join(HERE, "shots", pid + ".png")
    shot = open(shotp if os.path.exists(shotp) else os.path.join(HERE, "review.png"), "rb").read()
    full = PREFIX + pid
    if full in existing:
        iid = existing[full]; print("exists", full, iid)
    else:
        d = call("POST", "/v2/inAppPurchases", {"data": {"type": "inAppPurchases",
            "attributes": {"name": name, "productId": full, "inAppPurchaseType": kind,
                           "reviewNote": REVIEW_NOTE_C if kind == "CONSUMABLE" else REVIEW_NOTE, "familySharable": False},
            "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
        iid = d["data"]["id"]; print("created", full, iid)

    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]
    if not any(l["attributes"]["locale"] == "en-US" for l in locs):
        call("POST", "/v1/inAppPurchaseLocalizations", {"data": {"type": "inAppPurchaseLocalizations",
            "attributes": {"locale": "en-US", "name": name, "description": desc},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
        print("  localization ok")

    pts = get_all(f"/v2/inAppPurchases/{iid}/pricePoints", {"filter[territory]": "USA", "limit": 200})
    pp = [p for p in pts if p["attributes"]["customerPrice"] in (price, price + "0")]
    if not pp:
        print("  no price point for", price, [p["attributes"]["customerPrice"] for p in pts][:30]); raise SystemExit(1)
    call("POST", "/v1/inAppPurchasePriceSchedules", {"data": {"type": "inAppPurchasePriceSchedules",
        "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                          "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                          "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${p0}"}]}}},
        "included": [{"type": "inAppPurchasePrices", "id": "${p0}",
                      "attributes": {"startDate": None},
                      "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": pp[0]["id"]}},
                                        "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}]})
    print("  price ok", price)

    try:
        call("POST", "/v1/inAppPurchaseAvailabilities", {"data": {"type": "inAppPurchaseAvailabilities",
            "attributes": {"availableInNewTerritories": True},
            "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                              "availableTerritories": {"data": [{"type": "territories", "id": t} for t in territories]}}}},
             ok=(200, 201, 409))
        print("  availability ok")
    except SystemExit:
        print("  availability FAILED (continuing)")

    rs = call("GET", f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot", ok=(200, 404))
    if not rs.get("data"):
        d = call("POST", "/v1/inAppPurchaseAppStoreReviewScreenshots", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "attributes": {"fileName": pid + ".png", "fileSize": len(shot)},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
        sid = d["data"]["id"]
        for op in d["data"]["attributes"]["uploadOperations"]:
            part = shot[op["offset"]:op["offset"] + op["length"]]
            requests.request(op["method"], op["url"], data=part,
                             headers={h["name"]: h["value"] for h in op["requestHeaders"]}).raise_for_status()
        call("PATCH", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "id": sid, "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(shot).hexdigest()}}})
        print("  review screenshot ok")

print("DONE")
