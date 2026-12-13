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
VERSION="1.3.0"
WHATS_NEW = ("New in 1.3.0:\n"
 "- Shop: a gold Shop button in the bottom bar with levels, boosts, new markets, styles, tools and a second warehouse. Tap any item to see what it does.\n"
 "- Level 5 - USA Online Sale Domestic: sell inside the USA from your own US city, with Nina guiding every step. Includes the Pro Sales Coach.\n"
 "- New markets: South Korea (K-beauty), Japan (electronics), Brazil (coffee) with new factories and sea routes.\n"
 "- Brand Look in Level 3: your name and logo on the boxes in the factory and on the ship, plane and truck.\n"
 "- Second warehouse in another country, new catalog cards with flags, translations for all 31 languages.\n\n"
 "Optional in-app purchases. Educational game. Game money only. No income guaranteed.")
iaps = {}
nxt = f"/v1/apps/{APP_ID}/inAppPurchasesV2"; params = {"limit": 200}
while nxt:
    d = call("GET", nxt, params=params); params = None
    for x in d["data"]: iaps[x["attributes"]["productId"]] = (x["id"], x["attributes"].get("state"))
    nxt = d.get("links", {}).get("next")
for k, v in sorted(iaps.items()): log("iap", k, v[1])
build = None
for i in range(60):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": VERSION, "sort": "-uploadedDate", "limit": 5})
    log("builds:", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]])
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = valid[0]; break
    time.sleep(60)
if not build: log("No processed build"); open("iap_log.txt","w").write("\n".join(LOG)+"\n"); raise SystemExit(0)
bid = build["id"]
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}}, soft=True)
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": VERSION, "filter[platform]": "IOS"})["data"]
vid = vs[0]["id"] if vs else call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
      "attributes": {"platform": "IOS", "versionString": VERSION, "releaseType": "AFTER_APPROVAL"},
      "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
log("version", VERSION, vid, "build", build["attributes"]["version"])
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": loc["id"], "attributes": {"whatsNew": WHATS_NEW}}}, soft=True)
# in-app purchases for review
for k, (iid, st) in sorted(iaps.items()):
    if st in ("READY_TO_SUBMIT",):
        r = call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
              "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
        log("iap submitted" if r else "iap submit FAILED", k)
rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
      "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}}, soft=True)
if rs:
    rid = rs["data"]["id"]
    call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}}, soft=True)
    r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}}, soft=True)
    log("SUBMITTED:", r and r["data"]["attributes"].get("state"))
for k, v in sorted(iaps.items()):
    s2 = call("GET", f"/v2/inAppPurchases/{v[0]}", soft=True); log("after", k, s2 and s2["data"]["attributes"].get("state"))
open("iap_log.txt", "w").write("\n".join(LOG) + "\n")
