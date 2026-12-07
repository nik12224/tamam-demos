# Картинка превью 1200x630 для WhatsApp/Telegram: python3 .github/tools/og-shot.py <папка> [<папка> ...] -> <папка>/og.jpg
import sys, asyncio
from playwright.async_api import async_playwright
import os
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pages=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for d in pages:
            pg=await b.new_page(viewport={'width':1200,'height':630}, device_scale_factor=1)
            await pg.goto(f'file://{root}/{d}/index.html')
            await pg.wait_for_timeout(3500)
            # hide cookie bars / floating widgets
            await pg.add_style_tag(content='#ck,.ck,.fab,.dock,.studio,.nudge,.scroll,[class*=cookie],[id*=cookie]{display:none!important}')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{root}/{d}/og.jpg', type='jpeg', quality=82)
            await pg.close()
        await b.close()
asyncio.run(main())
