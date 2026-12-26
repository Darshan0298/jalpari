"""Turn the web version of Jalpari into the Android app build (www/index.html)."""
import sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = pathlib.Path(sys.argv[2])

def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        raise SystemExit(f"expected {count} match(es), found {n}: {old[:70]!r}")
    src = src.replace(old, new)

# --- head: local font, no web-only tags ---
rep('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">')
start = src.index('<meta name="claude:search"')
end = src.index('<style>', start)
src = src[:start] + '''<meta name="theme-color" content="#0b8584">
<style>
@font-face{font-family:Fredoka;font-weight:400;font-display:swap;src:url(fonts/fredoka-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Fredoka;font-weight:500;font-display:swap;src:url(fonts/fredoka-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:Fredoka;font-weight:600;font-display:swap;src:url(fonts/fredoka-latin-600-normal.woff2) format("woff2")}
@font-face{font-family:Fredoka;font-weight:700;font-display:swap;src:url(fonts/fredoka-latin-700-normal.woff2) format("woff2")}
</style>
''' + src[end:]

# --- safe areas: Capacitor injects --safe-area-inset-*; fall back to env() ---
rep(':root{color-scheme:light;',
    ':root{--st:var(--safe-area-inset-top,env(safe-area-inset-top,0px));--sb:var(--safe-area-inset-bottom,env(safe-area-inset-bottom,0px));--sl:var(--safe-area-inset-left,env(safe-area-inset-left,0px));--sr:var(--safe-area-inset-right,env(safe-area-inset-right,0px));color-scheme:light;')
rep('#probe{position:fixed;top:0;left:0;padding-top:env(safe-area-inset-top,0px);',
    '#probe{position:fixed;top:0;left:0;padding-top:var(--st);')
rep('padding:calc(env(safe-area-inset-top,0px) + 12px) max(16px,env(safe-area-inset-right,0px)) 0 max(16px,env(safe-area-inset-left,0px));pointer-events:none;',
    'padding:calc(var(--st) + 12px) max(16px,var(--sr)) 0 max(16px,var(--sl));pointer-events:none;')
rep('padding:16px max(16px,env(safe-area-inset-right,0px)) calc(16px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px));',
    'padding:calc(16px + var(--st)) max(16px,var(--sr)) calc(16px + var(--sb)) max(16px,var(--sl));')

# --- menu: phone hint, privacy link, privacy screen ---
rep('<p class="hint">On a computer: move the mouse to steer, click or press Space to dive.</p>',
    '<p class="hint">Tip: a quick tap dives. Press and drag to steer.</p>\n    <button class="lk" id="privacy">Privacy</button>')
rep('.stats span{font-size:13px;color:#4c6d70}',
    '.stats span{font-size:13px;color:#4c6d70}\n'
    '.lk{border:0;background:none;color:var(--deep);font-weight:600;font-size:15px;text-decoration:underline;min-height:44px;padding:0 12px;margin-top:2px;cursor:pointer}\n'
    '.card .pv{text-align:left;font-size:15px}')
rep('<section class="ov" id="go">',
    '''<section class="ov" id="pv">
  <div class="card">
    <h2>Privacy</h2>
    <p class="pv">Jalpari has an optional online leaderboard. If you pick a nickname, your nickname, a random player ID and your scores are stored online with our database provider, Supabase, and other players can see your nickname and best score.</p>
    <p class="pv">If you skip the nickname, nothing leaves this device. Your best score, distance, sound setting and nickname are also saved on this device.</p>
    <p class="pv">No ads, no accounts, no tracking. Full policy: darshan0298.github.io/jalpari/privacy-policy.html</p>
    <p class="pv">Questions? Use the developer contact on the Jalpari Google Play page.</p>
    <button class="pb" id="pvclose">Back</button>
  </div>
</section>

<section class="ov" id="go">''')
rep("function setOv(id){for(const o of ['menu','pz','go'])",
    "function setOv(id){for(const o of ['menu','pz','go','pv'])")

# --- native helpers: haptics, back button ---
rep("function vibrate(ms){try{navigator.vibrate&&navigator.vibrate(ms)}catch(e){}}",
    "const CAP=window.Capacitor,PL=(CAP&&CAP.Plugins)||{},NATIVE=!!(CAP&&CAP.isNativePlatform&&CAP.isNativePlatform());\n"
    "function vibrate(ms){\n"
    "  try{\n"
    "    if(NATIVE&&PL.Haptics){const p=PL.Haptics.impact({style:ms<20?'LIGHT':ms<50?'MEDIUM':'HEAVY'});if(p&&p.catch)p.catch(()=>{});return;}\n"
    "    navigator.vibrate&&navigator.vibrate(ms);\n"
    "  }catch(e){}\n"
    "}")
rep("  fish.dive=1.2;sfx.dive();",
    "  fish.dive=1.2;sfx.dive();vibrate(12);")
rep("$('snd').addEventListener('click',()=>{",
    "$('privacy').addEventListener('click',()=>setOv('pv'));\n"
    "$('pvclose').addEventListener('click',()=>setOv(state==='over'?'go':'menu'));\n"
    "function backButton(){\n"
    "  if(lbModal){lbClose();return;}\n"
    "  if($('pv').classList.contains('on')){setOv(state==='over'?'go':'menu');return;}\n"
    "  if(state==='play'){pause();return;}\n"
    "  if(state==='pause'){resume();return;}\n"
    "  if(state==='over'){state='menu';setOv('menu');return;}\n"
    "  if(PL.App&&PL.App.exitApp){const p=PL.App.exitApp();if(p&&p.catch)p.catch(()=>{});}\n"
    "}\n"
    "if(NATIVE&&PL.App&&PL.App.addListener){try{const p=PL.App.addListener('backButton',backButton);if(p&&p.catch)p.catch(()=>{});}catch(e){}}\n"
    "$('snd').addEventListener('click',()=>{")

# --- boot: no artifact hot-reload hooks in the app ---
rep("const hot=window.claude&&window.claude.hot;\nif(hot&&hot.snapshot)hot.snapshot(()=>({best,bestD}));\n", "")
rep("function boot(d){\n  if(d&&+d.best>best)best=+d.best;\n  if(d&&+d.bestD>bestD)bestD=+d.bestD;\n", "function boot(){\n")
rep("if(hot&&hot.ready)hot.ready(boot);else boot((hot&&hot.data)||{});", "boot();")

out.write_text(src, encoding="utf-8")
print("wrote", out, len(src), "bytes")
