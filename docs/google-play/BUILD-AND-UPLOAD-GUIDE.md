# Jalpari on Google Play: build and upload guide

Everything for the game is ready. You need a computer (Windows or Mac) for the build step, and about 3 to 4 weeks in total, mostly because of Google's 14-day test.

## What's in this folder

| Folder | What it is |
|---|---|
| `app-project/` | The Android app. The game is in `www/index.html`; `android/` is the Android Studio project. |
| `store-listing/` | Store icon, feature graphic, 5 screenshots, the listing text to copy and paste, and the privacy policy page. |

App details already set:

- **App name:** Jalpari
- **Package name:** `com.darshanpatil.jalpari`. This can never change after your first upload. To use a different one, change `appId` in `app-project/capacitor.config.json`, and `namespace` and `applicationId` in `app-project/android/app/build.gradle`, before you build.
- **Version:** 1.0 (version code 1)
- **Android:** runs on Android 8 and newer and targets Android 17, which is above Google Play's current minimum.
- **Portrait only**, full screen, works offline, with haptic buzz on hits and dives. The phone's back button pauses and resumes the game.

## Step 1: Install two free tools

1. **Node.js**, the LTS version, from nodejs.org (version 24 or newer).
2. **Android Studio** from developer.android.com/studio. On first launch, let it install the Android SDK it suggests.

## Step 2: Open the project

Open a terminal in the `app-project` folder and run:

```
npm install
npx cap sync android
npx cap open android
```

Android Studio opens the project. The first time, wait for "Gradle sync" to finish (bottom status bar). It downloads build tools, so this can take a few minutes.

## Step 3: Try it on your own phone (recommended)

1. On your Android phone: Settings > About phone > tap **Build number** 7 times to turn on Developer options. Then Settings > System > Developer options > turn on **USB debugging**.
2. Plug the phone into the computer and allow the prompt on the phone.
3. In Android Studio, pick your phone at the top and press the green **Run** button.

Play a few rounds: menu, play, dive, pause, back button, game over, restart.

## Step 4: Build the file Google wants (.aab)

1. In Android Studio: **Build > Generate Signed App Bundle or APK**, choose **Android App Bundle**, then Next.
2. Under "Key store path", choose **Create new**. Save the key file somewhere safe (and back it up), choose a strong password, and fill in your name.
3. Keep the password and key file safe. You need them for every future update.
4. Choose **release** and press **Create**.
5. The finished file is `app-project/android/app/release/app-release.aab`.

## Step 5: Post the privacy policy online

Google needs a public web address for your privacy policy.

1. Open `store-listing/privacy-policy.html` and replace `your-email@example.com` with your real email.
2. Put it online for free, for example as a page on Google Sites (sites.google.com) or GitHub Pages. Copy the page's web address.

## Step 6: Set up Google Play Console

1. Go to play.google.com/console, create a **personal** developer account, pay the one-time $25 fee and finish ID verification.
2. Press **Create app**: name *Jalpari*, default language English, **Game**, **Free**.
3. Under **App content**, answer each section using `store-listing/store-listing.txt`:
   - Privacy policy: paste your web address from Step 5
   - Ads: **No**
   - App access: all functionality available
   - Content rating: fill in the questionnaire honestly
   - Target audience: the ages you actually want
   - Data safety: **No data collected, no data shared**
4. Under **Main store listing**, paste the name and descriptions, then upload the icon, feature graphic and the 5 screenshots in order.

## Step 7: The 14-day closed test (required for new personal accounts)

1. Go to **Test and release > Testing > Closed testing**, create a track and upload `app-release.aab`.
2. Add at least 12 testers' Gmail addresses (aim for 15 to 20, since some forget).
3. Send them the opt-in link. Each tester must join and install the game, and stay opted in for 14 days in a row.
4. Don't upload a new version during the 14 days unless something is broken.

## Step 8: Go live

After 14 days, Play Console shows **Apply for production**. Answer the questions about your test, submit, and wait for Google's review. Once approved, publish to production and Jalpari is on the Play Store.

## Updating the game later

1. Change the game in `app-project/www/index.html`.
2. In `app-project/android/app/build.gradle`, raise `versionCode` by 1 (for example 1 to 2) and update `versionName` (for example "1.1").
3. Run `npx cap sync android`, then build a new signed bundle with the **same key** and upload it.

## If you add ads later

Adding Google AdMob means extra work: an AdMob account, an ads plugin in the app, a consent pop-up for players in Europe and the UK, changing the Ads answer to Yes, updating the Data safety form, and updating the privacy policy. Ask Claude to set it up when you're ready.

## Credits

The Fredoka font is used under the SIL Open Font License (see `app-project/www/fonts/OFL.txt`).
