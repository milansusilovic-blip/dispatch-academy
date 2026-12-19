# PD 1.6.0 full build source

Restore and build:

```
cd /home/claude && tar -xzf <repo>/tools/src160/pd-build-src.tgz
cd /home/claude/boost && python3 build.py      # -> /home/claude/import-academy/index.html
python3 inject_test.py                          # -> boost/index-1.6.0-test.html (test buttons)
```

The archive now includes all photo folders (photos, plphotos, pwcphotos, sharephotos, stphotos, startphotos).

Status (19 Dec 2026) — 1.6.0 done, waiting for Milan's "da":
- st160.js/.css: new start screen B (full-screen photo, 10 places, country sheet, market, brand)
- off160.js/.css: offers (Levels 2+3+4 $5.99 / 48 h, All Countries Pro $29.99, Lunar New Year $1.99 until 28 Feb 2027,
  Thank-you −30% for 7 days after the first Country Pro), Story card after the first sale and after the first Pro unlock
- afpro.js: Africa Pro, 14 countries
- map160.js/.css: Nina, Private Life and map tools moved into the bottom strip (proposal B)
- blob160.js: photos as blob: URLs decoded once (fixes flicker when tapping cards)
- tr160/: 178 new texts × 30 languages (+ extra.py), merged into tr160/txd_all.json
- tools/asc160/pd_iap160.py: creates the 25 new App Store IAPs (run only after Milan's yes)
Test: https://claude.ai/artifact/HDmYdBPTKKy87JJdgSLFaZ
