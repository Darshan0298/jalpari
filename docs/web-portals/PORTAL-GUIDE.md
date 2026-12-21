# Jalpari on CrazyGames and other game sites

Two builds are ready. Both are a single `index.html` with the font built in, and both play on phones (iPhone included), tablets and computers.

| Folder | Use it for |
|---|---|
| `crazygames/` | CrazyGames. Includes the CrazyGames SDK, the 3 covers, the 2 preview videos and the text for the form. |
| `itchio/` | itch.io. No SDK. Goes live instantly, so it's the easiest link to share with friends. |

## Before you start: one decision

**Poki**, the other big site, only gives revenue share if the game is on Poki *alone* on the web. Its developer program is also invite-only at the moment. If you ever want to try Poki, apply there before putting Jalpari anywhere else. Otherwise, go ahead with the plan below.

---

## 1. CrazyGames

### What the build already does
- Loads the CrazyGames SDK v3 and starts it on load
- Tells CrazyGames when loading starts and finishes, and when gameplay starts and stops (play, pause, resume, game over)
- Does **not** send "stop" when a player switches tabs, as CrazyGames asks. The game still pauses itself.
- Follows the CrazyGames mute setting, and the in-game sound button can't override it
- Saves best score, best distance and sound setting through the CrazyGames data module
- Celebrates a new high score with CrazyGames' "happy time" (not on the first game)
- Has no fullscreen button, no outside links and no ads, as Basic Launch requires
- Fits every 16:9 frame size CrazyGames tests, down to 800 x 450

### Steps
1. Go to developer.crazygames.com, sign up, and open **Submit a game**.
2. Choose **HTML5** and upload `crazygames/upload/index.html`. That's the whole game.
3. Use the **Preview / QA tool**. Play: menu, play, pause (P), resume, crash, "Swim again". Fix any warnings it shows before you submit.
4. Fill in the form from `crazygames/submission-details.txt`:
   - Title **Jalpari**, description, controls, category and tags
   - Turn **Progress save ON**
   - Choose **non-exclusive** if you also want itch.io, Playgama and other sites
5. Upload the 3 covers from `crazygames/covers/` and the 2 videos from `crazygames/videos/`.
6. Accept the terms and submit.

### What happens next
- After QA, you get a **Basic Launch**: a small audience, with ads switched off. It runs for at least 7 days and 500 plays, or 21 days at most.
- You can restart Basic Launch only once, and only within the first 7 days, so don't restart it without a big fix.
- If the numbers are good (playtime, players coming back), CrazyGames invites you to **Full Launch**. That's when ads and revenue share start. It needs ads added through their SDK and another QA review. Ask Claude to add them when you're invited.
- Payouts are monthly once your balance reaches €100.

---

## 2. itch.io (live in minutes)

1. Make a free account at itch.io and go to **Dashboard > Create new project**.
2. Copy the details from `itchio/itch-page-text.txt`.
3. Upload `itchio/jalpari-itchio.zip` and tick **This file will be played in the browser**.
4. Set the embed options as listed in the text file, add `itch-cover-1260x1000.png` as the cover, and save.
5. Set it to **Public** and share the link. Friends on iPhone can play it in Safari and use Share > Add to Home Screen.

itch.io doesn't pay for ads. It's your home page and sharing link, and you can turn on donations if you like.

---

## 3. Next sites (each needs its own small change)

| Site | Exclusive? | Your share | What's needed |
|---|---|---|---|
| **Playgama** | No | 70% rising to 90% | Their "Bridge" SDK. They review within 24 hours and send the game to 100+ partner sites. |
| **GameDistribution** | No | 33% | Their SDK. They spread the game across many partner sites. |
| **Poki** | Yes, web exclusive | Not public | Invite-only right now. Apply first if you want it, before going wide. |

Playgama is the best next step: its share is high, it's not exclusive, and one upload reaches many sites. Ask Claude to make the Playgama build.

## Credits

The Fredoka font is used under the SIL Open Font License.
