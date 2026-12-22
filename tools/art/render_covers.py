import asyncio, base64
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(ART_URL+'harness.html'); await pg.evaluate("Promise.all([document.fonts.load('700 40px Fredoka'),document.fonts.load('400 40px Pacifico')])"); await pg.evaluate("document.fonts.ready")
        await pg.add_script_tag(path=ART+'/art.js')
        for name, expr in [('cover-landscape-1920x1080.png',"ART.cover(1920,1080,'land')"),('cover-portrait-800x1200.png',"ART.cover(800,1200,'port')"),
                           ('cover-square-800x800.png',"ART.cover(800,800,'square')"),('video-first-frame-portrait-1080x1620.png',"ART.cover(1080,1620,'port')")]:
            url = await pg.evaluate(expr); open(name,'wb').write(base64.b64decode(url.split(',')[1])); print('saved', name)
        print('errors', errs); await b.close()
asyncio.run(main())
