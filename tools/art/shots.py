"""Stage real gameplay moments in the game and capture 900x1600 phone screenshots."""
import asyncio
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright

SETUP = """
(() => {
  const J = window.__J;
  J.start(); J.clearTq();
  J.setUn({net:true,pike:true,eel:true,heron:true,whirl:true}); J.setMile(1e9); J.setTimers(99,99,99,99,99);
  ['obs','items','herons','texts','parts','rips','pads'].forEach(J.clear);
  document.getElementById('toast').className='toast';
})()
"""

SCENES = {
# 1. dive under a net
'shot-dive': """
(() => {
  const J = window.__J, S = J.S, f = J.fish;
  J.setDist(1320); J.setScore(6240); J.setCombo(12);
  f.x = f.tx = 175; f.y = f.ty = 455; f.vx = 0; f.dive = 1.2; f.z = 1;
  const n = J.makeObs('net'); n.x0 = J.FX0 - 12; n.x1 = J.FX1 - J.FW * .28; n.h = 30 * S; n.x = (n.x0 + n.x1) / 2; n.y = 455 - 58; J.push('obs', n);
  for (let i = 0; i < 9; i++) J.push('parts', {k:'bub', x: 175 + (Math.random() - .5) * 26, y: 470 - i * 9, vx: 0, vy: -20, life: .5 + Math.random() * .4, max: .9, r: (1.6 + Math.random() * 2.2) * S});
  [330, 292, 254].forEach((y, i) => J.push('items', {k:'gem', x:175, y, r:6.5*S, b:i}));
  [[306, 250], [292, 216], [276, 182]].forEach(([x, y], i) => J.push('items', {k:'pellet', x, y, r:6*S, b:i}));
  const r = J.makeObs('rock'); r.x = 92; r.y = 170; r.r = 26 * S; J.push('obs', r);
  const l = J.makeObs('log'); l.x = J.FX1 - l.hl * .7; l.y = 110; l.a = -.1; l.va = 0; l.vx = 0; J.push('obs', l);
  J.push('pads', {x: J.FX1 - 30, y: 580, r: 30 * S, rot: 1.4, vr: 0, fl: true});
})()
""",
# 2. pellet combo
'shot-combo': """
(() => {
  const J = window.__J, S = J.S, f = J.fish;
  J.setDist(640); J.setScore(2480); J.setCombo(30);
  f.x = f.tx = 168; f.y = f.ty = 470; f.vx = 120;
  const pts = [[185, 418], [200, 383], [209, 348], [211, 313], [206, 278], [196, 243], [184, 208]];
  pts.forEach(([x, y], i) => J.push('items', {k:'pellet', x, y: y + 30, r: 6*S, b: i}));
  J.push('texts', {x: 170, y: 420, s: '+40', col: '#fff3c4', big: false, life: .8, max: .95});
  J.push('texts', {x: 180, y: 392, s: '×4 combo!', col: '#ffc83d', big: true, life: .7, max: .95});
  const r = J.makeObs('rock'); r.x = 70; r.y = 270; r.r = 30 * S; J.push('obs', r);
  const r2 = J.makeObs('rock'); r2.x = 298; r2.y = 525; r2.r = 22 * S; J.push('obs', r2);
  const l = J.makeObs('log'); l.x = J.FX1 - l.hl * .75; l.y = 120; l.a = -.15; l.va = 0; l.vx = 0; J.push('obs', l);
  J.push('pads', {x: J.FX0 + 30, y: 470, r: 28 * S, rot: 2.1, vr: 0, fl: true});
  J.push('items', {k:'pow', p:'shield', x: 110, y: 120, r: 17 * S, b: 0});
})()
""",
# 3. heron strike
'shot-heron': """
(() => {
  const J = window.__J, S = J.S, f = J.fish;
  J.setDist(1180); J.setScore(5310); J.setCombo(9);
  f.x = f.tx = 262; f.y = f.ty = 476; f.vx = 260;
  J.push('herons', {x: 150, y: 448, r: 52 * S, t: .9, warn: 1.25, hit: false});
  [[300, 360], [300, 326], [300, 292]].forEach(([x, y], i) => J.push('items', {k:'pellet', x, y, r: 6*S, b: i}));
  const r = J.makeObs('rock'); r.x = 92; r.y = 150; r.r = 32 * S; J.push('obs', r);
  const p = J.makeObs('pike'); p.warn = 0; p.x = 230; p.y = 175; p.vx = 20; p.ang = Math.PI / 2; J.push('obs', p);
  J.push('pads', {x: J.FX1 - 26, y: 610, r: 26 * S, rot: .4, vr: 0, fl: false});
})()
""",
# 4. high speed: tide rush, whirlpool, eel
'shot-rush': """
(() => {
  const J = window.__J, S = J.S, f = J.fish;
  J.setDist(3240); J.setScore(18450); J.setCombo(58);
  f.x = f.tx = 200; f.y = f.ty = 470; f.vx = 60; f.rush = 2.6;
  const w = J.makeObs('whirl'); w.x = 96; w.y = 250; w.R = 60 * S; J.push('obs', w);
  const e = J.makeObs('eel'); e.dir = -1; e.x = 260; e.y = 360; e.vx = -100 * S; J.push('obs', e);
  const r = J.makeObs('rock'); r.x = 280; r.y = 120; r.r = 26 * S; J.push('obs', r);
  [[205, 330], [212, 296], [216, 262], [214, 228]].forEach(([x, y], i) => J.push('items', {k:'pellet', x, y, r: 6*S, b: i}));
  J.push('texts', {x: 200, y: 418, s: 'Tide rush!', col: '#c8fffb', big: true, life: .75, max: .95});
})()
"""
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for name, scene in list(SCENES.items()) + [('shot-menu', None)]:
            ctx = await b.new_context(viewport={'width': 360, 'height': 640}, device_scale_factor=2.5, has_touch=True)
            pg = await ctx.new_page()
            errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(ART_URL+'harness.html')
            await pg.evaluate("document.fonts.ready")
            await pg.evaluate("window.__step(2,16)")
            if scene:
                await pg.evaluate(SETUP)
                await pg.evaluate(scene)
                await pg.evaluate("window.__step(6,16)")
            else:
                await pg.evaluate("window.__step(90,16)")
            await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{name}.png')
            print(name, errs)
            await ctx.close()
        await b.close()

asyncio.run(main())
