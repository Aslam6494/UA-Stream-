# UA Stream Apps

Three applications built from UA Stream:

| App | File | Platform |
| --- | --- | --- |
| Samsung TV | `ua-stream-samsung.wgt` | Samsung Smart TV (Tizen) |
| Android TV | `ua-stream-android-tv.apk` | Android TV / Google TV |
| Android mobile | `ua-stream-android-mobile.apk` | Android phone / tablet |

Download them from the repository's **Releases** page (`apps-v1.0.0`), or from the
**Build Apps** workflow artifacts. The workflow
`.github/workflows/build-apps.yml` rebuilds all three on every relevant push to
`main` and updates the release.

## Android TV

1. Download `ua-stream-android-tv.apk`.
2. Copy it to the TV using a USB drive, or open it with the **Downloader** app.
3. When asked, allow "install unknown apps" for the app you are installing from.
4. Install, then open **UA Stream** from the TV home screen.
5. Use the remote D-pad and OK button to browse channels; Back goes back/exits.

## Android mobile

1. Download `ua-stream-android-mobile.apk` on the phone.
2. Allow installing apps from your browser or files app when asked.
3. Install and open **UA Stream**. Touch controls and the on-screen remote work
   as on the website.

The Android apps load the live UA Stream website full-screen, so website updates
apply automatically without reinstalling. An internet connection is required.
The APKs are debug-signed for sideloading; they are not Play Store releases.

## Samsung TV (Tizen)

1. On the TV, open **Apps**, then enter Developer Mode (usually: press
   `12345` on the remote in the Apps screen), turn Developer Mode on, enter
   your computer's IP address, and restart the TV.
2. Sideload `ua-stream-samsung.wgt` with **Tizen Studio** (Device Manager →
   install) or a tool such as **Apps2Samsung**.
3. Open **UA Stream** from the TV apps row.

Retail Samsung TVs require packages signed with a Samsung developer
certificate. The `.wgt` produced by CI is unsigned, so it may not install until
it is signed with your own certificate in Tizen Studio. The identical
`ua-stream-samsung.zip` is provided for inspection.

In the Samsung package the web app is bundled and fetches channels directly
(no Azure server API), so the channel list depends on the TV's direct access to
the channel sources; the Bangladesh channels should load, while the full
Rangdhonu catalogue may be unavailable if that source blocks the request.

## Source layout

- `android/` — single Kotlin project with `tv` and `mobile` product flavours
  (`com.aslamhossain.uastream.tv` / `com.aslamhossain.uastream`).
- `public/config.xml` — Samsung Tizen application descriptor, packaged with the
  built web app (`dist/`) into the `.wgt`.
