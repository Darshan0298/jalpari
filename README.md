# Jalpari

*Starring Dottie the koi*

**An endless river runner where you can dive.** Guide Dottie, a bright koi, upstream, slip under nets and logs, and see how far you can swim before the current gets too fast.

![Jalpari gameplay](media/gameplay.gif)

**▶ Play it free: [darshan0298.itch.io/jalpari](https://darshan0298.itch.io/jalpari)** or right here on [GitHub Pages](https://darshan0298.github.io/jalpari/)

Jalpari (जलपरी) means "water fairy" or "mermaid" in Hindi.

---

## The game

- **Dive to dodge.** Tap to dive. Fishing nets, floating logs and the heron's strike only hit you at the surface, but electric eels only hit you underwater. Rocks, pike and whirlpools hit you in both.
- **It never stops getting faster.** The current speeds up the further you swim, and new dangers join the river as you go: nets, pike, eels, the heron, then whirlpools.
- **Combos and gems.** Chain golden pellets for a score multiplier up to ×8. Blue gems can only be grabbed while diving.
- **Power-up bubbles.** Shield, magnet, tide rush, calm water (slows the river for a few seconds) and double points.
- **Plays anywhere.** Phone or computer, portrait or landscape. Your best score is saved.

| Controls | Phone | Computer |
|---|---|---|
| Steer | Drag | Move the mouse |
| Dive | Tap | Click or Space |
| Pause | Pause button | Pause button or P |

<p>
<img src="media/screenshots/screenshot-1.png" width="19%" alt="Tap to dive under nets">
<img src="media/screenshots/screenshot-2.png" width="19%" alt="Chain pellets for combos">
<img src="media/screenshots/screenshot-3.png" width="19%" alt="Dodge the heron's strike">
<img src="media/screenshots/screenshot-4.png" width="19%" alt="The river keeps speeding up">
<img src="media/screenshots/screenshot-5.png" width="19%" alt="Swim the endless river">
</p>

## Where it's published

| Platform | Status |
|---|---|
| [itch.io](https://darshan0298.itch.io/jalpari) | Live (December 2026) |
| CrazyGames | Draft passed their QA tool; submitting January 2027 |
| Google Play | Android app project and store listing ready |

## How it's built

- **One HTML file, no game engine.** Plain JavaScript on an HTML5 canvas. There are no image files in the game: the koi, river, banks and every hazard are drawn in code, and the sound effects are made with the Web Audio API.
- **Gets harder smoothly.** Speed follows a curve that rises fast at first, then keeps creeping up forever. Each hazard unlocks at a set distance.
- **Web portal builds.** A build script turns the source into self-contained versions for each site, with fonts bundled in and the CrazyGames SDK (v3) wired up for loading, gameplay events, mute settings and cloud saves.
- **Android app.** A [Capacitor](https://capacitorjs.com/) 9 project wraps the game for Google Play, with haptics, safe-area support for notched phones, the back button, a splash screen and adaptive icons.
- **Store art made from the game itself.** The covers, screenshots and preview videos were rendered by scripts that run the real game in headless Chrome.

## What's in this repo

| Folder | What it holds |
|---|---|
| `index.html` | The playable web version (open it in any browser) |
| `src/` | The game source |
| `builds/crazygames/` | The CrazyGames build, with their SDK |
| `android/` | The Capacitor project for Google Play |
| `tools/` | Build scripts, plus the scripts that render covers, screenshots and preview videos |
| `media/` | Covers, icons, screenshots and the gameplay GIF |
| `privacy-policy.html` | The privacy policy for the Android app ([live page](https://darshan0298.github.io/jalpari/privacy-policy.html)) |
| `docs/` | Store listing and publishing guides for Google Play and the web portals |

### Run it

Open `index.html` in a browser. That's it.

### Make the portal builds

```bash
python3 tools/make_portal_build.py src/jalpari.html tools/art/fonts builds/itch/index.html
python3 tools/make_portal_build.py src/jalpari.html tools/art/fonts builds/crazygames/index.html --crazygames
```

### Build the Android app

Needs Node 24+ and Android Studio. See [`docs/google-play/BUILD-AND-UPLOAD-GUIDE.md`](docs/google-play/BUILD-AND-UPLOAD-GUIDE.md).

```bash
cd android
npm install
npx cap sync android
npx cap open android
```

## Credits

**Created by Darshan Patil:** concept and creative direction, the name Jalpari, the difficulty curve, the Calm Water power-up and its timing, naming the koi Dottie, playtesting, and launching the game on itch.io, GitHub and CrazyGames, with a Google Play release in progress.

*Code and art built with [Claude](https://claude.ai) (Anthropic), an AI assistant, from Darshan's direction.*

- Fonts: [Fredoka](https://fonts.google.com/specimen/Fredoka) and [Pacifico](https://fonts.google.com/specimen/Pacifico), both under the SIL Open Font License (`tools/art/fonts/OFL.txt`, `tools/art/fonts/OFL-Pacifico.txt`).

© 2026 Darshan Patil. All rights reserved.
