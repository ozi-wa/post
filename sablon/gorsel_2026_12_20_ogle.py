import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-20/'
os.makedirs(OUT,exist_ok=True)
CSS+='''
.lbl{display:inline-block;border:3px solid #ffb020;color:#ffb020;font-weight:900;font-size:26px;letter-spacing:3px;padding:6px 16px;border-radius:10px}
'''
S=[
('hikaye-ipucu-sponsorlu-haber','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:80px">Tanıtım yazısını<br><span class="red">haber gibi mi</span><br>yayınlıyorsunuz?</h1>'
 '<p style="font-size:38px;margin-top:34px">Para alınan içerik, okurdan da Google’dan da saklanmamalı.</p>'
 '<ul style="margin-top:50px"><li><i>1</i><span>Başlığın üstünde açıkça yazsın: <span class="lbl">TANITIM</span></span></li>'
 '<li><i>2</i>Yazıdaki firma linkine rel="sponsored" ekleyin; Google ücretli linklerin işaretlenmesini istiyor</li>'
 '<li><i>3</i>Haber akışında, son dakikanın arasında haber kılığında durmasın</li>'
 '<li><i>4</i>Reklam işaretleme BİK teknik kurallarında da var; ayrıntı tebliğde</li></ul>'
 '<div class="box" style="margin-top:0;font-size:33px;text-align:center">Teleks’te “Tanıtım” kategorisi: okura etiket gösterir, Google’a <span class="green">sponsorlu</span> bildirir, Haberler site haritasına girmez.</div>'),
('hikaye-kampanya-pazartesi','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:84px">Yarın sabah<br>yine <span class="red">aynı panele</span><br>mi açılacaksınız?</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Yeni haftayı yeni siteyle açın. Kararı&nbsp;1&nbsp;ay sonra verin.</p>'
 '<ul style="margin-top:56px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>Link kaybı asla yaşamıyorsunuz</li><li><i>✓</i>1 ay kullanın</li><li><i>✓</i>Memnun kalmazsanız ödemeyin</li></ul>'
 '<div class="wa">'+WA+'0850 307 55 13</div><p style="text-align:center;font-size:36px;margin-top:26px;font-weight:800">WhatsApp’tan yazın 👆</p>'),
]
async def main():
    async with async_playwright() as p:
        exe='/usr/bin/google-chrome'
        b=await (p.chromium.launch(executable_path=exe) if os.path.exists(exe) else p.chromium.launch())
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,s in S:
            await pg.set_content(page(s,1080,1920)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
