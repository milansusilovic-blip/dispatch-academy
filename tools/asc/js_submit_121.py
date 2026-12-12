"""Jetsetique 1.2.1: attach build >= MIN_BUILD, What's New, add 7 new IAPs, submit for review."""
import os, time
import jwt, requests

APP_ID = "6845933174"
NEW_V = "1.2.1"; MIN_BUILD = int(os.environ.get("MIN_BUILD","3"))
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"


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
        print("ERR", method, path, r.status_code, r.text[:1500], flush=True)
        if fatal: raise SystemExit(1)
        return None
    return r.json() if r.text else {}

def submit(vid):
    rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
              "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
    rid = rs["data"]["id"]
    call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
              "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
              "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
    r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid,
              "attributes": {"submitted": True}}})
    print("SUBMITTED for review:", r["data"]["attributes"].get("state"), flush=True)

def version_state(vid):
    a = call("GET", f"/v1/appStoreVersions/{vid}")["data"]["attributes"]
    return a.get("appStoreState"), a.get("versionString")


WHATS_NEW = """New Year is here!
• Festive lights in Paris, London, Vienna, Rome and more, plus fireworks when you land in Paris
• Swiss Alps sleigh ride
• New destination: Marrakech, with a riad pool photo shoot
• Monaco VIP race weekend (the race, teams and cars are fictional)
• Rent a yacht in Monaco, or buy your own, name it and sail the Mediterranean at sunset
• World map button and a quick Fly button when you tap a city
• Brighter Glimmer and Wander photo choices
• New app icon"""
IAPS = {"city_marrakech":"6846359599","ny_sleigh":"6846359608","monaco_vip":"6846359674","yacht_rental":"6846359584",
        "yacht_riviera":"6846359755","yacht_seabreeze":"6846359698","yacht_diamond":"6846359728"}

# 1) IAP states must be ready before anything is submitted
bad = []
for k, i in IAPS.items():
    st = call("GET", f"/v2/inAppPurchases/{i}")["data"]["attributes"]["state"]
    print("IAP", k, st, flush=True)
    if st not in ("READY_TO_SUBMIT", "WAITING_FOR_REVIEW", "IN_REVIEW", "APPROVED"):
        bad.append((k, st))
if bad:
    print("IAPs not ready - nothing submitted:", bad); raise SystemExit(3)

# 2) wait for processed build
build = None
for i in range(70):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    print("builds:", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= MIN_BUILD]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    time.sleep(60)
if not build: print("No processed build"); raise SystemExit(1)
bid = build["id"]; print("build", build["attributes"]["version"], bid, flush=True)
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# 3) version
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 10})["data"]
for v in vs: print("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
if any(v["attributes"]["appStoreState"] in ("WAITING_FOR_REVIEW", "IN_REVIEW") for v in vs):
    print("Another version is already waiting/in review - nothing changed."); raise SystemExit(2)
ed = [v for v in vs if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED")]
if ed:
    vid = ed[0]["id"]
    if ed[0]["attributes"]["versionString"] != NEW_V:
        call("PATCH", f"/v1/appStoreVersions/{vid}", {"data": {"type": "appStoreVersions", "id": vid, "attributes": {"versionString": NEW_V}}})
else:
    vid = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": NEW_V, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
print("version id", vid, flush=True)
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": WHATS_NEW}}})
    print("whatsNew", loc["attributes"]["locale"], flush=True)

# 4) review submission: reuse a draft or create one, add version, add IAPs, submit
rid = None
for rs in call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[state]": "READY_FOR_REVIEW"})["data"]:
    rid = rs["id"]; print("reusing draft submission", rid)
if not rid:
    rid = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
              "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
      "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
      "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}}, ok=(200, 201, 204, 409), fatal=False)
for k, i in IAPS.items():
    st = call("GET", f"/v2/inAppPurchases/{i}")["data"]["attributes"]["state"]
    if st != "READY_TO_SUBMIT": print("IAP", k, "already", st); continue
    r = call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions", "relationships": {
          "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": i}}}}}, fatal=False)
    print("IAP submit", k, "ok" if r is not None else "FAILED", flush=True)
items = call("GET", f"/v1/reviewSubmissions/{rid}/items", params={"limit": 50}, fatal=False)
print("items in submission:", len(items["data"]) if items else "?")
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
print("SUBMITTED:", r["data"]["attributes"].get("state"), flush=True)
time.sleep(10)
print("final:", version_state(vid))
for k, i in IAPS.items():
    print("IAP", k, call("GET", f"/v2/inAppPurchases/{i}")["data"]["attributes"]["state"])
