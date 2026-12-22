<p align="center">
  <img src="media/banner.png" alt="Jalpari, starring Dottie the koi" width="100%">
</p>

<h3 align="center">An endless river runner where you can dive.</h3>

<p align="center">
  Guide Dottie the koi upstream, slip under nets and logs,<br>
  and see how far you can swim before the current gets too fast.
</p>

<p align="center">
  <a href="https://darshan0298.itch.io/jalpari"><img alt="Play free on itch.io" src="https://img.shields.io/badge/Play%20free-itch.io-FA5C5C?style=for-the-badge&logo=itchdotio&logoColor=white"></a>
  <a href="https://darshan0298.github.io/jalpari/"><img alt="Play in your browser" src="https://img.shields.io/badge/Play%20in%20browser-GitHub%20Pages-0b8584?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img alt="Version 1.2" src="https://img.shields.io/badge/version-1.2-ff6a2c"></a>
  <img alt="HTML5 canvas" src="https://img.shields.io/badge/HTML5-canvas-E34F26?logo=html5&logoColor=white">
  <img alt="Plain JavaScript, no engine" src="https://img.shields.io/badge/JavaScript-no%20engine-F7DF1E?logo=javascript&logoColor=black">
  <img alt="Android with Capacitor 9" src="https://img.shields.io/badge/Android-Capacitor%209-3DDC84?logo=android&logoColor=white">
  <img alt="Plays on phone and desktop" src="https://img.shields.io/badge/plays%20on-phone%20%26%20desktop-0b8584">
</p>

<p align="center">
  <img src="media/gameplay.gif" alt="Jalpari gameplay" width="640">
</p>

---

## About

**Jalpari** (जलपरी) means "water fairy" or "mermaid" in Hindi. You play as **Dottie**, a spotted koi swimming up an endless river. The current never stops getting faster, new dangers join the river the further you go, and your best run is saved so you can try to beat it.

## Features

- **Dive to dodge.** Tap to slip under fishing nets, floating logs and the heron's strike, but watch out for the electric eels that only strike underwater.
- **A difficulty curve that keeps climbing.** The river speeds up quickly at first, then keeps creeping faster forever.
- **Combos and gems.** Chain golden pellets for a score multiplier up to ×8, and grab blue gems while diving.
- **Five power-up bubbles,** including Calm Water, which slows the whole river for a few seconds.
- **Plays anywhere.** Phone or computer, portrait or landscape, online or off.

## How to play

| | Phone | Computer |
|---|---|---|
| **Steer** | Drag anywhere | Move the mouse (or arrow keys / WASD) |
| **Dive** | Tap | Click or Space |
| **Pause** | Pause button | Pause button or P |

### Power-ups

| Bubble | What it does |
|---|---|
| 🛡️ **Shield** | Saves you from one hit |
| 🧲 **Magnet** | Pulls pellets and gems to you for 8 seconds |
| ⏫ **Tide Rush** | Speeds you up and smashes through obstacles for 4 seconds |
| ⏳ **Calm Water** | Slows the river to about half speed for 6 seconds, then eases back. First one at 10 seconds, then every 15 seconds |
| ✖️2 **Double Points** | Doubles your score for 10 seconds |

### Dangers

| Danger | Joins at | Hits you |
|---|---|---|
| Rocks and floating logs | Start | Rocks: always. Logs: at the surface |
| Fishing nets | 250 m | At the surface (dive under them) |
| Pike | 500 m | Always |
| Electric eels | 800 m | Only while diving |
| The heron | 1,100 m | At the surface (dive to hide) |
| Whirlpools | 1,600 m | Always, and they pull you in |

## Screenshots

<p align="center">
  <img src="media/screenshots/screenshot-1.png" width="19%" alt="Tap to dive under nets">
  <img src="media/screenshots/screenshot-2.png" width="19%" alt="Chain pellets for combos">
  <img src="media/screenshots/screenshot-3.png" width="19%" alt="Dodge the heron's strike">
  <img src="media/screenshots/screenshot-4.png" width="19%" alt="The river keeps speeding up">
  <img src="media/screenshots/screenshot-5.png" width="19%" alt="Swim the endless river">
</p>

## What's new in 1.2

- The koi has a name: **Dottie**, shown under the title and greeted with "Swim, Dottie!" at the start of every run.
- New **Calm Water** power-up that slows the river for a few seconds.
- Fresh covers, store images and splash screen featuring Dottie.

See the full [changelog](CHANGELOG.md).

## Where to play

| Platform | Status |
|---|---|
| [itch.io](https://darshan0298.itch.io/jalpari) | ✅ Live, free to play (tips welcome) |
| [GitHub Pages](https://darshan0298.github.io/jalpari/) | ✅ Live |
| CrazyGames | 🕓 Submitting January 2027 |
| Google Play | 🛠️ Android app ready, release in progress |

## Built with

- **HTML5 canvas and plain JavaScript.** One HTML file, no game engine and no image files: Dottie, the river and every hazard are drawn in code, and the sound effects come from the Web Audio API.
- **Portal builds.** A build script turns the source into self-contained versions for each site, with fonts bundled in and the CrazyGames SDK (v3) wired up for loading, gameplay events, mute settings and cloud saves.
- **[Capacitor](https://capacitorjs.com/) 9 for Android,** with haptics, safe-area support for notched phones, the back button, a splash screen and adaptive icons.
- **Store art rendered from the game itself.** Covers, screenshots and preview videos are made by scripts that run the real game in headless Chrome.

## Project structure

```
jalpari/
├── index.html            Playable web version (also served on GitHub Pages)
├── src/jalpari.html      Game source
├── builds/crazygames/    CrazyGames build with their SDK
├── android/              Capacitor project for Google Play
├── tools/                Build scripts and store-art renderers
├── media/                Banner, covers, icons, screenshots, gameplay GIF
├── docs/                 Store listing and publishing guides
├── privacy-policy.html   Privacy policy for the Android app
└── CHANGELOG.md          Version history
```

## Getting started

**Play locally:** open `index.html` in any browser.

**Make the web portal builds:**

```bash
python3 tools/make_portal_build.py src/jalpari.html tools/art/fonts builds/itch/index.html
python3 tools/make_portal_build.py src/jalpari.html tools/art/fonts builds/crazygames/index.html --crazygames
```

**Build the Android app** (needs Node 24+ and Android Studio; full steps in [`docs/google-play/BUILD-AND-UPLOAD-GUIDE.md`](docs/google-play/BUILD-AND-UPLOAD-GUIDE.md)):

```bash
cd android
npm install
npx cap sync android
npx cap open android
```

## Roadmap

- [x] Launch on itch.io
- [x] Calm Water power-up and naming the koi Dottie
- [ ] Launch on CrazyGames (January 2027)
- [ ] Release on Google Play

## Credits

**Created by Darshan Patil:** concept and creative direction, the name Jalpari, the difficulty curve, the Calm Water power-up and its timing, naming the koi Dottie, playtesting, and launching the game on itch.io, GitHub and CrazyGames, with a Google Play release in progress.

*Code and art built with [Claude](https://claude.ai) (Anthropic), an AI assistant, from Darshan's direction.*

Fonts: [Fredoka](https://fonts.google.com/specimen/Fredoka) and [Pacifico](https://fonts.google.com/specimen/Pacifico), both under the SIL Open Font License (`tools/art/fonts/OFL.txt`, `tools/art/fonts/OFL-Pacifico.txt`).

## License

© 2026 Darshan Patil. All rights reserved. The fonts keep their own open licenses.
