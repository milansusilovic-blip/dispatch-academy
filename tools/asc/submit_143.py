"""Dispatch Academy 1.4.3 (Ray tutorial) submission. Creates 1.4.3 with build >= MIN_BUILD and submits it.
Old notes:

If 1.4.1 is still WAITING_FOR_REVIEW: cancel that submission, rename the version to 1.4.2,
attach the new 1.4.2 build and resubmit (one review for 1.4.1 + 1.4.2 changes, same What's New).
If the version is already IN_REVIEW: stop and change nothing.
If 1.4.1 is already approved/live: create a new 1.4.2 version and submit it.
Safety: if renaming fails, the original build stays attached and 1.4.1 is resubmitted unchanged.
"""
import os, time
import jwt, requests

APP_ID = "6841949359"
NEW_V = "1.4.3"; MIN_BUILD = int(os.environ.get("MIN_BUILD","28"))
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"

FIXES = {"en": "• New: Ray, your mentor, walks you through your first load step by step.\n• PRO: tap “Why did this happen?” on any problem — see why it happened, what a pro dispatcher does and the US rule.\n• PRO loads and broker chats are now fully translated.", "es-MX": "• Nuevo: Ray, tu mentor, te guía paso a paso en tu primera carga.\n• PRO: toca “¿Por qué pasó esto?” en cualquier problema — ve por qué pasó, qué hace un dispatcher profesional y la regla de EE. UU.\n• Las cargas PRO y los chats con brokers ya están traducidos.", "pt-BR": "• Novo: Ray, seu mentor, te guia passo a passo na primeira carga.\n• PRO: toque em “Por que isso aconteceu?” em qualquer problema — veja o motivo, o que um despachante profissional faz e a regra dos EUA.\n• Cargas PRO e conversas com brokers agora totalmente traduzidas.", "ru": "• Новое: Рэй, твой наставник, пошагово проведёт через первый груз.\n• PRO: нажми «Почему это случилось?» у любой проблемы — причина, что делает профи-диспетчер и правило США.\n• PRO-грузы и переписка с брокерами теперь полностью переведены.", "uk": "• Нове: Рей, твій наставник, крок за кроком проведе через перший вантаж.\n• PRO: натисни «Чому це сталося?» біля будь-якої проблеми — причина, що робить профі-диспетчер і правило США.\n• PRO-вантажі та листування з брокерами тепер повністю перекладені.", "pl": "• Nowość: Ray, twój mentor, krok po kroku przeprowadzi cię przez pierwszy ładunek.\n• PRO: stuknij „Dlaczego to się stało?” przy każdym problemie — przyczyna, co robi zawodowy dyspozytor i przepis USA.\n• Ładunki PRO i rozmowy z brokerami są teraz w pełni przetłumaczone.", "ro": "• Nou: Ray, mentorul tău, te ghidează pas cu pas la prima încărcătură.\n• PRO: apasă „De ce s-a întâmplat?” la orice problemă — cauza, ce face un dispecer profesionist și regula SUA.\n• Încărcăturile PRO și conversațiile cu brokerii sunt acum traduse complet.", "es-ES": "• Nuevo: Ray, tu mentor, te guía paso a paso en tu primera carga.\n• PRO: toca “¿Por qué pasó esto?” en cualquier problema — ve por qué pasó, qué hace un dispatcher profesional y la regla de EE. UU.\n• Las cargas PRO y los chats con brokers ya están traducidos."}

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


build = None
for i in range(70):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    states = [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]]
    print("builds:", states, flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= MIN_BUILD]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    time.sleep(60)
if not build: print("No processed 1.4.3 build >=", MIN_BUILD); raise SystemExit(1)
bid = build["id"]; print("build", build["attributes"]["version"], bid, flush=True)
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 10})["data"]
for v in vs: print("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
ed = [v for v in vs if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED")]
if any(v["attributes"]["appStoreState"] in ("WAITING_FOR_REVIEW", "IN_REVIEW") for v in vs):
    print("Another version is already waiting/in review - nothing changed."); raise SystemExit(2)
if ed:
    vid = ed[0]["id"]
    if ed[0]["attributes"]["versionString"] != NEW_V:
        call("PATCH", f"/v1/appStoreVersions/{vid}", {"data": {"type": "appStoreVersions", "id": vid, "attributes": {"versionString": NEW_V}}})
    print("using editable version", vid)
else:
    v = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": NEW_V, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
    vid = v["data"]["id"]; print("version 1.4.3 created", vid)
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    l = loc["attributes"]["locale"]
    txt = FIXES.get(l) or FIXES.get({"es": "es-MX", "pt": "pt-BR"}.get(l.split("-")[0], l.split("-")[0]), FIXES["en"])
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": txt}}})
    print("whatsNew", l, flush=True)
submit(vid)
print("final:", version_state(vid))
