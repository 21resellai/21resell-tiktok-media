import glob,asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1080})
        import os; os.makedirs('png8',exist_ok=True)
        for f in sorted(glob.glob('svg8/*.svg')):
            html=f'<html><head><style>@font-face{{font-family:Poppins;font-weight:500;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf)}}@font-face{{font-family:Poppins;font-weight:700;src:url(file:///usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf)}}body{{margin:0}}</style></head><body>{open(f).read()}</body></html>'
            open('/tmp/a.html','w').write(html); await pg.goto('file:///tmp/a.html'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f.replace('svg8/','png8/').replace('.svg','.png'))
        await b.close()
asyncio.run(main())
