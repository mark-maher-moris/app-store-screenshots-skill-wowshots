# Store specs and delivery checks

Store specifications change. For an actual upload, treat the active App Store Connect or Google Play Console validation screen as the authority.

## Practical defaults

| Preset | Pixels | Use |
| --- | ---: | --- |
| `iphone_dynamic_island_medium` | 1179 × 2556 | Current required iPhone Dynamic Island medium-display export starting point |
| `iphone_dynamic_island_medium_1206` | 1206 × 2622 | Current accepted Dynamic Island medium-display variant |
| `iphone_dynamic_island_large_1320` | 1320 × 2868 | Accepted Dynamic Island large-display iPhone export |
| `iphone_dynamic_island_large_1290` | 1290 × 2796 | Accepted Dynamic Island large-display iPhone export |
| `android_phone` | 1080 × 1920 | Android/Google Play portrait starting point |
| `ipad_13` | 2064 × 2752 | Current iPad 13-inch portrait starting point |
| `ipad_13_legacy` | 2048 × 2732 | Accepted legacy iPad 13-inch portrait starting point |
| `mac_1280_800` | 1280 × 800 | Mac App Store starting point |

## Before delivery

- Confirm each target device family and locale with the store console.
- Verify every image has the exact requested width and height, is PNG or JPEG as required, and has no transparency unless the store accepts it.
- For iPhone exports, run `python3 scripts/validate_ios_assets.py output/` before delivery. It checks accepted portrait sizes, format, and obvious alpha-channel problems; it cannot replace the App Store Connect upload check.
- Use a real capture of the corresponding platform for any device-framed UI.
- Check text, localization, claims, ratings, prices, and legal copy with the product owner.
- Open the exports at 100%; inspect clipping and small-type legibility.

Link users to the live sources for final requirements: [App Store Connect](https://appstoreconnect.apple.com/) and [Google Play Console](https://play.google.com/console/).
