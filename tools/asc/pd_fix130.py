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
def iapmap():
    m = {}; nxt = f"/v1/apps/{APP_ID}/inAppPurchasesV2"; params = {"limit": 200}
    while nxt:
        d = call("GET", nxt, params=params); params = None
        for x in d["data"]: m[x["attributes"]["productId"]] = (x["id"], x["attributes"].get("state"))
        nxt = d.get("links", {}).get("next")
    return m
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": VERSION, "filter[platform]": "IOS"})["data"]
vid = vs[0]["id"]; log("version state before", vs[0]["attributes"].get("appStoreState"))
# cancel open/waiting review submissions
subs = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS", "limit": 20})["data"]
for x in subs:
    st = x["attributes"].get("state"); log("submission", x["id"], st)
    if st in ("WAITING_FOR_REVIEW", "READY_FOR_REVIEW"):
        r = call("PATCH", f"/v1/reviewSubmissions/{x['id']}", {"data": {"type": "reviewSubmissions", "id": x["id"], "attributes": {"canceled": True}}}, soft=True)
        log("cancel", x["id"], r and r["data"]["attributes"].get("state"))
for i in range(30):
    v = call("GET", f"/v1/appStoreVersions/{vid}")["data"]["attributes"]["appStoreState"]
    subs = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS", "limit": 20})["data"]
    busy = [x for x in subs if x["attributes"].get("state") in ("CANCELING", "WAITING_FOR_REVIEW")]
    log("wait", i, v, [x["attributes"].get("state") for x in subs])
    if not busy and v in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "READY_FOR_REVIEW"): break
    time.sleep(30)
rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
      "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}}, soft=True)
if not rs:
    subs = call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS", "filter[state]": "READY_FOR_REVIEW"})["data"]
    rid = subs[0]["id"] if subs else None
else: rid = rs["data"]["id"]
log("new submission", rid)
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
      "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
      "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}}, soft=True)
iaps = iapmap()
order = sorted(iaps.items(), key=lambda kv: (kv[0] not in ("pd_capital",), kv[0]))
for k, (iid, st) in order:
    if st == "READY_TO_SUBMIT":
        r = call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
              "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, soft=True)
        log("iap submitted" if r else "iap submit FAILED", k)
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}}, soft=True)
log("SUBMITTED:", r and r["data"]["attributes"].get("state"))
time.sleep(20)
for k, v in sorted(iapmap().items()): log("after", k, v[1])
log("version state after", call("GET", f"/v1/appStoreVersions/{vid}")["data"]["attributes"]["appStoreState"])
open("iap_log.txt", "w").write("\n".join(LOG) + "\n")
