# UA Stream — Samsung TV Store submission checklist

For Professor (Aslam Hossain). Samsung Seller Office registration is free;
the hard parts are Partner Seller approval for Bangladesh, certificates,
QA certification time, and content rights. Do the steps in order.
Never share certificate passwords or account passwords in chat/email.

## 0. Before you start — content rights (most important)
- [ ] Decide which channels you actually have permission to distribute.
      Samsung may request licences for third-party channels/sports feeds.
- [ ] If you have no licences, expect rejection/removal; consider keeping
      UA Stream personal/sideload-only, or submitting only licensed content.
- [ ] Fill in the support email in `docs/listing-copy.md`,
      `docs/privacy-policy.md` and `public/privacy.html`, then redeploy.
- [ ] Confirm the privacy page is live:
      https://ua-stream-aslam6494-f6htedckbeaacmeu.eastasia-01.azurewebsites.net/privacy.html

## 1. Samsung account + Seller Office (free)
- [ ] Create/sign in with a Samsung account (the account that will own the app).
- [ ] Register as a seller at **https://seller.samsungapps.com/tv**
      (Samsung Apps TV Seller Office). Registration is free.
- [ ] Complete seller profile/verification as requested by Samsung.

## 2. Partner Seller request for Bangladesh (start early — slow)
- [ ] Understand the limit: a standard/public seller can launch in the
      **United States only**. Bangladesh (and any non-US country) requires
      **Partner Seller** membership.
- [ ] In Seller Office, open the Membership area and request partnership;
      Samsung's regional Content Manager reviews it (may involve an offline
      agreement). Be ready to explain the app, audience and content rights.
- [ ] Do not plan a Bangladesh launch date until partner status is approved.

## 3. Tizen Studio + certificates (free tools)
- [ ] Install **Tizen Studio** from https://developer.tizen.org/
      (or the Tizen extension for VS Code).
- [ ] In Package Manager → Extension SDK, install **TV Extensions** and the
      **Samsung Certificate Extension** (required to create Samsung certs).
- [ ] Tools → Certificate Manager → **+** → certificate type **Samsung**,
      device type **TV**.
- [ ] Create the **author certificate**: name + password, sign in with your
      Samsung account. **Back up the .p12 file and password safely — the
      author certificate is permanent: every future update must be signed
      with the same author certificate, or Samsung treats it as a new app.**
- [ ] Create the **distributor certificate** (Public privilege level, or
      Partner once Samsung grants it). For sideload testing on your own TV,
      add the TV's DUID (TV: Menu → Support → Contact Samsung → Unique
      Device ID).

## 4. Sign the .wgt package
- [ ] Current unsigned package: `ua-stream-samsung.wgt` from GitHub Release
      apps-v1.0.0 (https://github.com/Aslam6494/UA-Stream-/releases/tag/apps-v1.0.0).
      An unsigned/self-signed package will not pass store upload — it must be
      signed with your Samsung author + distributor certificates.
- [ ] Import/build the Tizen web app in Tizen Studio (config.xml app id
      `uastreamtv.UAStreamLive`, name "UA Stream", required_version 5.0),
      select your certificate profile, and package as a signed `.wgt`.
- [ ] Test the signed package on a real Samsung TV in Developer Mode
      (Apps → 12345 on the remote → Developer Mode on → enter your PC IP →
      restart TV), checking: launch, D-pad navigation, OK, Back-to-exit,
      Channel Up/Down, number keys, search, sports list, no-sign-in flow.
- [ ] Replace the representative screenshots in `screenshots/` with real
      captures from the TV/emulator if Samsung requires actual screenshots.

## 5. Register the app in Seller Office
- [ ] Applications → register a new TV application.
- [ ] Title **UA Stream** (must match config.xml), upload the signed `.wgt`.
- [ ] Paste listing copy from `docs/listing-copy.md` (short/long description,
      keywords, category, support email, privacy policy URL).
- [ ] Upload store assets from `assets/`:
      `icon-512x423.png`, `logo-1920x1080.png`, `background-1920x1080.jpg`.
- [ ] Upload 4 screenshots (1920×1080) from `screenshots/`.
- [ ] Select service countries **only** where you are approved/licensed
      (Bangladesh requires Partner Seller — see step 2).
- [ ] Set the age rating honestly for the actual channel line-up
      (see rationale in `docs/listing-copy.md`).
- [ ] Attach the App Description File (`docs/app-description-for-testers.md`,
      PDF version also in this kit) so QA testers know the screen flow,
      remote keys, and that no sign-in/test account is needed.

## 6. Pre-test, QA certification, release
- [ ] Request a new release / distribution in Seller Office and pass the
      automatic **pre-test**; fix any failures and re-upload.
- [ ] Submit for **QA certification**. Samsung tests on real model groups;
      there is no fixed duration — plan on weeks, and expect possible
      defect rounds (common: Back-button behaviour, missing test details).
- [ ] Respond to QA feedback in Seller Office; upload fixed signed packages
      (same author certificate) as needed.
- [ ] After certification passes, release/launch in the approved countries
      and verify the app appears in the TV Apps store and installs/plays.

## 7. After launch
- [ ] Keep the author certificate + passwords backed up forever.
- [ ] For updates: bump version in config.xml, rebuild, sign with the same
      certificates, upload, and go through certification again.
- [ ] Monitor channel-feed availability; third-party feeds can break the
      app experience without any code change on your side.
- [ ] Keep the privacy policy accurate if features/data flows change.

## Useful links
- Samsung Apps TV Seller Office: https://seller.samsungapps.com/tv
- Tizen developer site / Tizen Studio: https://developer.tizen.org/
- Samsung developer portal: https://developer.samsung.com/
- UA Stream live site: https://ua-stream-aslam6494-f6htedckbeaacmeu.eastasia-01.azurewebsites.net/
- App downloads (current unsigned/sideload builds):
  https://github.com/Aslam6494/UA-Stream-/releases/tag/apps-v1.0.0
