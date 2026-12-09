#!/bin/sh
# Copies the game into www/ for the app: world map and fonts load from the app itself (works offline).
set -e
cp game/index.html www/index.html
sed -i.bak 's#https://cdn.jsdelivr.net/npm/echarts@4.9.0/map/js/world.js#world.js#' www/index.html
sed -i.bak 's#<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?[^"]*" rel="stylesheet">#<link rel="stylesheet" href="fonts.css">#' www/index.html
rm -f www/index.html.bak
grep -q 'src="world.js"' www/index.html && grep -q 'fonts.css' www/index.html && echo "offline OK"
cp node_modules/echarts/map/js/world.js www/world.js
mkdir -p www/fonts
for w in 600 800; do cp node_modules/@fontsource/montserrat/files/montserrat-latin-$w-normal.woff2 www/fonts/; done
for w in 400 600 700; do cp node_modules/@fontsource/poppins/files/poppins-latin-$w-normal.woff2 www/fonts/; done
cp node_modules/@fontsource/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2 www/fonts/
