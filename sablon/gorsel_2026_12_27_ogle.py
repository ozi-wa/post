import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-27"))  # CSS, WA, page, ek stiller
S=[
('hikaye-ipucu-bugun-dun','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:76px">Haberde<br><span class="red">“bugün”</span> yazdınız.<br>Okur onu<br>yarın okuyacak.</h1>'
 '<p style="font-size:38px;margin-top:30px">Arşivdeki haber, aramadan gelen okura <b>her gün “bugün” der.</b> Yılbaşından sonra “bu yıl” da yanlış yılı anlatır.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>“Bugün” yerine: “27 Aralık Pazar”</li><li><i>2</i>“Bu yıl / geçen yıl” yerine: “2026’da”</li><li><i>3</i>“Dün akşam” yerine: tarih + saat</li><li><i>4</i>Güncellediyseniz saatini yazın</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te haber sayfasındaki künye şeridi <span class="green">yayınlanma ve güncellenme saatini</span> gösterir.</div>'),
('hikaye-kampanya-son-pazar','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:82px">2026’nın<br><span class="red">son pazarı.</span></h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Yarın sabah yine aynı panelle mi başlıyorsunuz?</p>'
 '<ul style="margin-top:56px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>Link kaybı asla yaşamıyorsunuz</li><li><i>✓</i>1 ay kullanın</li><li><i>✓</i>Memnun kalmazsanız ödemeyin</li></ul>'
 '<div class="wa">'+WA+'0850 307 55 13</div><p style="text-align:center;font-size:36px;margin-top:26px;font-weight:800">WhatsApp’tan yazın 👆</p>'),
]
async def main():
    async with async_playwright() as p:
        exe='/usr/bin/google-chrome'
        b=await (p.chromium.launch(executable_path=exe) if os.path.exists(exe) else p.chromium.launch())
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        for n,s in S:
            await pg.set_content(page(s,1080,1920)); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
