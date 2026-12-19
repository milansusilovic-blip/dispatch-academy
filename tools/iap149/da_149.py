"""Dispatch Academy 1.4.9 (8 trailer purchases) — Canada & Mexico PRO, owner-operators, your US company, dedicated deal.
1) Creates the new in-app purchases (name, price, availability, review screenshot, en-US text).
2) Waits for the processed 1.4.8 build.
3) If the previous version is still WAITING_FOR_REVIEW: cancels it and renames the version to 1.4.8 (1.4.8 contains 1.4.5).
   If a version is IN_REVIEW: stops and changes nothing. Otherwise creates 1.4.8.
4) Attaches the build, sets What's New, sends the new in-app purchases and the version to review.
Writes a short report to status.txt.
"""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.5.0"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def save():
    open("status.txt", "w").write("\n".join(OUT) + "\n")

GEN = ("Open the 'Equipment' section on the main screen (scroll down under 'Pick a load'), or Shop (yellow button, bottom-left) > Trailers tab. "
       "Tap the {n} card, then 'Unlock $1.99'. The truck icon on the map changes to the new trailer and the load board shows {n} loads. "
       "All 8 trailers are also included in the already approved PRO purchase. Training game, game money only.")
T = [("r","Reefer 53'","Reefer 53′","Refrigerated loads: food, produce, frozen"),
     ("f","Flatbed 48'","Flatbed 48′","Open deck: lumber, steel, building materials"),
     ("sd","Step Deck","Step Deck","Tall machinery and equipment loads"),
     ("b26","Box Truck 26'","Box Truck 26′","Local and regional box truck loads"),
     ("b22","Box Truck 22'","Box Truck 22′","Smaller box truck loads, non-CDL"),
     ("spr","Sprinter Van","Sprinter / Cargo Van","Expedited cargo van loads"),
     ("hs","Hotshot","Hotshot","Pickup with gooseneck trailer loads"),
     ("po","Power Only","Power Only","Pull pre-loaded trailers")]
P = [("da_eq_"+k, "Trailer "+ref, name, desc, "1.99", "NON_CONSUMABLE") for k,ref,name,desc in T]
NOTES = {"da_eq_"+k: GEN.format(n=name) for k,ref,name,desc in T}
P.append(("da_pack","Expansion Pack","Expansion Pack","Canada + Mexico + Your US Company","19.99","NON_CONSUMABLE"))
NOTES["da_pack"] = ("Open Offers (purple tile under the earnings on the main screen) - the first card 'Expansion pack', or it appears right after buying PRO. "
  "It unlocks the same three items that are also sold separately and already approved: da_ca (Canada), da_mx (Mexico) and da_co (Your US Company). Shown only to players who own none of them. Game money only.")
MIN_BUILD = 0
SUB = "Truck Dispatcher Training Sim"
KW = "freight,broker,load,board,cdl,logistics,trucker,semi,driver,owner,operator,eld,hos,fmcsa,career,job"
WN = {
 "en": "• Expansion pack: Canada + Mexico + your US company in one purchase.\n• Locked trailers now show their better-paying loads right in the load board.\n• Small fixes and all new texts in 27 languages.\nTraining game: game money only.",
 "es": "• Paquete de expansión: Canadá + México + tu empresa en EE. UU. en una sola compra.\n• Los remolques bloqueados ahora muestran sus cargas mejor pagadas en el tablero.\n• Pequeñas mejoras y textos nuevos en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
 "pt": "• Pacote de expansão: Canadá + México + sua empresa nos EUA numa só compra.\n• Reboques bloqueados agora mostram cargas mais bem pagas no quadro de cargas.\n• Pequenas melhorias e textos novos em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
 "ru": "• Пакет расширения: Канада + Мексика + твоя компания в США одной покупкой.\n• Закрытые прицепы теперь показывают более выгодные грузы прямо на бирже.\n• Мелкие улучшения и новые тексты на 27 языках.\nУчебная игра: только игровые деньги.",
 "uk": "• Пакет розширення: Канада + Мексика + твоя компанія в США однією покупкою.\n• Закриті причепи тепер показують вигідніші вантажі прямо на біржі.\n• Дрібні покращення і нові тексти 27 мовами.\nНавчальна гра: лише ігрові гроші.",
 "pl": "• Pakiet rozszerzeń: Kanada + Meksyk + Twoja firma w USA w jednym zakupie.\n• Zablokowane naczepy pokazują teraz lepiej płatne ładunki na giełdzie.\n• Drobne poprawki i nowe teksty w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
 "ro": "• Pachet de extindere: Canada + Mexic + compania ta din SUA într-o singură achiziție.\n• Remorcile blocate arată acum cursele mai bine plătite direct în bursa de mărfuri.\n• Mici îmbunătățiri și texte noi în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
 "de": "• Erweiterungspaket: Kanada + Mexiko + deine US-Firma in einem Kauf.\n• Gesperrte Auflieger zeigen jetzt besser bezahlte Ladungen direkt in der Frachtbörse.\n• Kleine Verbesserungen und neue Texte in 27 Sprachen.\nLernspiel: nur Spielgeld.",
 "fr": "• Pack d'extension : Canada + Mexique + ta société aux États-Unis en un seul achat.\n• Les remorques verrouillées montrent leurs chargements mieux payés dans la bourse de fret.\n• Petites améliorations et nouveaux textes en 27 langues.\nJeu d'entraînement : argent du jeu uniquement.",
 "it": "• Pacchetto espansione: Canada + Messico + la tua azienda negli USA in un solo acquisto.\n• I rimorchi bloccati ora mostrano i carichi pagati meglio nella borsa carichi.\n• Piccoli miglioramenti e nuovi testi in 27 lingue.\nGioco di allenamento: solo denaro di gioco.",
 "tr": "• Genişleme paketi: Kanada + Meksika + ABD'deki şirketin tek satın almada.\n• Kilitli dorseler artık daha iyi ödeyen yükleri yük panosunda gösteriyor.\n• Küçük iyileştirmeler ve 27 dilde yeni metinler.\nEğitim oyunu: yalnızca oyun parası.",
 "ja": "• 拡張パック：カナダ + メキシコ + あなたの米国会社をまとめて購入。\n• ロック中のトレーラーの高収入の荷物がロードボードに表示されます。\n• 細かな改善と27言語の新テキスト。\n練習ゲーム：ゲーム内通貨のみ。",
 "ko": "• 확장 팩: 캐나다 + 멕시코 + 미국 내 내 회사를 한 번에 구매.\n• 잠긴 트레일러의 더 높은 운임 화물이 로드 보드에 바로 표시됩니다.\n• 작은 개선과 27개 언어의 새 텍스트.\n연습 게임: 게임 머니 전용.",
 "zh": "• 扩展包：加拿大 + 墨西哥 + 你的美国公司，一次购买。\n• 未解锁的挂车现在会在货源板上显示报酬更高的货物。\n• 小改进，27种语言的新文本。\n练习游戏：仅限游戏币。",
}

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
        log("ERR", method, path.split("?")[0][-60:], r.status_code, r.text[:600])
        if fatal: save(); raise SystemExit(1)
        return None
    return r.json() if r.text else {}

def get_all(path, params):
    out = []; d = call("GET", path, params=params); out += d["data"]
    while d.get("links", {}).get("next"):
        d = call("GET", d["links"]["next"]); out += d["data"]
    return out

# ---------- 1. in-app purchases ----------
existing = {i["attributes"]["productId"]: i["id"] for i in get_all(f"/v1/apps/{APP_ID}/inAppPurchasesV2", {"limit": 200})}
territories = [t["id"] for t in get_all("/v1/territories", {"limit": 200})]
NEW = []
for pid, ref, name, desc, price, kind in P:
    if pid in existing:
        iid = existing[pid]; log("iap exists", pid)
    else:
        d = call("POST", "/v2/inAppPurchases", {"data": {"type": "inAppPurchases",
            "attributes": {"name": ref, "productId": pid, "inAppPurchaseType": kind,
                           "reviewNote": NOTES[pid], "familySharable": False},
            "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
        iid = d["data"]["id"]; log("iap created", pid)
    NEW.append(iid)
    locs = call("GET", f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]
    if not any(l["attributes"]["locale"] == "en-US" for l in locs):
        call("POST", "/v1/inAppPurchaseLocalizations", {"data": {"type": "inAppPurchaseLocalizations",
            "attributes": {"locale": "en-US", "name": name, "description": desc},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
    sched = call("GET", f"/v2/inAppPurchases/{iid}/iapPriceSchedule", ok=(200, 404), fatal=False)
    has_price = False
    if sched and sched.get("data"):
        mp = call("GET", f"/v1/inAppPurchasePriceSchedules/{sched['data']['id']}/manualPrices", ok=(200, 404), fatal=False)
        has_price = bool(mp and mp.get("data"))
    if not has_price:
        pts = get_all(f"/v2/inAppPurchases/{iid}/pricePoints", {"filter[territory]": "USA", "limit": 200})
        pp = [p for p in pts if p["attributes"]["customerPrice"] in (price, price + "0")]
        if not pp: log("no price point", pid, price); save(); raise SystemExit(1)
        call("POST", "/v1/inAppPurchasePriceSchedules", {"data": {"type": "inAppPurchasePriceSchedules",
            "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                              "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                              "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${p0}"}]}}},
            "included": [{"type": "inAppPurchasePrices", "id": "${p0}", "attributes": {"startDate": None},
                          "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": pp[0]["id"]}},
                                            "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}]})
    call("POST", "/v1/inAppPurchaseAvailabilities", {"data": {"type": "inAppPurchaseAvailabilities",
        "attributes": {"availableInNewTerritories": True},
        "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iid}},
                          "availableTerritories": {"data": [{"type": "territories", "id": t} for t in territories]}}}},
         ok=(200, 201, 409), fatal=False)
    rs = call("GET", f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot", ok=(200, 404), fatal=False)
    if not (rs and rs.get("data")):
        shot = open(os.path.join(HERE, "shots", pid + ".png"), "rb").read()
        d = call("POST", "/v1/inAppPurchaseAppStoreReviewScreenshots", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "attributes": {"fileName": pid + ".png", "fileSize": len(shot)},
            "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}})
        sid = d["data"]["id"]
        for op in d["data"]["attributes"]["uploadOperations"]:
            requests.request(op["method"], op["url"], data=shot[op["offset"]:op["offset"] + op["length"]],
                             headers={h["name"]: h["value"] for h in op["requestHeaders"]}).raise_for_status()
        call("PATCH", f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}", {"data": {"type": "inAppPurchaseAppStoreReviewScreenshots",
            "id": sid, "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(shot).hexdigest()}}})
    log("  ready", pid, price, kind)
save()

# ---------- 1b. PRO holiday price: $6.99 from Dec 23 to Dec 31, $9.99 again from Jan 1 ----------
PROID = existing.get("full_access")
if PROID:
    pts = get_all(f"/v2/inAppPurchases/{PROID}/pricePoints", {"filter[territory]": "USA", "limit": 200})
    pick = lambda v: [x for x in pts if x["attributes"]["customerPrice"] in (v, v + "0")][0]["id"]
    p999, p699 = pick("9.99"), pick("6.99")
    man = [("${a}", p999, None, "2026-12-23"), ("${b}", p699, "2026-12-23", "2027-01-01"), ("${c}", p999, "2027-01-01", None)]
    r = call("POST", "/v1/inAppPurchasePriceSchedules", {"data": {"type": "inAppPurchasePriceSchedules",
        "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": PROID}},
                          "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                          "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": m[0]} for m in man]}}},
        "included": [{"type": "inAppPurchasePrices", "id": m[0], "attributes": {"startDate": m[2], "endDate": m[3]},
                      "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": m[1]}},
                                        "inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": PROID}}}} for m in man]}, fatal=False)
    log("PRO holiday price schedule", "OK" if r else "FAILED")
else:
    log("PRO product full_access not found - holiday price not set")
save()

# ---------- 2. build ----------
build = None
for i in range(100):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID" and int(b["attributes"]["version"]) >= MIN_BUILD]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    print("waiting for build", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    time.sleep(60)
if not build: log("No processed 1.5.0 build yet"); save(); raise SystemExit(1)
bid = build["id"]; log("build", build["attributes"]["version"])
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})

# ---------- 3. version ----------
def vstate(vid):
    a = call("GET", f"/v1/appStoreVersions/{vid}")["data"]["attributes"]; return a.get("appStoreState")
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"limit": 10})["data"]
for v in vs: log("version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
if any(v["attributes"]["appStoreState"] == "IN_REVIEW" for v in vs):
    log("A version is IN REVIEW right now - nothing submitted. Run again after Apple finishes."); save(); raise SystemExit(2)
waiting = [v for v in vs if v["attributes"]["appStoreState"] == "WAITING_FOR_REVIEW"]
editable = [v for v in vs if v["attributes"]["appStoreState"] in ("PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED")]
if waiting:
    vid = waiting[0]["id"]; old_v = waiting[0]["attributes"]["versionString"]
    old_build = call("GET", f"/v1/appStoreVersions/{vid}/build")["data"]["id"]
    for s in call("GET", "/v1/reviewSubmissions", params={"filter[app]": APP_ID, "filter[platform]": "IOS",
                                                         "filter[state]": "WAITING_FOR_REVIEW", "limit": 10})["data"]:
        call("PATCH", f"/v1/reviewSubmissions/{s['id']}", {"data": {"type": "reviewSubmissions", "id": s["id"], "attributes": {"canceled": True}}})
    for i in range(40):
        if vstate(vid) in ("DEVELOPER_REJECTED", "PREPARE_FOR_SUBMISSION"): break
        time.sleep(20)
    log("canceled waiting", old_v, "-> becomes", NEW_V)
elif editable:
    vid = editable[0]["id"]
else:
    vid = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": NEW_V, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})["data"]["id"]
    log("version created", NEW_V)
call("PATCH", f"/v1/appStoreVersions/{vid}", {"data": {"type": "appStoreVersions", "id": vid, "attributes": {"versionString": NEW_V}}}, fatal=False)
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    l = loc["attributes"]["locale"]; txt = WN.get(l.split("-")[0], WN["en"])
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": txt}}}, fatal=False)
rd = call("GET", f"/v1/appStoreVersions/{vid}/appStoreReviewDetail", ok=(200, 404), fatal=False)
ADD = ("\n\n1.5.0 - new in-app purchase da_pack ($19.99): Offers > first card 'Expansion pack' (bundle of the approved da_ca + da_mx + da_co). The PRO price is temporarily $6.99 from Dec 23 to Dec 31 (holiday sale shown in the PRO offer with the end date)."
       "\n1.4.9 - new in-app purchases da_eq_r, da_eq_f, da_eq_sd, da_eq_b26, da_eq_b22, da_eq_spr, da_eq_hs, da_eq_po ($1.99 each). Main screen > Equipment cards (or Shop > Trailers tab) > tap a trailer > Unlock. Also: My Life and Offers are now tiles under the earnings on the main screen. All game-money training content.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "da_pack" not in old:
        call("PATCH", f"/v1/appStoreReviewDetails/{rd['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": rd["data"]["id"],
              "attributes": {"notes": (old + ADD)[-3990:]}}}, fatal=False)
    log("review notes updated")

# ---------- ASO ----------
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    if loc["attributes"]["locale"] == "en-US":
        call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
              "id": loc["id"], "attributes": {"keywords": KW}}}, fatal=False); log("keywords set")
for ai in call("GET", f"/v1/apps/{APP_ID}/appInfos")["data"]:
    if ai["attributes"].get("appStoreState") in ("READY_FOR_SALE",) or ai["attributes"].get("state") in ("READY_FOR_DISTRIBUTION",): continue
    for l in call("GET", f"/v1/appInfos/{ai['id']}/appInfoLocalizations", params={"limit": 50})["data"]:
        if l["attributes"]["locale"] == "en-US":
            call("PATCH", f"/v1/appInfoLocalizations/{l['id']}", {"data": {"type": "appInfoLocalizations", "id": l["id"],
                  "attributes": {"subtitle": SUB}}}, fatal=False); log("subtitle set on appInfo", ai["attributes"].get("state"))
save()

# ---------- 4. submit ----------
for iid in NEW:
    call("POST", "/v1/inAppPurchaseSubmissions", {"data": {"type": "inAppPurchaseSubmissions",
          "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iid}}}}}, ok=(200, 201, 409), fatal=False)
rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
rid = rs["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
log("SUBMITTED:", r["data"]["attributes"].get("state"), "· version state:", vstate(vid))
for iid in NEW:
    d = call("GET", f"/v2/inAppPurchases/{iid}", fatal=False)
    if d: log("iap", d["data"]["attributes"]["productId"], d["data"]["attributes"].get("state"))
save()
