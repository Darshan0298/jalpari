import asyncio, os, shutil, sys
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright
SETUP = """(() => { const J = window.__J; window.__GOD = true;
  J.start(); J.clearTq(); J.setUn({net:true,pike:true,eel:true,heron:true,whirl:true}); J.setMile(1e9); J.setDist(980);
  ['obs','items','herons','texts','parts','rips'].forEach(J.clear); J.setTimers(.5,.15,4.5,3.2,.5);
  const t=document.getElementById('toast'); t.style.display='none'; })()"""
FORCE = {  # frame -> js to add variety at known moments
  45: "(()=>{const J=window.__J,S=J.S;const n=J.makeObs('net');n.y=-40;J.push('obs',n);})()",
  150: "(()=>{const J=window.__J,S=J.S;J.push('items',{k:'pow',p:'rush',x:J.fish.x,y:-30,r:17*S,b:0});})()",
  300: "(()=>{const J=window.__J,S=J.S;for(let i=0;i<5;i++)J.push('items',{k:'gem',x:J.fish.x,y:-30-i*30*S,r:6.5*S,b:i});const n=J.makeObs('net');n.y=-60-120*S;J.push('obs',n);})()",
}
async def rec(name, vw, vh, frames):
    out = f'{ART}/frames-{name}'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx = await b.new_context(viewport={'width': vw//2, 'height': vh//2}, device_scale_factor=2)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(ART_URL+'harness-rec.html'); await pg.evaluate("document.fonts.ready")
        await pg.add_script_tag(path=ART+'/autopilot.js')
        await pg.evaluate("window.__step(2,16)"); await pg.evaluate(SETUP); await pg.wait_for_timeout(400)
        for i in range(frames):
            if i in FORCE: await pg.evaluate(FORCE[i])
            await pg.evaluate("window.__AI(); window.__J.clearTq(); window.__step(1, 1000/30)")
            await pg.screenshot(path=f'{out}/{i:04d}.jpg', type='jpeg', quality=90)
        print(name, 'frames', frames, 'errors', errs)
        await b.close()
async def main():
    await asyncio.gather(rec('landscape', 1920, 1080, 480), rec('portrait', 1080, 1620, 480))
asyncio.run(main())
