# UA Stream — App Description File for Samsung QA Testers

## 1. App overview
- **App name:** UA Stream
- **Version:** 1.0.0
- **Platform:** Samsung Smart TV (Tizen, required_version 5.0, tv-samsung profile)
- **Package ID:** uastreamtv.UAStreamLive
- **Developer:** Aslam Hossain
- **Sign-in:** None. The app has no accounts, no login screen and no PIN.
  Testers do not need any test credentials.
- **Internet:** Required. All channels and fixtures are streamed/fetched
  online; the app does not work offline.
- **Purpose:** Watch live TV channels (primarily Bangladesh channels) and see
  live/upcoming sports fixtures, using only the TV remote.

## 2. Screen flow
```
Launch
  └─ Splash screen (UA Stream logo, brief)
       └─ Live Player (full-screen video, first Bangladesh channel auto-plays)
            ├─ Channel List drawer (slide-over) ── category tabs + search
            │     └─ select channel ── back to Live Player on that channel
            ├─ Info overlay (current channel name/number/category)
            └─ BACK ── closes drawer/overlay first; BACK again exits the app
```

## 3. Screens in detail

### 3.1 Splash screen
Shown briefly at launch while the channel line-up loads. No input needed.

### 3.2 Live Player (main screen)
- Full-screen live video with a "LIVE" badge.
- Bottom overlay shows channel number (e.g. CH001), channel name, category
  and language, plus remote hints: "◀ Channels · ▲▼ Zap · ENTER Info · BACK Exit".
- Overlay auto-hides during playback; press any navigation key to show it again.
- If a stream is unavailable, the app shows a loading/retry state and can
  move to another channel; individual third-party feeds may occasionally be
  offline (see Known limitations).

### 3.3 Channel List drawer
- Opened from the player (Left / Channels key / OK on the Channels control,
  depending on remote model).
- Category tabs across the top: **All, Bangladesh, Indian Bangla, Sports,
  Entertainment, Global**.
- Each row shows channel number, channel name and category. The focused row
  is highlighted with a crimson outline.
- **Search** field filters channels by name as you type
  (placeholder: "Search channels").
- The Sports category lists live and upcoming sports fixtures with
  LIVE / UPCOMING badges.

### 3.4 Info overlay
Pressing ENTER/Info on the player shows current channel information.

## 4. Remote control guide
| Key | Action |
|---|---|
| D-pad ▲ ▼ | Move focus in the channel list / zap channels on the player |
| D-pad ◀ ▶ | Open/close the channel list and move between controls/tabs |
| OK / ENTER | Watch the focused channel; show info on the player |
| BACK / Return | Close drawer or overlay; press again on the player to exit |
| Channel ▲▼ (CH +/-) | Zap to next / previous channel |
| Number keys 0–9 | Direct Dial: type a channel number to tune it |
| Volume / Mute | Standard TV volume behaviour; in-app mute control also provided |
| Exit | Exits the app (standard Tizen behaviour) |

No mouse, keyboard, touch or pointer input is required.

## 5. Test notes for QA
- No test account is needed; please test on a normal internet connection.
- First launch may take a few seconds while the channel line-up loads
  (longer on a cold start). A cached channel list is stored locally
  (localStorage) so later launches start faster.
- Channel order: Bangladesh channels are listed first.
- Sports fixtures change daily; an empty "upcoming" list on a given day is
  expected behaviour, not a defect.
- Audio starts with the stream; if the TV/browser policy mutes autoplay,
  the app shows "Press OK or Tap to Unmute".

## 6. Known limitations
- Channel availability depends on third-party upstream broadcast feeds.
  Individual channels may buffer, go offline, or change without notice;
  the app skips/handles unavailable streams where possible.
- The full third-party catalogue may not always be reachable from every
  network; in that case a smaller Bangladesh channel line-up is shown.
- Streaming quality adapts to network speed; a stable broadband connection
  is recommended.
- Content is live third-party television; programme schedules and content
  ratings are controlled by the broadcasters, not by this app.

## 7. Privacy summary
No account, no personal data collection by the app itself. See the privacy
policy: https://ua-stream-aslam6494-f6htedckbeaacmeu.eastasia-01.azurewebsites.net/privacy.html
