# UA Stream — Samsung TV Store submission kit

Everything prepared for a Samsung Apps TV Seller Office submission that does
not require Professor's Samsung account or certificates. Nothing has been
submitted to Samsung.

## Start here
1. Read `docs/submission-checklist.md` — the full step-by-step, in order.
2. Read the content-rights warning in `docs/listing-copy.md` before anything
   else. Third-party channels may need licences Samsung can ask to see.
3. Fill in the support email placeholders, then follow the checklist:
   Seller Office (free) → Partner Seller request for Bangladesh →
   Tizen Studio certificates → sign the `.wgt` → register app → upload
   assets/docs → pre-test → QA certification → release.

## Contents
| Path | What it is |
|---|---|
| `assets/icon-512x423.png` | Store icon, 512×423 PNG |
| `assets/logo-1920x1080.png` | Transparent logo, 1920×1080 PNG |
| `assets/background-1920x1080.jpg` | Store background, 1920×1080 JPG |
| `screenshots/screenshot-1-live-player.png` | Representative UI: live player |
| `screenshots/screenshot-2-channel-list.png` | Representative UI: channel list + categories |
| `screenshots/screenshot-3-sports.png` | Representative UI: sports fixtures |
| `screenshots/screenshot-4-search-remote.png` | Representative UI: search + remote guide |
| `docs/listing-copy.md` | Title, descriptions, keywords, category, countries, age rating, support contact, rights warning |
| `docs/app-description-for-testers.md` / `.pdf` | App Description File for Samsung QA (screen flow, remote keys, no sign-in, limitations) |
| `docs/privacy-policy.md` / `privacy.html` | Draft privacy policy; HTML version also committed to the repo as `public/privacy.html` |
| `docs/submission-checklist.md` | Step-by-step submission procedure with URLs |
| `tools/generate_assets.py` | Regenerates all store assets/screenshots (Pillow) |

## Notes
- Store assets use only original UA Stream branding (crimson/obsidian UA
  monogram from the app). No third-party channel logos anywhere.
- Screenshots are representative UI images based on the app's actual layout,
  tabs, channel names and remote hints. Replace them with real captures from
  a Samsung TV / Tizen emulator before submitting if Samsung requires actual
  screenshots.
- The current `.wgt` (GitHub Release apps-v1.0.0) is unsigned. For the store
  it must be re-signed with Professor's own Samsung author + distributor
  certificates in Tizen Studio. The author certificate is permanent — back
  it up with its password.
- A standard Seller Office account launches in the US only; Bangladesh
  requires Partner Seller approval. Registration itself is free.
- Repo copies: text docs + asset generator live under `samsung-store/` in
  Aslam6494/UA-Stream-; binary images are in this kit zip because the GitHub
  connector snapshot push only supports UTF-8 text files.
