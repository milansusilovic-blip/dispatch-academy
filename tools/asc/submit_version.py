"""Create App Store version VERSION for Dispatch Academy, attach the newest processed build of that version,
set What's New, and submit it for App Review (released automatically after approval)."""
import os, time, sys
import jwt, requests

APP_ID = "6841949359"
VERSION = os.environ.get("VERSION", "1.4.1")
KEY_ID = os.environ["ASC_KEY_ID"]; ISS = os.environ["ASC_ISSUER_ID"]
PEM = open(os.environ["KEY_PATH"]).read()
API = "https://api.appstoreconnect.apple.com"

NEW = {
 "en": "• Choose your language right from the main menu — 9 languages, now with Uzbek and Mexican Spanish. English stays on top, your language is shown under it.\n• New: keep dispatching for $3.99 one-time, offered after a good load.\n• No more pop-up when you open the game.\n• Fixes and improvements.",
 "es-MX": "• Elige tu idioma desde el menú principal — 9 idiomas, ahora con uzbeko y español de México. El inglés queda arriba y tu idioma aparece debajo.\n• Nuevo: sigue despachando por $3.99 en un solo pago, ofrecido después de una buena carga.\n• Ya no aparece una ventana al abrir el juego.\n• Correcciones y mejoras.",
 "es-ES": "• Elige tu idioma desde el menú principal — 9 idiomas, ahora con uzbeko y español de México. El inglés queda arriba y tu idioma aparece debajo.\n• Nuevo: sigue despachando por 3,99 $ en un solo pago, ofrecido después de una buena carga.\n• Ya no aparece una ventana al abrir el juego.\n• Correcciones y mejoras.",
 "pt-BR": "• Escolha seu idioma no menu principal — 9 idiomas, agora com uzbeque e espanhol do México. O inglês fica em cima e seu idioma aparece embaixo.\n• Novo: continue despachando por US$ 3,99 em pagamento único, oferecido após uma boa carga.\n• Não aparece mais uma janela ao abrir o jogo.\n• Correções e melhorias.",
 "ru": "• Выбирайте язык прямо в главном меню — 9 языков, теперь с узбекским и мексиканским испанским. Английский остаётся сверху, ваш язык — под ним.\n• Новое: продолжайте работать диспетчером за $3.99 разово — предложение после хорошего груза.\n• Больше нет всплывающего окна при запуске игры.\n• Исправления и улучшения.",
 "uk": "• Обирайте мову просто в головному меню — 9 мов, тепер з узбецькою та мексиканською іспанською. Англійська залишається зверху, ваша мова — під нею.\n• Нове: продовжуйте працювати диспетчером за $3.99 одноразово — пропозиція після вдалого вантажу.\n• Більше немає спливаючого вікна під час запуску гри.\n• Виправлення та покращення.",
 "pl": "• Wybierz język prosto z menu głównego — 9 języków, teraz z uzbeckim i meksykańskim hiszpańskim. Angielski zostaje na górze, Twój język jest pod nim.\n• Nowość: dalej dispatchuj za 3,99 USD jednorazowo — oferta po dobrym ładunku.\n• Koniec z wyskakującym oknem przy uruchamianiu gry.\n• Poprawki i ulepszenia.",
 "ro": "• Alege limba direct din meniul principal — 9 limbi, acum cu uzbecă și spaniolă din Mexic. Engleza rămâne sus, limba ta apare dedesubt.\n• Nou: continuă ca dispecer pentru 3,99 $, plată unică, oferită după o încărcătură bună.\n• Nu mai apare nicio fereastră la deschiderea jocului.\n• Remedieri și îmbunătățiri.",
}
def whats_new(loc):
    if loc in NEW: return NEW[loc]
    b = loc.split("-")[0]
    if b == "es": return NEW["es-MX"]
    if b == "pt": return NEW["pt-BR"]
    return NEW.get(b, NEW["en"])

def tok():
    now = int(time.time())
    return jwt.encode({"iss": ISS, "iat": now, "exp": now + 1100, "aud": "appstoreconnect-v1"}, PEM,
                      algorithm="ES256", headers={"kid": KEY_ID, "typ": "JWT"})

def call(method, path, body=None, params=None, ok=(200, 201, 204)):
    url = path if path.startswith("http") else API + path
    for attempt in range(5):
        r = requests.request(method, url, json=body, params=params,
                             headers={"Authorization": "Bearer " + tok(), "Content-Type": "application/json"})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(5 * (attempt + 1)); continue
        break
    if r.status_code not in ok:
        print("ERR", method, path, r.status_code, r.text[:1500]); raise SystemExit(1)
    return r.json() if r.text else {}

# 1. wait for the processed build of VERSION
build = None
for i in range(60):
    d = call("GET", "/v1/builds", params={"filter[app]": APP_ID, "filter[preReleaseVersion.version]": VERSION,
                                          "sort": "-uploadedDate", "limit": 5})
    states = [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in d["data"]]
    print("builds:", states, flush=True)
    valid = [b for b in d["data"] if b["attributes"]["processingState"] == "VALID"]
    if valid: build = valid[0]; break
    time.sleep(60)
if not build: print("No processed build yet"); raise SystemExit(1)
bid = build["id"]; print("build", build["attributes"]["version"], bid)
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH", f"/v1/builds/{bid}", {"data": {"type": "builds", "id": bid, "attributes": {"usesNonExemptEncryption": False}}})
    print("export compliance: no non-exempt encryption")

# 2. find or create the App Store version
vs = call("GET", f"/v1/apps/{APP_ID}/appStoreVersions", params={"filter[versionString]": VERSION, "filter[platform]": "IOS"})["data"]
if vs:
    vid = vs[0]["id"]; print("version exists", vid, vs[0]["attributes"]["appStoreState"])
else:
    v = call("POST", "/v1/appStoreVersions", {"data": {"type": "appStoreVersions",
          "attributes": {"platform": "IOS", "versionString": VERSION, "releaseType": "AFTER_APPROVAL"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
    vid = v["data"]["id"]; print("version created", vid)
call("PATCH", f"/v1/appStoreVersions/{vid}/relationships/build", {"data": {"type": "builds", "id": bid}})
print("build attached")

# 3. What's New for every store language
for loc in call("GET", f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations", params={"limit": 50})["data"]:
    l = loc["attributes"]["locale"]
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations",
          "id": loc["id"], "attributes": {"whatsNew": whats_new(l)}}})
    print("whats new:", l)

# 4. submit for review
if os.environ.get("SUBMIT", "1") != "1": print("not submitting (SUBMIT=0)"); raise SystemExit(0)
rs = call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
          "relationships": {"app": {"data": {"type": "apps", "id": APP_ID}}}}})
rid = rs["data"]["id"]
call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
          "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": rid}},
          "appStoreVersion": {"data": {"type": "appStoreVersions", "id": vid}}}}})
r = call("PATCH", f"/v1/reviewSubmissions/{rid}", {"data": {"type": "reviewSubmissions", "id": rid, "attributes": {"submitted": True}}})
print("SUBMITTED for review:", r["data"]["attributes"].get("state"))
