"""Make single-file web-portal builds of Jalpari.

usage: make_portal_build.py <web jalpari.html> <fonts dir> <out.html> [--crazygames]
"""
import sys, pathlib, base64

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
fonts = pathlib.Path(sys.argv[2])
out = pathlib.Path(sys.argv[3])
CG = "--crazygames" in sys.argv

def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        raise SystemExit(f"expected {count} match(es), found {n}: {old[:80]!r}")
    src = src.replace(old, new)

# ---- head: fonts inline, SDK tag, no artifact-only tags ----
faces = []
for w in (400, 500, 600, 700):
    b64 = base64.b64encode((fonts / f"fredoka-latin-{w}-normal.woff2").read_bytes()).decode()
    faces.append(f'@font-face{{font-family:Fredoka;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64}) format("woff2")}}')
start = src.index('<meta name="claude:search"')
end = src.index('<style>', start)
head = '<style>\n' + '\n'.join(faces) + '\n</style>\n'
if CG:
    head = '<script src="https://sdk.crazygames.com/crazygames-sdk-v3.js"></script>\n' + head
src = src[:start] + head + src[end:]

# ---- menu hint fits the device; layout for short 16:9 frames ----
rep('<p class="hint">On a computer: move the mouse to steer, click or press Space to dive.</p>',
    '<p class="hint" id="hint">Move the mouse to steer. Click or press Space to dive.</p>')
rep('.stats span{font-size:13px;color:#4c6d70}',
    '.stats span{font-size:13px;color:#4c6d70}\n'
    '@media (min-aspect-ratio:1/1) and (min-width:700px){.ov{place-items:center end;padding-right:max(4vw,16px);background:linear-gradient(90deg,rgba(6,46,51,0) 45%,rgba(6,46,51,.45))}.card{width:min(420px,46vw)}}\n'
    '@media (max-height:620px){.card{padding:14px 18px 12px;border-radius:22px}h1{font-size:38px}h2{font-size:24px;margin-bottom:6px}.deva{margin:0 0 4px!important;font-size:18px}.card p{margin:0 0 8px;font-size:14px}.how{gap:4px;margin-bottom:10px}.how li{font-size:13.5px;gap:10px}.how canvas{width:30px;height:30px}.pb{min-height:46px;font-size:20px}.hint{margin-top:6px!important;font-size:13px}.big{font-size:44px}.stats{margin:8px 0 10px;gap:6px}.stats b{font-size:19px}.stats div{padding:4px 8px}.pb.alt{margin-top:8px}}')

# ---- storage + mute + SDK wrapper ----
rep("const store={get(k,d){try{const v=localStorage.getItem(k);return v==null?d:v}catch(e){return d}},set(k,v){try{localStorage.setItem(k,String(v))}catch(e){}}};",
    "const CG={sdk:null,env:'disabled',muted:false,data:false,playing:false};\n"
    "const cgOn=()=>!!CG.sdk&&(CG.env==='local'||CG.env==='crazygames');\n"
    "function cgCall(f){if(!cgOn())return;try{f(CG.sdk)}catch(e){}}\n"
    "const store={\n"
    "  get(k,d){if(CG.data){try{const v=CG.sdk.data.getItem(k);return v==null?d:v}catch(e){}}try{const v=localStorage.getItem(k);return v==null?d:v}catch(e){return d}},\n"
    "  set(k,v){if(CG.data){try{CG.sdk.data.setItem(k,String(v));return}catch(e){}}try{localStorage.setItem(k,String(v))}catch(e){}}\n"
    "};")
rep("const mult=()=>Math.min(8,1+Math.floor(combo/8));",
    "const mult=()=>Math.min(8,1+Math.floor(combo/8));\nconst isMuted=()=>muted||CG.muted;\nfunction applyGain(){if(master)master.gain.value=isMuted()?0:.55;}")
rep("ac=new AC();master=ac.createGain();master.gain.value=muted?0:.55;",
    "ac=new AC();master=ac.createGain();master.gain.value=isMuted()?0:.55;")
rep("  if(!ac||muted)return;\n  const t=ac.currentTime+(delay||0),o=ac.createOscillator()",
    "  if(!ac||isMuted())return;\n  const t=ac.currentTime+(delay||0),o=ac.createOscillator()")
rep("  if(!ac||muted||!nbuf)return;", "  if(!ac||isMuted()||!nbuf)return;")
rep("function setSoundIcon(){$('snd').innerHTML=muted?ICON_OFF:ICON_ON;}",
    "function setSoundIcon(){$('snd').innerHTML=isMuted()?ICON_OFF:ICON_ON;}")
rep("  audioInit();if(master)master.gain.value=muted?0:.55;setSoundIcon();",
    "  audioInit();applyGain();setSoundIcon();")

# ---- gameplay start / stop events ----
if CG:
    rep("const LB_ON=!!(LB_CFG.url&&LB_CFG.key&&!LB_CFG.off);", "const LB_ON=false;")
rep("function pause(){\n  if(state!=='play')return;\n  state='pause';setOv('pz');",
    "function gpStart(){if(!CG.playing){CG.playing=true;cgCall(s=>s.game.gameplayStart());}}\n"
    "function gpStop(){if(CG.playing){CG.playing=false;cgCall(s=>s.game.gameplayStop());}}\n"
    "function pause(auto){\n  if(state!=='play')return;\n  state='pause';setOv('pz');if(auto!==true)gpStop();")
rep("  state='play';setOv(null);last=performance.now();\n  if(ac)ac.resume().catch(()=>{});",
    "  state='play';setOv(null);last=performance.now();gpStart();\n  if(ac)ac.resume().catch(()=>{});")
rep("  setOv(null);hud.classList.add('on');\n  queueToast('Swim, Dottie!','Drag to steer · tap to dive');",
    "  setOv(null);hud.classList.add('on');gpStart();\n  queueToast('Swim, Dottie!',TOUCH?'Drag to steer · tap to dive':'Mouse to steer · click to dive');")
rep("  state='over';ts=1;\n  const s=Math.floor(score),nb=s>best;\n  if(nb){best=s;store.set('jalpari.best',best);}",
    "  state='over';ts=1;gpStop();\n  const s=Math.floor(score),nb=s>best,prevBest=best;\n  if(nb){best=s;store.set('jalpari.best',best);if(prevBest>0)cgCall(x=>x.game.happytime());}")
# focus loss: pause the game but leave the platform's gameplay state alone
rep("addEventListener('blur',()=>{for(const k in keys)keys[k]=false;pause();});\ndocument.addEventListener('visibilitychange',()=>{if(document.hidden)pause();});",
    "addEventListener('blur',()=>{for(const k in keys)keys[k]=false;pause(true);});\ndocument.addEventListener('visibilitychange',()=>{if(document.hidden)pause(true);});")
rep("$('pause').addEventListener('click',()=>{audioInit();pause();});",
    "$('pause').addEventListener('click',()=>{audioInit();pause(false);});")
rep("  if(k==='Escape'||k==='p'){if(state==='play')pause();else if(state==='pause')resume();return;}",
    "  if(k==='Escape'||k==='p'){if(state==='play')pause(false);else if(state==='pause')resume();return;}")

# ---- menu koi swims beside the card on wide screens ----
rep("  if(state==='menu'||state==='over'){fish.tx=W/2+Math.sin(time*.7)*FW*.25;fish.ty=H*.4+Math.sin(time*1.1)*H*.04;}",
    "  if(state==='menu'||state==='over'){const wide=W>=700&&W>=H;fish.tx=(wide?FX0+FW*.34:W/2)+Math.sin(time*.7)*FW*(wide?.16:.25);fish.ty=(wide?H*.55:H*.4)+Math.sin(time*1.1)*H*.04;}")

# ---- boot: SDK init, saved data, loading events ----
rep("const hot=window.claude&&window.claude.hot;\nif(hot&&hot.snapshot)hot.snapshot(()=>({best,bestD}));\n", "")
rep("function boot(d){\n  if(d&&+d.best>best)best=+d.best;\n  if(d&&+d.bestD>bestD)bestD=+d.bestD;\n",
    "const TOUCH=!!(window.matchMedia&&matchMedia('(pointer: coarse)').matches);\n"
    "async function cgInit(){\n"
    "  const s=window.CrazyGames&&window.CrazyGames.SDK;if(!s)return;\n"
    "  try{await s.init();}catch(e){return;}\n"
    "  CG.sdk=s;CG.env=s.environment;\n"
    "  if(!cgOn())return;\n"
    "  cgCall(x=>x.game.loadingStart());\n"
    "  try{s.data.getItem('jalpari.best');CG.data=true;}catch(e){CG.data=false;}\n"
    "  if(CG.data){\n"
    "    for(const k of ['jalpari.best','jalpari.dist','jalpari.muted']){try{const v=localStorage.getItem(k);if(v!=null&&s.data.getItem(k)==null)s.data.setItem(k,v);}catch(e){}}\n"
    "    best=+store.get('jalpari.best',0)||0;bestD=+store.get('jalpari.dist',0)||0;muted=store.get('jalpari.muted','0')==='1';\n"
    "  }\n"
    "  try{CG.muted=!!(s.game.settings&&s.game.settings.muteAudio);s.game.addSettingsChangeListener(st=>{CG.muted=!!(st&&st.muteAudio);applyGain();setSoundIcon();});}catch(e){}\n"
    "  applyGain();setSoundIcon();updateMenuBest();\n"
    "  const done=()=>cgCall(x=>x.game.loadingStop());\n"
    "  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(done,done);else done();\n"
    "}\n"
    "function boot(){\n"
    "  if(TOUCH)$('hint').textContent='Tip: a quick tap dives. Press and drag to steer.';\n")
rep("if(hot&&hot.ready)hot.ready(boot);else boot((hot&&hot.data)||{});", "boot();cgInit();")

title = "Jalpari"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(src, encoding="utf-8")
print("wrote", out, f"{len(src)/1024:.0f} KB", "(CrazyGames SDK)" if CG else "(no SDK)")
