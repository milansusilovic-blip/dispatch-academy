"""Dispatch Academy 1.4.8 — Canada & Mexico PRO, owner-operators, your US company, dedicated deal.
1) Creates the new in-app purchases (name, price, availability, review screenshot, en-US text).
2) Waits for the processed 1.4.8 build.
3) If the previous version is still WAITING_FOR_REVIEW: cancels it and renames the version to 1.4.8 (1.4.8 contains 1.4.5).
   If a version is IN_REVIEW: stops and changes nothing. Otherwise creates 1.4.8.
4) Attaches the build, sets What's New, sends the new in-app purchases and the version to review.
Writes a short report to status.txt.
"""
import os, time, hashlib, json
import jwt, requests

APP_ID = "6841949359"; NEW_V = "1.4.8"
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def save():
    open("status.txt", "w").write("\n".join(OUT) + "\n")

REVIEW_CODE = "R7QM2X"
NOTE = ("Shop (yellow button, bottom-left) > Top > 'Your Custom Version'. Fill the short form and tap 'Send request - free' "
        "(it opens Mail with the request to our studio; you may cancel the email). Then tap 'I have a code' and enter the review code "
        + REVIEW_CODE + ". The preview of the custom version appears; tap 'Unlock my version' to buy. Training game, game money only.")
NOTE_S = ("Team seat. First unlock a Custom Version (see da_custom note, review code " + REVIEW_CODE + "), then tap the company badge "
          "at the top-left > Team > 'Send the team code' (copies the code). Open Shop > 'I have a code', paste the team code, enter a name "
          "and tap 'Join the team'. Opens the team training course (lessons, practice, final test, certificate). Not an official license.")
P = [
 ("da_ca", "PRO Canada", "Cross-border: Canada", "33 Canadian cities, highways and border loads", "9.99", "NON_CONSUMABLE"),
 ("da_mx", "PRO Mexico", "Cross-border: Mexico", "28 Mexican cities, highways and border loads", "9.99", "NON_CONSUMABLE"),
 ("da_oo5", "5 Owner-operators", "5 Owner-operators", "5 trucks drive the map and pay your agency", "2.99", "NON_CONSUMABLE"),
 ("da_co", "Your US Company", "Your US Company", "5 trucks, your yard and your own USDOT", "9.99", "NON_CONSUMABLE"),
 ("da_ded", "Dedicated Deal", "Dedicated Deal", "Food shipper contract: 10 loads a week", "14.99", "NON_CONSUMABLE"),
]
NOTES = {
 "da_ca": "Purple 'Offers' button on the map (left side, under the 'My Life' button). Offers > 'Cross-border: Canada' > 'Unlock Canada' (or tap the Canada flag on the map). Adds Canadian cities, highways and cross-border loads to the load board. Training game, game money only.",
 "da_mx": "Purple 'Offers' button on the map (left side, under the 'My Life' button). Offers > 'Cross-border: Mexico' > 'Unlock Mexico' (or tap the Mexico flag on the map). Adds Mexican cities, highways and cross-border loads. Training game, game money only.",
 "da_oo5": "Requires the already approved 'Your Dispatch Agency' (da_agency): Shop (yellow button) > Agency tab > Your Dispatch Agency. Then Shop > Agency tab > '5 Owner-operators'. Five extra trucks drive on the map and pay the player's agency a game-money fee.",
 "da_co": "Purple 'Offers' button on the map (left side, under the 'My Life' button). Offers > 'Your US Company' > 'Open my company'. A 10-step educational walkthrough (LLC, EIN, bank, USDOT, MC, insurance...) then the company screen with yard, fleet, drivers and money tabs. Fictional company, game money only, not legal or tax advice.",
 "da_ded": "Purple 'Offers' button on the map (left side, under the 'My Life' button). Offers > 'Dedicated deal - Food shipper' > 'Sign the deal', then tap the contract to sign and 'Seal the deal'. Dedicated loads appear at the top of the load board; a weekly bar and contract timer show progress. Renewal is free. Fictional company, game money only.",
}
WN = {
 "en": "• PRO Canada and PRO Mexico: new cities, real highways and cross-border loads with border rules (eManifest, customs broker, no cabotage).\n• Your Dispatch Agency now drives on the map; add 5 Owner-operators.\n• Your US Company: 10 steps with Ray, your yard, fleet, drivers and money.\n• Dedicated deal: sign a contract with a food shipper, 10 loads a week, your trucks help.\n• New Offers button and Career tab. All new texts in 27 languages.\nTraining game: game money only.",
 "es": "• PRO Canadá y PRO México: ciudades nuevas, autopistas reales y cargas transfronterizas con reglas de frontera.\n• Tu agencia de despacho ahora se mueve en el mapa; añade 5 owner-operators.\n• Tu empresa en EE. UU.: 10 pasos con Ray, tu patio, flota, conductores y dinero.\n• Contrato dedicado con un cargador de alimentos: 10 cargas por semana.\n• Nuevo botón de Ofertas y pestaña Carrera. Textos nuevos en 27 idiomas.\nJuego de práctica: solo dinero del juego.",
 "pt": "• PRO Canadá e PRO México: novas cidades, rodovias reais e cargas internacionais com regras de fronteira.\n• Sua agência de despacho agora aparece no mapa; adicione 5 owner-operators.\n• Sua empresa nos EUA: 10 passos com Ray, pátio, frota, motoristas e dinheiro.\n• Contrato dedicado com um embarcador de alimentos: 10 cargas por semana.\n• Novo botão Ofertas e aba Carreira. Textos novos em 27 idiomas.\nJogo de treino: só dinheiro do jogo.",
 "ru": "• PRO Канада и PRO Мексика: новые города, настоящие трассы и международные грузы с правилами границы.\n• Ваше диспетчерское агентство теперь на карте; добавьте 5 owner-operators.\n• Ваша компания в США: 10 шагов с Ray, площадка, автопарк, водители и деньги.\n• Выделенный контракт с пищевым грузоотправителем: 10 грузов в неделю.\n• Новая кнопка «Предложения» и вкладка «Карьера». Новые тексты на 27 языках.\nУчебная игра: только игровые деньги.",
 "uk": "• PRO Канада і PRO Мексика: нові міста, справжні траси та міжнародні вантажі з правилами кордону.\n• Ваше диспетчерське агентство тепер на карті; додайте 5 owner-operators.\n• Ваша компанія в США: 10 кроків з Ray, майданчик, автопарк, водії та гроші.\n• Виділений контракт з харчовим вантажовідправником: 10 вантажів на тиждень.\n• Нова кнопка «Пропозиції» та вкладка «Кар'єра». Нові тексти 27 мовами.\nНавчальна гра: лише ігрові гроші.",
 "pl": "• PRO Kanada i PRO Meksyk: nowe miasta, prawdziwe autostrady i ładunki transgraniczne z zasadami granicy.\n• Twoja agencja spedycyjna jeździ teraz po mapie; dodaj 5 owner-operators.\n• Twoja firma w USA: 10 kroków z Rayem, plac, flota, kierowcy i pieniądze.\n• Kontrakt dedykowany z nadawcą żywności: 10 ładunków tygodniowo.\n• Nowy przycisk Oferty i karta Kariera. Nowe teksty w 27 językach.\nGra szkoleniowa: tylko pieniądze z gry.",
 "ro": "• PRO Canada și PRO Mexic: orașe noi, autostrăzi reale și curse transfrontaliere cu reguli de graniță.\n• Agenția ta de dispecerat apare acum pe hartă; adaugă 5 owner-operators.\n• Firma ta în SUA: 10 pași cu Ray, curte, flotă, șoferi și bani.\n• Contract dedicat cu un expeditor de alimente: 10 curse pe săptămână.\n• Buton nou Oferte și fila Carieră. Texte noi în 27 de limbi.\nJoc de antrenament: doar bani din joc.",
 "de": "• PRO Kanada und PRO Mexiko: neue Städte, echte Highways und grenzüberschreitende Ladungen mit Grenzregeln.\n• Deine Dispatch-Agentur fährt jetzt auf der Karte; füge 5 Owner-Operators hinzu.\n• Deine US-Firma: 10 Schritte mit Ray, Hof, Flotte, Fahrer und Geld.\n• Dedicated-Vertrag mit einem Lebensmittelversender: 10 Ladungen pro Woche.\n• Neuer Angebote-Button und Karriere-Tab. Neue Texte in 27 Sprachen.\nLernspiel: nur Spielgeld.",
 "fr": "• PRO Canada et PRO Mexique : nouvelles villes, vraies autoroutes et chargements transfrontaliers avec les règles de la frontière.\n• Ton agence de dispatch roule maintenant sur la carte ; ajoute 5 owner-operators.\n• Ta société aux USA : 10 étapes avec Ray, cour, flotte, chauffeurs et argent.\n• Contrat dédié avec un expéditeur alimentaire : 10 chargements par semaine.\n• Nouveau bouton Offres et onglet Carrière. Nouveaux textes en 27 langues.\nJeu d'entraînement : argent du jeu uniquement.",
 "it": "• PRO Canada e PRO Messico: nuove città, autostrade reali e carichi transfrontalieri con regole di confine.\n• La tua agenzia di dispatch ora si muove sulla mappa; aggiungi 5 owner-operators.\n• La tua azienda negli USA: 10 passi con Ray, piazzale, flotta, autisti e soldi.\n• Contratto dedicato con uno spedizioniere alimentare: 10 carichi a settimana.\n• Nuovo pulsante Offerte e scheda Carriera. Nuovi testi in 27 lingue.\nGioco di allenamento: solo denaro di gioco.",
 "tr": "• PRO Kanada ve PRO Meksika: yeni şehirler, gerçek otoyollar ve sınır kurallarıyla sınır ötesi yükler.\n• Dispeç ajansın artık haritada; 5 owner-operator ekle.\n• ABD şirketin: Ray ile 10 adım, sahan, filon, sürücülerin ve paran.\n• Bir gıda göndericisiyle özel sözleşme: haftada 10 yük.\n• Yeni Teklifler düğmesi ve Kariyer sekmesi. 27 dilde yeni metinler.\nEğitim oyunu: yalnızca oyun parası.",
 "ja": "• PROカナダとPROメキシコ：新しい都市、実際のハイウェイ、国境ルール付きの越境荷物。\n• 配車エージェンシーがマップ上を走ります。オーナーオペレーター5台を追加。\n• あなたの米国会社：Rayと10ステップ、ヤード、車両、ドライバー、お金。\n• 食品荷主との専属契約：週10件。\n• 新しいオファーボタンとキャリアタブ。27言語に新テキスト。\n練習ゲーム：ゲーム内通貨のみ。",
 "ko": "• PRO 캐나다와 PRO 멕시코: 새 도시, 실제 고속도로, 국경 규칙이 있는 국경 간 화물.\n• 배차 에이전시가 이제 지도 위를 달립니다; 오너 오퍼레이터 5명 추가.\n• 내 미국 회사: Ray와 10단계, 야드, 차량, 기사, 돈.\n• 식품 화주와 전속 계약: 주 10건.\n• 새 제안 버튼과 커리어 탭. 27개 언어로 새 텍스트.\n연습 게임: 게임 머니 전용.",
 "zh": "• PRO加拿大和PRO墨西哥：新城市、真实高速公路和带边境规则的跨境货物。\n• 你的调度代理公司现在在地图上运行；添加5名车主司机。\n• 你的美国公司：与Ray完成10步，场站、车队、司机和资金。\n• 与食品发货商签订专线合同：每周10单。\n• 新的优惠按钮和职业标签。27种语言的新文本。\n练习游戏：仅限游戏币。",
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
if not build: log("No processed 1.4.8 build yet"); save(); raise SystemExit(1)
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
ADD = ("\n\n1.4.8 - new in-app purchases da_ca, da_mx, da_oo5, da_co, da_ded (each has its own review note). Most are opened from the purple Offers button under My Life on the map. All are game-money training content.")
if rd and rd.get("data"):
    old = rd["data"]["attributes"].get("notes") or ""
    if "1.4.8 - new in-app purchases" not in old:
        call("PATCH", f"/v1/appStoreReviewDetails/{rd['data']['id']}", {"data": {"type": "appStoreReviewDetails", "id": rd["data"]["id"],
              "attributes": {"notes": (old + ADD)[-3990:]}}}, fatal=False)
    log("review notes updated")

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
