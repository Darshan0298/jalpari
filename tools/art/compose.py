import asyncio
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright
SHOTS=[('shot-dive','Tap to dive under nets'),('shot-combo','Chain pellets for ×8 combos'),('shot-heron','Dodge the heron’s strike'),
       ('shot-rush','The river keeps speeding up'),('shot-menu','Swim the endless river')]
TPL='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Fredoka;font-weight:700;src:url(__ART_URL__fonts/fredoka-latin-700-normal.woff2) format("woff2")}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden}
body{background:linear-gradient(160deg,#14ad9f 0%,#0b8584 45%,#0a5b63 100%);font-family:Fredoka,sans-serif;position:relative}
.arc{position:absolute;border:5px solid rgba(255,255,255,.08);border-radius:50%}
h1{position:absolute;left:60px;right:60px;top:0;height:290px;margin:0;display:flex;align-items:center;justify-content:center;text-align:center;
   color:#fff;font-weight:700;font-size:80px;line-height:1.05;text-shadow:0 5px 0 rgba(0,45,50,.35)}
img{position:absolute;left:90px;top:290px;width:900px;height:1600px;border-radius:46px;box-shadow:0 24px 60px rgba(0,30,35,.45),0 0 0 6px rgba(255,255,255,.85)}
</style></head><body>
<div class="arc" style="width:520px;height:520px;left:-180px;top:-200px"></div>
<div class="arc" style="width:380px;height:380px;right:-140px;top:60px"></div>
<h1>CAPTION</h1><img src="__ART_URL__SRC.png"></body></html>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
        for i,(src,cap) in enumerate(SHOTS,1):
            open(ART+'/compose.html','w').write(TPL.replace('CAPTION',cap).replace('SRC',src).replace('__ART_URL__',ART_URL))
            await pg.goto(ART_URL+'compose.html')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{ART}/screenshot-{i}.png')
            print('done',i)
        await b.close()
asyncio.run(main())
