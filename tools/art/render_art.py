import asyncio, base64, sys
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page(viewport={'width':400,'height':700})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(ART_URL+'harness.html')
        await pg.evaluate("Promise.all([document.fonts.load('700 40px Fredoka'),document.fonts.load('400 40px Pacifico')])")
        await pg.evaluate("document.fonts.ready")
        await pg.add_script_tag(path=ART+'/art.js')
        jobs = {'icon-only.png':"ART.icon(1024,'full')",'icon-foreground.png':"ART.icon(1024,'fg')",'icon-background.png':"ART.icon(1024,'bg')",
                'store-icon-512.png':"ART.icon(512,'full')",'feature-graphic-1024x500.png':"ART.feature()",'splash.png':"ART.splash(2732)"}
        for name,expr in jobs.items():
            url = await pg.evaluate(expr)
            open(name,'wb').write(base64.b64decode(url.split(',')[1]))
            print('saved', name)
        print('errors', errs)
        await b.close()
asyncio.run(main())
