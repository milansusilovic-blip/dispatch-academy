"""Jetsetique 1.2.1: attach build >= MIN_BUILD, What's New, add 7 new IAPs, submit for review."""
import os, time
import jwt, requests

APP_ID = "6845933174"
NEW_V = "1.2.2"; MIN_BUILD = int(os.environ.get("MIN_BUILD","7"))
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


WHATS_NEW = """Two new dream destinations and more:
• Maldives: overwater villas, a lagoon boutique and snorkeling (premium)
• Aspen: a ski resort in the Rocky Mountains (premium)
• Daily gift: come back every day for a bigger reward
• Dress up Coco with a bow, a sweater, sunglasses or a tiara
• Beautiful new start screen in Paris
• Better measurement of which of our ads people liked (you choose whether to allow tracking)"""

# 1) wait for processed build
build = None
for i in range(70):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V, "sort": "-uploadedDate", "limit": 10})
    print("builds:", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= MIN_BUILD]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    time.sleep(60)
if not build: print("No processed build"); raise SystemExit(1)
bid = build["id"]; print("build", build["attributes"]["version"], bid, flush=True)
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# 2) version (prepare only, NOT submitted)
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 10})["data"]
for v in vs: print("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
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
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": loc["id"], "attributes": {"whatsNew": WHATS_NEW}}})
    print("whatsNew", loc["attributes"]["locale"], flush=True)

# 3) age rating: show current declaration and try a 13+ override
infos = call("GET", f"/v1/apps/{APP_ID}/appInfos")["data"]
for inf in infos:
    st = inf["attributes"].get("appStoreState") or inf["attributes"].get("state")
    print("appInfo", inf["id"], st, inf["attributes"].get("appStoreAgeRating"))
    ar = call("GET", f"/v1/appInfos/{inf['id']}/ageRatingDeclaration", fatal=False)
    if not ar: continue
    a = ar["data"]; print("ageRating attrs:", a["attributes"], flush=True)
    if st in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "READY_FOR_REVIEW", None):
        for key, val in (("ageRatingOverrideV2", "THIRTEEN_PLUS"),):
            r = call("PATCH", f"/v1/ageRatingDeclarations/{a['id']}", {"data": {"type": "ageRatingDeclarations", "id": a["id"], "attributes": {key: val}}}, fatal=False)
            print("override", key, val, "ok" if r else "failed", flush=True)
print("PREPARED - not submitted. Waiting for App Privacy update.")
