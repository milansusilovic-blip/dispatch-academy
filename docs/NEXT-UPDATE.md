# Mist & Miles – update 1.0.1 (ready, not released)

Branch `mm-next` holds the finished game (`game/index.html`) and native changes.
Release ONLY after 1.0.0 is approved on the App Store: merge `mm-next` into `mm-main`
(a push to mm-main builds Android + iOS), then submit both stores.

## What is in it
- Europe: region photo tiles (Alps / Balkans & Carpathians / Mediterranean & Atlantic / North) + clean night map with swipe cards, "Ride" button, double tap
- World map "Where do we ride next?": Day = light atlas, Night = clear night map, Day/Night button, legend, filters (Night), count bubbles
- Grand Tour "Heart of the Balkans" (1,405 km)
- Mediterranean: 7 routes with 3 named photo stops each (Wikimedia Commons photos, credited in-app: Academy → Photo credits),
  3 packs, Grand Tour "From the Riviera to Tuscany" (582 km)
- Free stickers after every ride (98), sticker album, Case tab in the Garage (drag stickers)
- Instagram Story image 1080x1920 (route / case) shared through the system share sheet
- Route calculator (Academy): offline estimate of km, time, fuel per country (Euro 95, 7 Dec 2026), vignettes/tolls, day plan, tips
- All new texts in 27 languages

## Store products to create BEFORE submitting 1.0.1 (App Store Connect + Google Play)
Prefix: com.panoniagames.mistandmiles.  (non-consumable, same as existing ones)
| Product ID | Price (USD tier) |
|---|---|
| gt_balkan | 3.99 |
| gt_balkan_pro | 2.99 |
| gt_riviera | 3.99 |
| gt_riviera_pro | 2.99 |
| r_corniche, r_esterel, r_verdon, r_cinque, r_chianti, r_orcia | 0.99 each |
| r_amalfi | 1.49 |
| pk_riviera | 1.99 |
| pk_italy | 2.99 |
| pk_med | 3.99 |
iOS: each needs a review screenshot (1290x2796) and is attached to the 1.0.1 submission.

## Native changes (already in this branch)
- @capacitor/share + @capacitor/filesystem
- iOS Info.plist: NSPhotoLibraryAddUsageDescription, LSApplicationQueriesSchemes instagram-stories
- Android: IgStoriesPlugin (inactive until IG_APP_ID is set), <queries> com.instagram.android
- Build with version_name 1.0.1

## What's new (store text, en-US)
New: Heart of the Balkans Grand Tour and a Mediterranean pack — French Riviera, Cinque Terre, Tuscany and the Amalfi Coast, with photo stops on every route. Free stickers after every ride for your case, shareable Story images of your rides, a route calculator for real trips, a clearer world map with Day/Night mode, and Europe sorted by region.

## Later (not in 1.0.1)
- Instagram direct "Sharing to Stories": needs a Meta App ID (set IG_APP_ID + iOS plugin, see resources/ios/IgStoriesPlugin.swift)
- Group rides / moto rallies (proposal only)
