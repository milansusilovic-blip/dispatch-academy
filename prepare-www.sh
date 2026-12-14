#!/bin/sh
# Copies the game into www/ for the app: fonts load from the app itself (works offline).
set -e
cp game/index.html www/index.html
rm -rf www/v && cp -r game/v www/v
sed -i.bak 's#<link rel="stylesheet" href="https://fonts.googleapis.com/css2?[^"]*">#<link rel="stylesheet" href="fonts/inter/400.css"><link rel="stylesheet" href="fonts/inter/500.css"><link rel="stylesheet" href="fonts/inter/600.css"><link rel="stylesheet" href="fonts/inter/700.css"><link rel="stylesheet" href="fonts/space-grotesk/500.css"><link rel="stylesheet" href="fonts/space-grotesk/700.css">#' www/index.html
rm -f www/index.html.bak
grep -q 'fonts/inter/400.css' www/index.html && ! grep -q 'fonts.googleapis' www/index.html && echo "offline OK"
mkdir -p www/fonts/inter www/fonts/space-grotesk
for w in 400 500 600 700; do cp node_modules/@fontsource/inter/$w.css www/fonts/inter/; done
for w in 500 700; do cp node_modules/@fontsource/space-grotesk/$w.css www/fonts/space-grotesk/; done
cp -r node_modules/@fontsource/inter/files www/fonts/inter/
cp -r node_modules/@fontsource/space-grotesk/files www/fonts/space-grotesk/
# keep only the woff2 files the css needs
find www/fonts -name '*.woff' -delete
