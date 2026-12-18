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

APP_ID = "6841949359"; NEW_V = "1.4.9"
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
SUB = "Truck Dispatcher Training Sim"
KW = "freight,broker,load,board,cdl,logistics,trucker,semi,driver,owner,operator,eld,hos,fmcsa,career,job"
WN = {
 "en": "• Unlock any trailer on its own: Reefer, Flatbed, Step Deck, Box Truck 26′ and 22′, Sprinter, Hotshot, Power Only. Your truck on the map changes too.\n• Share your first delivered load to Instagram.\n• Cleaner screen: more map, My Life and Offers moved under your earnings.\n• All new texts in 27 languages.\nTraining game: game money only.",
 "es": "• Desbloquea cada remolque por separado: Reefer, Flatbed, Step Deck, Box Truck 26′ y 22′, Sprinter, Hotshot, Power Only. Tu camión en el mapa también cambia.\n• Comparte tu primera carga entregada en Instagram.\n• Pantalla más limpia: más mapa; Mi vida y Ofertas bajo tus ganancias.\n• Textos nuevos en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
 "pt": "• Desbloqueie cada reboque separadamente: Reefer, Flatbed, Step Deck, Box Truck 26′ e 22′, Sprinter, Hotshot, Power Only. Seu caminhão no mapa também muda.\n• Compartilhe sua primeira carga entregue no Instagram.\n• Tela mais limpa: mais mapa; Minha vida e Ofertas sob seus ganhos.\n• Textos novos em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
 "ru": "• Открывайте каждый прицеп отдельно: Reefer, Flatbed, Step Deck, Box Truck 26′ и 22′, Sprinter, Hotshot, Power Only. Грузовик на карте тоже меняется.\n• Поделитесь первым доставленным грузом в Instagram.\n• Чище экран: больше карты, «Моя жизнь» и «Предложения» под заработком.\n• Новые тексты на 27 языках.\nУчебная игра: только игровые деньги.",
 "uk": "• Відкривайте кожен причіп окремо: Reefer, Flatbed, Step Deck, Box Truck 26′ і 22′, Sprinter, Hotshot, Power Only. Вантажівка на карті теж змінюється.\n• Поділіться першим доставленим вантажем в Instagram.\n• Чистіший екран: більше карти, «Моє життя» і «Пропозиції» під заробітком.\n• Нові тексти 27 мовами.\nНавчальна гра: лише ігрові гроші.",
 "pl": "• Odblokuj każdą naczepę osobno: Reefer, Flatbed, Step Deck, Box Truck 26′ i 22′, Sprinter, Hotshot, Power Only. Ciężarówka na mapie też się zmienia.\n• Udostępnij pierwszy dostarczony ładunek na Instagramie.\n• Czystszy ekran: więcej mapy, Moje życie i Oferty pod zarobkami.\n• Nowe teksty w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
 "ro": "• Deblochează fiecare remorcă separat: Reefer, Flatbed, Step Deck, Box Truck 26′ și 22′, Sprinter, Hotshot, Power Only. Camionul de pe hartă se schimbă și el.\n• Distribuie prima cursă livrată pe Instagram.\n• Ecran mai curat: mai multă hartă, Viața mea și Oferte sub câștiguri.\n• Texte noi în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
 "de": "• Schalte jeden Auflieger einzeln frei: Reefer, Flatbed, Step Deck, Box Truck 26′ und 22′, Sprinter, Hotshot, Power Only. Dein Truck auf der Karte ändert sich mit.\n• Teile deine erste ausgelieferte Ladung auf Instagram.\n• Aufgeräumter Bildschirm: mehr Karte, Mein Leben und Angebote unter deinem Verdienst.\n• Neue Texte in 27 Sprachen.\nLernspiel: nur Spielgeld.",
 "fr": "• Débloque chaque remorque séparément : Reefer, Flatbed, Step Deck, Box Truck 26′ et 22′, Sprinter, Hotshot, Power Only. Ton camion sur la carte change aussi.\n• Partage ton premier chargement livré sur Instagram.\n• Écran plus clair : plus de carte, Ma vie et Offres sous tes gains.\n• Nouveaux textes en 27 langues.\nJeu d'entraînement : argent du jeu uniquement.",
 "it": "• Sblocca ogni rimorchio separatamente: Reefer, Flatbed, Step Deck, Box Truck 26′ e 22′, Sprinter, Hotshot, Power Only. Anche il camion sulla mappa cambia.\n• Condividi il tuo primo carico consegnato su Instagram.\n• Schermo più pulito: più mappa, La mia vita e Offerte sotto i guadagni.\n• Nuovi testi in 27 lingue.\nGioco di allenamento: solo denaro di gioco.",
 "tr": "• Her dorseyi ayrı aç: Reefer, Flatbed, Step Deck, Box Truck 26′ ve 22′, Sprinter, Hotshot, Power Only. Haritadaki kamyonun da değişir.\n• Teslim ettiğin ilk yükü Instagram'da paylaş.\n• Daha sade ekran: daha çok harita, Hayatım ve Teklifler kazancının altında.\n• 27 dilde yeni metinler.\nEğitim oyunu: yalnızca oyun parası.",
 "ja": "• トレーラーを1台ずつ解放：Reefer、Flatbed、Step Deck、Box Truck 26′と22′、Sprinter、Hotshot、Power Only。マップ上のトラックも変わります。\n• 最初に配達した荷物をInstagramでシェア。\n• すっきりした画面：マップが広く、マイライフとオファーは収入の下に。\n• 27言語に新テキスト。\n練習ゲーム：ゲーム内通貨のみ。",
 "ko": "• 트레일러를 하나씩 잠금 해제: Reefer, Flatbed, Step Deck, Box Truck 26′ 및 22′, Sprinter, Hotshot, Power Only. 지도 위 트럭도 바뀝니다.\n• 첫 배송 완료 화물을 Instagram에 공유하세요.\n• 더 깔끔한 화면: 지도가 넓어지고 마이 라이프와 제안은 수입 아래로.\n• 27개 언어로 새 텍스트.\n연습 게임: 게임 머니 전용.",
 "zh": "• 可单独解锁每种挂车：Reefer、Flatbed、Step Deck、Box Truck 26′和22′、Sprinter、Hotshot、Power Only。地图上的卡车也会变化。\n• 在Instagram分享你的第一单送达。\n• 更清爽的界面：地图更大，我的生活和优惠移到收入下方。\n• 27种语言的新文本。\n练习游戏：仅限游戏币。",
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

# ---------- 2. build ----------
build = None
for i in range(100):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": NEW_V,
                                          "sort": "-uploadedDate", "limit": 10})
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = max(valid, key=lambda b: int(b["attributes"]["version"])); break
    print("waiting for build", [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]], flush=True)
    time.sleep(60)
if not build: log("No processed 1.4.9 build yet"); save(); raise SystemExit(1)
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
ADD = ("\n\n1.4.9 - new in-app purchases da_eq_r, da_eq_f, da_eq_sd, da_eq_b26, da_eq_b22, da_eq_spr, da_eq_hs, da_eq_po ($1.99 each). Main screen > Equipment cards (or Shop > Trailers tab) > tap a trailer > Unlock. Also: My Life and Offers are now tiles under the earnings on the main screen. All game-money training content.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.4.9 - new in-app purchases" not in old:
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
