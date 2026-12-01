# Dispatch Academy – plan objave na Google Play

**Vlasnik i izdavač:** Milan Šušilović (lični Google Play nalog, milan.susilovic@gmail.com)
**Oznaka aplikacije:** `com.milansusilovic.dispatchacademy` (posle prve objave ne može da se menja)
**Naplata:** besplatno preuzimanje · 1 besplatna tura + besplatan kviz država + besplatan Dispatcher Cheat Sheet · „Full Access" jednokratno $9.99 (proizvod `full_access`)

---

## Ko šta radi kad sedneš za kompjuter

| # | Korak | Ko | Napomena |
|---|---|---|---|
| 1 | Prazan GitHub repozitorijum `dispatch-academy` (Public) | Claude u tvom pregledaču | ti si već prijavljen na GitHub |
| 2 | Odobriš Claude-u pristup repozitorijumu | **Ti** – jedan klik na odobrenje | da bi Claude postavio projekat |
| 3 | GitHub gradi aplikaciju, Claude je potpisuje tvojim ključem | Claude | ~10 minuta |
| 4 | Payments profile (za naplatu) | **Ti** unosiš lične podatke i račun u banci | Claude ne sme da kuca bankovne podatke |
| 5 | „Create app" u Play Console-u | Claude | |
| 6 | Store listing: opisi, ikonica, slike | Claude | sve je spremno u `store/` |
| 7 | App content: privatnost, rejting, publika, data safety | Claude | odgovori su u `store/LISTING.md` |
| 8 | Upload .aab na **Closed testing** | Claude | |
| 9 | In-app proizvod `full_access` – $9.99 | Claude | moguće tek kad je .aab gore i payments profile gotov |
| 10 | Lista testera (12+ Gmail adresa) | **Ti** daješ adrese | |
| 11 | Pošalješ testerima link, test traje **14 dana** | Ti | posle toga: zahtev za produkciju |

## Šta treba da pripremiš

1. Da budeš prijavljen u Chrome-u na **GitHub** (`milansusilovic-blip`) i na **Play Console** (milan.susilovic@gmail.com).
2. Zip **dispatch-academy-KLJUC** sačuvan na računaru (Claude ga ima, ali neka bude i kod tebe).
3. Za payments profile: adresa stanovanja, broj telefona i podaci tekućeg računa (unosiš ti).
4. Što više Gmail adresa testera, najmanje 12, sa Android telefonima. Najbolje ljudi koji uče ili rade dispečerski posao.

## Ključ za potpisivanje

`dispatch-academy-upload.jks` i lozinka u `KEYSTORE-PODACI.txt`. **Ne gubi ga** – bez njega nema novih verzija. Ne stavlja se na GitHub.

## Testiranje kupovine bez plaćanja

Play Console → Setup → **License testing**: dodaj svoj Gmail. Tada kupovina „Full Access" na tvom telefonu ide besplatno, samo za test.
