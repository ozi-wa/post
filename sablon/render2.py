import sys, asyncio, subprocess, os
from playwright.async_api import async_playwright
import json
FPS=30
HTML=sys.argv[1]
SCENES=json.loads(sys.argv[2])
which=[int(x) for x in sys.argv[3:]] or range(len(SCENES))
PFX=HTML.split('.')[0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/post/sablon/'+HTML+''); await pg.wait_for_timeout(400)
        for i in which:
            a,e=SCENES[i]; n=round((e-a)*FPS); tmp=f'{PFX}_sc{i}.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',
                '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-f','mp4',tmp],stdin=subprocess.PIPE)
            for k in range(n):
                t=a+(k+0.5)/FPS if False else a+k/FPS
                await pg.evaluate(f'render({t})')
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); rc=ff.wait()
            if rc==0: os.replace(tmp,f'{PFX}_sc{i}.mp4'); print('scene',i,'ok',n)
            else: print('scene',i,'FAILED')
        await b.close()
asyncio.run(main())
