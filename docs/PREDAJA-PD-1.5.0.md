# Panonia Dropshipping 1.5.0 – spremno za predaju

Sve je na grani `pd-150`. Ništa nije poslato Apple-u ni Google-u. Čeka se da 1.4.0 prođe pregled.

## Šta je u 1.5.0
- Private Life (USA Pro): kuće, auti, brodovi, putovanja, kirija/kupovina/lizing sa mesečnim troškovima.
- Luxury Life $1.99 (pd_luxury_life): vila, penthaus, jahta, avion – kupuje se novcem iz igre.
- 3 slota za čuvanje (Pro), New game / Load game na naslovnom ekranu.
- USA mapa sa granicama i nazivima država, prazna prodaja više ne izgleda zamrznuto.
- Čestitke posle kupovine + 3 tapa za sve Pro zemlje (USA, Kina, UK, AU, Dubai, Švajcarska, Koreja, Japan, Brazil).
- Foto baneri u ponudama, Pro Coach saveti, zastave kao slike na uređajima bez emoji zastava.
- Nova igra: START GAME dugme + automatski skrol; u igri zum na zemlju pa cela mapa (panel se spusti i vrati).
- Prevodi: 354 nova teksta × 30 jezika.
- Test link: https://claude.ai/artifact/FC66tGAuRQXvapmTYrXWXh (Test 39)

## Redosled kad Milan javi (1.4.0 prošao)
1. Spojiti pd-150 u pd-main i push → iOS build 1.5.0 (workflow version_name 1.5.0) i Android AAB.
2. Apple: tools/asc150/pd_iap150.py pravi pd_luxury_life ($1.99, screenshot iapshots/lux.jpg).
3. Play Console: in-app proizvod pd_luxury_life $1.99 (cena kucati „1,99“ zbog srpskog formata), upload potpisanog AAB-a.
4. Predaja: tools/asc150/pd_submit150.py (What's New 1.5.0 + pd_luxury_life uz verziju) – samo posle Milanovog „da“.
