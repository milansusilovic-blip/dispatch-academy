# Mist & Miles – next update (1.0.1)

Branch `mm-next`. Merge into `mm-main` only after 1.0.0 is approved on the App Store (a push to mm-main starts the store builds).

## In this update
- Europe regions (photo tiles) + clean night map with swipe cards and a Ride button
- Grand Tour "Heart of the Balkans" (needs store products `gt_balkan` 3.99 and `gt_balkan_pro` 2.99 on App Store Connect and Google Play)
- Free stickers after every ride (countries, passes, routes, achievements), sticker album, case in the Garage
- Instagram Story image (1080x1920) after a ride or of the case, shared through the system share sheet
- Route calculator (Academy): offline estimate of distance, time, fuel, vignettes/tolls, day plan
- All new texts in 27 languages

## Native changes
- `@capacitor/share` + `@capacitor/filesystem` (share sheet with the Story image)
- iOS Info.plist: NSPhotoLibraryAddUsageDescription (Save Image from the share sheet), LSApplicationQueriesSchemes instagram-stories
- Android: IgStoriesPlugin (Instagram "Sharing to Stories"), `<queries>` for com.instagram.android

## Instagram direct Story (update after next)
1. Create a Meta app for Mist & Miles at developers.facebook.com and copy its App ID.
2. Set `IG_APP_ID` in game/index.html (search `const IG_APP_ID`).
3. iOS: copy resources/ios/IgStoriesPlugin.swift into the app and register it (see the comment in the file).
Until then the share sheet is used; Instagram can be picked there.
