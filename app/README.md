# CIF Navigator (installable web app)

Lives at https://coldischemia.foundation/app/ and is the source for the Google Play package.

- index.html: the whole app (content in the RULES, STAGES and PREP lists near the top of the script).
- data.js: programs and OPOs, generated from kidney-centers.json and opo-data.js.
- sw.js: offline cache. Bump VERSION after any change so phones pick it up.
- manifest.webmanifest, icons/, screens/: what app stores and "Add to Home Screen" read.
- privacy.html: the privacy policy both stores require.

Google Play: package with pwabuilder.com (Android), then put the SHA-256 fingerprint it gives into
.well-known/assetlinks.json so the app opens full-screen without a browser bar.
