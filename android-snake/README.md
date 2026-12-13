# 🐍 Snake Game Using Queue Data Structure — Android App

Android mobile version of the **Snake Game Using Queue Data Structure**
Data Structures mini project by **Aslam Hossain**, written in **Kotlin**
with Android touch controls. The original pure-C version is included in
[`c-version/`](c-version/).

## 📱 The App

- **App name:** Snake Queue
- **Package:** `com.aslamhossain.snakegamequeue`
- **Board:** 18 × 24 grid, portrait, drawn with Android Canvas
- **Score:** +10 per food, with saved high score
- **Speed:** increases as your score grows

## 🎮 Android Controls

| Control | Action |
|---|---|
| **Swipe** up / down / left / right on the board | Change direction |
| **On-screen D-pad** buttons (⬆ ⬇ ⬅ ➡) | Change direction |
| **Tap** the board | Start / Pause |
| **▶ Start / ⏸ Pause** button | Start, pause or resume |
| **↻ Restart** button | Restart the game |

A direct 180° reverse turn is blocked, just like in the C version.

## 🧠 Data Structures Used

### Queue — the snake body

The snake body is stored in an `ArrayDeque<Position>` used as a queue:

```kotlin
snake.addLast(next)     // ENQUEUE new head (rear of the queue)
snake.removeFirst()     // DEQUEUE old tail (front of the queue)
// Eating food skips the dequeue -> the snake grows by 1.
```

- Normal move: enqueue head + dequeue tail → length stays the same.
- Eating food: enqueue head, **skip** dequeue → length grows by 1.
- Enqueue and dequeue are both **O(1)**.
- Queue (FIFO) is correct because the tail is the oldest part and must
  leave first; a stack (LIFO) would remove the newest part — wrong.

### Board — 2D grid

The playing area is an 18 × 24 grid of cells drawn on a Canvas, the
Android equivalent of the 2D array board in the C version.

### Struct — one queue element

```kotlin
data class Position(val row: Int, val col: Int)
```

## 🛠️ Build and Run

Open this project in **Android Studio** (or import it into your
AI Studio / Android workflow), then Run ▶ on a phone or emulator.

From the command line with a Gradle wrapper / Android SDK installed:

```bash
./gradlew assembleDebug
# APK: app/build/outputs/apk/debug/app-debug.apk
```

Requirements: Android Studio with JDK 17, Android SDK 34,
min Android version 8.0 (API 26).

> The downloadable APK in the GitHub Release is **debug-signed for
> sideloading** (install it by allowing "install unknown apps").
> It is not a Play Store release build.

## 📂 Project Structure

```
app/src/main/java/com/aslamhossain/snakegamequeue/MainActivity.kt
    MainActivity  - screen layout, D-pad and buttons
    SnakeGameView - Canvas board, game loop, swipe controls
    Position      - one queue element
app/src/main/AndroidManifest.xml
app/src/main/res/   - icon, theme, strings
c-version/
    snake_queue.c     - original pure-C console game
    PROJECT_REPORT.md - problem statement, algorithm, explanation
```

## 📸 Screenshots

<!-- Add phone screenshots here, e.g. docs/screenshot-game.png -->

## 🚀 Future Scope

- Levels and obstacles
- Special bonus food
- Colour themes and sound effects
- Two-player mode
- Play Store release with a signed release build

## 📄 Licence

Educational project — free to use for learning.
