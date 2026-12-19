# Panonia Dropshipping 1.6.0 – spremno za predaju

Grana `pd-160`. Ništa nije poslato Apple-u ni Google-u.

## Šta je u 1.6.0
- Novi početni ekran (predlog B): fotografija preko celog ekrana, 10 mesta (USA, Evropa, UK, Kina, Indija, Japan i Azija, Dubai, Afrika, Australija, Amerike), izbor zemlje, tržišta i brenda.
- Ponude: Levels 2+3+4 ($5.99, 48 h od kraja besplatnih uvoza), All Countries Pro ($29.99), Lunar New Year Pack ($1.99, do 28.2.2027, popup od 27.1.), "Thank you" −30% na sledeći Country Pro (7 dana posle prvog).
- Story kartica posle prve prodaje (prva tura) i posle prvog Pro otključavanja; ocena u App Store-u i dalje posle 3. prodaje.
- Mapa rasterećena (predlog B): Nina, Privatni život i alati za mapu u traci iznad menija.
- Ispravljeno treperenje ekrana pri dodiru kartica (slike se dekodiraju jednom).
- Africa Pro: 14 zemalja, $14.99 ili $3.99 po zemlji.
- Prevodi: 183 nova teksta × 30 jezika.

## Nove IAP stavke (25)
pd_level_africa $14.99 · pd_af_za/ng/ke/eg/ma/gh/et/ci/tz/mg/ug/rw/tn/ls $3.99 · pd_offer_l234 $5.99 · pd_all_pro $29.99 · pd_lny27 $1.99 ·
pd_ty_usa/china/uk/au/uae $6.99 · pd_ty_swiss/africa $10.49 (sve non-consumable)

## Redosled kad Milan kaže "da" (i kad 1.5.0 prođe)
1. Spojiti pd-160 u pd-main → iOS build 1.6.0 + Android AAB (Meta SDK ostaje).
2. Apple: tools/asc160/pd_iap160.py (screenshotovi u tools/asc160/iapshots).
3. Play Console: istih 25 proizvoda (cene kucati sa zarezom, npr. „5,99“), upload potpisanog AAB-a.
4. Predaja sa What's New 1.6.0 – samo posle Milanovog „da“.
