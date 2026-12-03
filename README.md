# Formation Lap

Track your F1 trading card collection: binders, checklists with empty sleeves, values, price checks and scan-to-identify. Works offline. Your cards are stored on your phone.

## What's in here

| Path | What it is |
|---|---|
| `www/` | The app itself (one page, plus offline worker, manifest and icons) |
| `capacitor.config.json` | Android app settings: name, ID, and the web address the app loads |
| `android-res/` | Android launcher icons |
| `.github/workflows/pages.yml` | Publishes `www/` to GitHub Pages on every push to `main` |
| `.github/workflows/android.yml` | Builds the Android app (APK) and attaches it to the **Formation Lap for Android** release |
| `scripts/make_icons.py` | Regenerates the icons |

## How updates work

The Android app is a thin shell that opens `https://<owner>.github.io/boxbox/` and keeps a copy for offline use.

- **App changes** (features, checklists, fixes): edit `www/`, bump `VERSION` in `www/sw.js` and `APP_VERSION` in `www/index.html`, push to `main`. Phones get the new version the next time the app opens with a connection. No reinstall.
- **Shell changes** (icon, app name, permissions): push changes to `capacitor.config.json`, `android-res/` or `package.json`, or run **Build Android app** by hand. Then reinstall the APK from the release.

## One-time setup

1. Create a **public** repository named `boxbox` and push this folder to `main`.
2. **Settings → Pages → Source: GitHub Actions.**
3. **Settings → Secrets and variables → Actions**, add:
   - `ANDROID_KEYSTORE_B64`: the base64 signing key
   - `ANDROID_KEYSTORE_PASSWORD`: its password

   Keep the same key for good: Android only installs an update over the old app when both are signed with the same key.
4. Run **Actions → Build Android app → Run workflow**.
5. On the phone, open the repository's **Releases → Box Box for Android**, download `FormationLap.apk`, and install it.

## Moving cards from the old version

In the old version, open **Binders → Copy backup**. In the new app, open **Binders → Paste backup text** and paste. From then on, **Save backup file** writes a backup to your Downloads.

## Checklist sources

Base sets only: 2024–2026 Topps Chrome F1 (Beckett, Cardsmiths Breaks) and 2025–2026 Turbo Attax F1 (Footballstickipedia, Diamond Cards Online).
