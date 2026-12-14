"""Panonia Dropshipping: rename the Level 5 / bundle in-app purchases, create App Store version VERSION,
attach the newest processed build, set What's New and submit for App Review."""
import os, time
import jwt, requests
APP_ID = "6845047880"
VERSION = os.environ.get("VERSION", "1.2.1")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
WHATS_NEW = ("New in 1.3.1:\n"
 "- New Bright world map style in the Shop: blue sea and warm, colorful countries.\n"
 "- Country names on the map grow as you zoom in.\n"
 "- Bigger, full-screen map with a smart bottom panel that moves out of the way.\n"
 "- Nina's helper card no longer covers titles when minimized.\n\n"
 "A learning game. Game money only. No income guaranteed.")
IAP = {}
NEW_IAP = "6846949028"
def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISS, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, PEM,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})
def call(method, path, body=None, params=None, ok=(200, 201, 204), soft=False):
    url = path if path.startswith("http") else API + path
    for attempt in range(5):
        r = requests.request(method, url, json=body, params=params,
                             headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(5 * (attempt + 1)); continue
        break
    if r.status_code not in ok:
        print("ERR", method, path, r.status_code, r.text[:1500])
        if soft: return None
        raise SystemExit(1)
    return r.json() if r.text else {}

# 0. state of existing versions
for v in call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 5})["data"]:
    print("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])

# 1. rename the two in-app purchases (English display name + description)
for iid, (name, desc) in IAP.items():
    st = call("GET", f"/v2/inAppPurchases/{iid}", soft=True)
    print("iap", iid, st and st["data"]["attributes"].get("state"))
    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations", soft=True)
    for loc in (locs or {}).get("data", []):
        call("PATCH", f"/v1/inAppPurchaseLocalizations/{loc['id']}", {"data": {"type": "inAppPurchaseLocalizations",
             "id": loc["id"], "attributes": {"name": name, "description": desc}}}, soft=True)
        print("  renamed", loc["attributes"]["locale"], "->", name)

# 2. wait for the processed build
build = None
for i in range(90):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": VERSION,
                                          "sort": "-uploadedDate", "limit": 5})
    print("builds:", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = valid[0]; break
    time.sleep(60)
if not build: print("No processed build"); raise SystemExit(1)
bid = build["id"]
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# 3. version
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": VERSION, "filter[platform]": "IOS"})["data"]
if vs: vid = vs[0]["id"]
else:
    vid = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": VERSION, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
print("version", VERSION, vid, "build", build["attributes"]["version"])
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": WHATS_NEW}}})
    print("whats new:", loc["attributes"]["locale"])

# 4. submit
ex = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[state]": "READY_FOR_REVIEW", "filter[platform]": "IOS"})["data"]
if ex:
    rid = ex[0]["id"]; print("reusing draft submission", rid)
else:
    rid = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
print("SUBMITTED for review:", r["data"]["attributes"].get("state"))
# renamed in-app purchases go to review too (ignored if Apple doesn't need it)
for iid in IAP:
    call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
          "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
st = call("GET", f"/v2/inAppPurchases/{NEW_IAP}", soft=True)
print("pd_map_bright state before:", st and st["data"]["attributes"].get("state"))
call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
      "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": NEW_IAP}}}}}, soft=True)
st = call("GET", f"/v2/inAppPurchases/{NEW_IAP}", soft=True)
print("pd_map_bright state after:", st and st["data"]["attributes"].get("state"))
print("done")
