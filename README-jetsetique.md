# Jetsetique (branch js-main)

- `game/index.html` + `game/img/` – the game (same file as the web test version).
- `prepare-www.sh` – copies the game into `www/` and switches Google Fonts to bundled fonts (fontlist.txt).
- Android: push to `js-main` -> workflow "Jetsetique - Build Android" -> unsigned AAB on branch `builds-js` (sign with the Jetsetique upload key).
- iOS: Actions -> "Jetsetique - Build iOS (TestFlight)" -> Run workflow (after the app exists in App Store Connect).
- Store screenshots: workflow "Jetsetique - Store screenshots" -> branch `builds-js-screens`.
- Store texts and the 15 in-app purchases: `store/LISTING.md`. Privacy policy: `docs/PRIVACY.md`.
