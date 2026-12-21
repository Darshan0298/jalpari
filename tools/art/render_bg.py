import asyncio, base64
import os
ART = os.path.dirname(os.path.abspath(__file__))
ART_URL = 'file://' + ART + '/'
CHROME = os.environ.get('CHROME_PATH', '/usr/bin/google-chrome')
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page()
        await pg.goto(ART_URL+'harness.html'); await pg.evaluate("document.fonts.ready")
        await pg.add_script_tag(path=ART+'/art.js')
        url = await pg.evaluate("ART.icon(1536,'bg')")
        open('icon-background-1536.png','wb').write(base64.b64decode(url.split(',')[1]))
        await b.close()
asyncio.run(main())
