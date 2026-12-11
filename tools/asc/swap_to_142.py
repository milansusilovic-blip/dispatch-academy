"""Dispatch Academy 1.4.2 (Meta SDK) submission.

If 1.4.1 is still WAITING_FOR_REVIEW: cancel that submission, rename the version to 1.4.2,
attach the new 1.4.2 build and resubmit (one review for 1.4.1 + 1.4.2 changes, same What's New).
If the version is already IN_REVIEW: stop and change nothing.
If 1.4.1 is already approved/live: create a new 1.4.2 version and submit it.
Safety: if renaming fails, the original build stays attached and 1.4.1 is resubmitted unchanged.
"""
import os, time
import jwt, requests

APP_ID = "6841949359"
OLD, NEW_V = "1.4.1", "1.4.2"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"

FIXES = {"en": "• Fixes and improvements.", "es-MX": "• Correcciones y mejoras.", "es-ES": "• Correcciones y mejoras.",
         "pt-BR": "• Correções e melhorias.", "ru": "• Исправления и улучшения.", "uk": "• Виправлення та покращення.",
         "pl": "• Poprawki i ulepszenia.", "ro": "• Remedieri și îmbunătățiri."}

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

# 1. wait for the processed 1.4.2 build
build = None
for i in range(60):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 5})
    states = [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]]
    print("builds:", states, flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = valid[0]; break
    time.sleep(60)
if not build: print("No processed 1.4.2 build"); raise SystemExit(1)
bid = build["id"]; print("build", build["attributes"]["version"], bid, flush=True)
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# 2. where is 1.4.1?
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": OLD, "filter[platform]": "IOS"})["data"]
old = vs[0] if vs else None
st = old["attributes"]["appStoreState"] if old else None
print("1.4.1 state:", st, flush=True)

if st in ("IN_REVIEW",):
    print("1.4.1 is already IN REVIEW - nothing changed. Submit 1.4.2 after it is approved."); raise SystemExit(2)

if st == "WAITING_FOR_REVIEW":
    vid = old["id"]
    old_build = call("GET", f"/v1/appStoreVersions/{vid}/build")["data"]["id"]
    subs = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS",
                                                       "filter[state]": "WAITING_FOR_REVIEW", "limit": 10})["data"]
    if not subs: print("no waiting submission found"); raise SystemExit(1)
    for s in subs:
        call("PATCH", f"/v1/reviewSubmissions/{s['id']}", {"data": {"type": "reviewSubmissions", "id": s["id"],
              "attributes": {"canceled": True}}})
        print("canceled submission", s["id"], flush=True)
    for i in range(30):
        st2, _ = version_state(vid); print("state:", st2, flush=True)
        if st2 in ("DEVELOPER_REJECTED", "PREPARE_FOR_SUBMISSION"): break
        time.sleep(20)
    ok = call("PATCH", f"/v1/appStoreVersions/{vid}", {"data": {"type": "appStoreVersions", "id": vid,
              "attributes": {"versionString": NEW_V}}}, fatal=False)
    if ok is None:
        print("rename failed - restoring 1.4.1 submission with its original build", flush=True)
        call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": old_build}})
        submit(vid); raise SystemExit(1)
    call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
    print("version renamed to", NEW_V, "and 1.4.2 build attached (What's New kept from 1.4.1)", flush=True)
    submit(vid)
else:
    v = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": NEW_V, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
    vid = v["data"]["id"]; print("version 1.4.2 created", vid)
    call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
    for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
        l = loc["attributes"]["locale"]
        txt = FIXES.get(l) or FIXES.get({"es": "es-MX", "pt": "pt-BR"}.get(l.split("-")[0], l.split("-")[0]), FIXES["en"])
        call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
              "id": loc["id"], "attributes": {"whatsNew": txt}}})
    submit(vid)
print("final:", version_state(vid))
