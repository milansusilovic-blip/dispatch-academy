#!/bin/sh
# Copies Jetsetique into www/ for the app: pictures and fonts load from the app itself (works offline, no Google Fonts requests).
set -e
cp game/index.html www/index.html
rm -rf www/img && cp -R game/img www/img
python3 - <<'PY'
import re
p='www/index.html'; s=open(p).read()
s=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*','',s)
s,n=re.subn(r'<link href="https://fonts.googleapis.com/css2\?[^"]*" rel="stylesheet">','<link rel="stylesheet" href="fonts.css">',s)
assert n==1 and 'fonts.googleapis' not in s, 'font link not replaced'
open(p,'w').write(s); print('offline fonts OK')
PY
mkdir -p www/fonts
while IFS='|' read -r pkg fam w st; do
  f="node_modules/@fontsource/$pkg/files/$pkg-latin-$w-$st.woff2"
  [ -f "$f" ] || { echo "missing font $f"; exit 1; }
  cp "$f" www/fonts/
done < fontlist.txt
ls www/fonts | wc -l
