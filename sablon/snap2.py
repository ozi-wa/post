import sys, asyncio
from playwright.async_api import async_playwright
from PIL import Image
html=sys.argv[1]; times=[float(x) for x in sys.argv[2:]]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto(f'file:///home/claude/post/sablon/{html}'); await pg.wait_for_timeout(500)
        ims=[]
        for t in times:
            await pg.evaluate(f'render({t})')
            f=f'/home/claude/post/sablon/sn_{html}_{t:05.2f}.jpg'
            await pg.screenshot(path=f,type='jpeg',quality=85); ims.append(Image.open(f).resize((360,640)))
        s=Image.new('RGB',(360*len(ims),640));[s.paste(im,(i*360,0)) for i,im in enumerate(ims)];s.save(f'/home/claude/post/sablon/sheet_{html}.jpg')
        await b.close()
asyncio.run(main())
