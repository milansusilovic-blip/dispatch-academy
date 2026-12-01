# Dispatch Academy – uputstvo za objavu na Google Play

**Vlasnik i izdavač:** Milan Šušilović (lični Google Play nalog)
**Kontakt:** milan.susilovic@gmail.com
**Oznaka aplikacije (package name):** `com.milansusilovic.dispatchacademy`
Oznaka se posle prve objave više ne može menjati.

Ovo je gotov Android projekat, isti postupak kao za Lili's Lemonade. Aplikaciju (.aab fajl za Play Store) gradi GitHub besplatno, u oblaku. Na računar ne moraš ništa da instaliraš.

---

## Pregled celog puta

| # | Korak | Ko radi | Status |
|---|---|---|---|
| 1 | Prazan GitHub repozitorijum `dispatch-academy` | Ti (1 minut) | čeka |
| 2 | Postavljanje projekta na GitHub | Claude | posle koraka 1 |
| 3 | GitHub gradi aplikaciju, Claude je potpisuje tvojim ključem | Claude | automatski |
| 4 | Kreiranje aplikacije u Play Console-u | Ti (+ Claude pomaže) | |
| 5 | Zatvoreni test: **12 testera, 14 dana** | Ti | 14+ dana |
| 6 | Zahtev za produkciju, pa javna objava | Ti | Google pregleda oko 7 dana |

---

## Korak 1 – Prazan repozitorijum na GitHub-u

1. Otvori https://github.com/new (prijavljen kao `milansusilovic-blip`).
2. Repository name: `dispatch-academy`
3. Izaberi **Public**. Ništa drugo ne čekiraj (bez README-a).
4. Klikni **Create repository** i javi Claude-u da je gotovo.

---

## Ključ za potpisivanje

U zip-u **dispatch-academy-KLJUC** su:
- `dispatch-academy-upload.jks`, tvoj ključ
- `KEYSTORE-PODACI.txt`, njegova lozinka

Ključ se **ne nalazi na GitHub-u**. Za svaku novu verziju igre pošalji Claude-u ovaj zip da potpiše novi .aab. Sačuvaj ga na dva mesta, na primer na USB i u Google Drive.

---

## Korak 4 – Aplikacija u Play Console-u

**Home → Create app**:
- App name: `Dispatch Academy`
- Default language: **English (United States) – en-US**
- App or game: **App** (kategorija **Education**)
- Free or paid: **Free**

**App content:** odgovori kako piše u `store/LISTING.md` (nema reklama, ne skupljamo podatke, publika 18+).

**Store listing:** prekopiraj opise iz `store/LISTING.md`, ikonica `store/icon-512.png`, feature graphic `store/feature-graphic-1024x500.png`, svih 6 slika iz `store/screenshots/`.

**Privacy policy:** `https://github.com/milansusilovic-blip/dispatch-academy/blob/main/docs/PRIVACY.md`

---

## Korak 5 – Zatvoreni test (12 testera, 14 dana)

Kod ličnog naloga ovo je obavezno pre javne objave. Za ovu aplikaciju testeri su lako dostupni: ljudi koji uče ili rade dispečerski posao. Skupi 15–20 Gmail adresa (Android telefon je obavezan), dodaj ih u **Testing → Closed testing**, pošalji im link i neka igra ostane instalirana 14 dana.
