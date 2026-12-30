import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-30"))  # CSS, WA, page, ek stiller
T=8
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-ilan-7-gun-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:80px">Resmî ilanda<br><span class="red">kişisel veri</span> var.<br>7 gün sonra<br>ne yapacaksınız?</h1>'
 '<p style="font-size:39px;margin-top:40px">1 Ocak 2027’de başlayan BİK kılavuzlarında, çoğu sitenin <b>henüz takvimine yazmadığı</b> bir kural var.</p>'
 '<p style="font-size:39px;margin-top:20px;font-weight:800">Unutmamak için <span class="green">4 adım.</span></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, ilan girerken açın →</p>'),
('karusel-ilan-7-gun-2','<span class="tag">KURAL</span><h2 style="font-size:64px;margin-top:40px">Ad, soyad, adres<br>geçen ilan<br><span class="red">sonsuza kadar<br>yayında kalmıyor.</span></h2>'
 '<div class="box" style="font-size:36px;margin-top:40px">Kişisel veri içeren ilan metni, yayımdan <span class="green">7 gün sonra</span> açıklama metniyle değiştirilir.</div>'
 '<p style="font-size:35px;margin-top:36px">İlanı yayımlamak işin yarısı. <b>Yedinci gün geri dönmek</b> artık işin öbür yarısı.</p>'
 '<p class="note">Kaynak: BİK uygulama kılavuzları, 1 Ocak 2027 (yeniankara.com.tr, 30.10.2026). Ayrıntıyı kılavuz metninden teyit edin.</p>'),
('karusel-ilan-7-gun-3','<span class="tag">ADIM 1</span>'
 +K(1,'Yayımladığınız an, 7. günü takvime yazın','“Haftaya bakarız” denen iş, haftaya unutulur. Yoğun gün, son dakika, nöbet… İlan arada kaybolur.','İlanı girerken tarihi hesaplayın; telefon takvimine ilan adıyla hatırlatma kurun.')
 +'<div class="box" style="font-size:33px;margin-top:46px">Örnek not:<br><span class="green">“İlan: ……… · Yayım: 4 Ocak · Değişim: 11 Ocak”</span></div>'),
('karusel-ilan-7-gun-4','<span class="tag">ADIM 2</span>'
 +K(2,'Değiştirecek kişiyi isimle belirleyin','“Biri yapar” demek, kimse yapmaz demek. Resmî ilanı kim giriyorsa sorumlusu belli olsun.','Bir sorumlu, bir yedek. İzin ve hafta sonu için kimin bakacağı yazılı dursun.')
 +'<div class="box" style="font-size:33px;margin-top:46px">Küçük ekip mi? Siz tek kişi misiniz?<br><span class="green">O zaman hatırlatma iki kanaldan:</span> takvim + haftalık kontrol.</div>'),
('karusel-ilan-7-gun-5','<span class="tag">ADIM 3</span>'
 +K(3,'Açıklama metni hazır dursun','Yedinci gün metin aramaya başlarsanız iş yine ertelenir.','Metni kılavuzdaki ifadeden alın, tek bir dosyada saklayın; kendi kafanızdan yazmayın.')
 +'<div class="box" style="font-size:32px;margin-top:40px"><b>Unutulan yerler:</b><br>☐ İlanın sosyal medya paylaşımı<br>☐ PDF ya da görsel olarak eklenen ilan<br>☐ Aynı ilanın girildiği ikinci haber</div>'),
('karusel-ilan-7-gun-6','<span class="tag">ADIM 4</span>'
 +K(4,'Haftada bir kez sorun: “7 günü geçen ilan var mı?”','Takvim kaçırabilir. Haftalık kontrol kaçırmaz.','Her pazartesi Resmî İlanlar sayfanızı tarihe göre açın, listeyi tek tek gözden geçirin.')
 +'<div class="box" style="font-size:32px;margin-top:40px"><b>Pazartesi listesi:</b><br>☐ Bu hafta kaç resmî ilan girdik?<br>☐ Hangilerinde kişisel veri var?<br>☐ 7. günü gelenler değiştirildi mi?<br>☐ Sorumlu ve yedek belli mi?</div>'),
('karusel-ilan-7-gun-7','<span class="tag">BUGÜN 30 ARALIK</span><h2 style="font-size:64px;margin-top:50px">Kural<br><span class="red">iki gün sonra</span><br>başlıyor.</h2>'
 '<p style="font-size:38px;margin-top:30px">Yılın ilk ilanı geldiğinde sistemi kurmaya çalışmayın. <b>Takvim, sorumlu, metin ve pazartesi listesi</b> bugün hazır olsun.</p>'
 '<div class="box" style="font-size:36px;margin-top:44px;text-align:center">Kaydedin.<br><span class="green">İlanı giren arkadaşınıza gönderin.</span></div>'),
('karusel-ilan-7-gun-8','<span class="tag">TELEKS’TE</span><h2 style="font-size:60px;margin-top:50px">2027 kuralları<br><span class="green">panelde hazır.</span></h2>'
 '<p style="font-size:35px">BİK’in 1 Ocak 2027 düzenlemesi için reklam alanları, künye alanı ve İLANBİS’e bildirilecek site haritası ile kategori adresleri panelde hazır gelir.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-kunye-2027','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:74px">Yeni yılın<br>ilk işi:<br><span class="red">künyenizi<br>açın.</span></h1>'
 '<p style="font-size:38px;margin-top:30px">Künye bir kez yazılır, yıllarca bakılmaz. <b>Değişen isim, telefon, adres orada kalır.</b></p>'
 '<ul style="margin-top:46px"><li><i>1</i>İsimler ve unvanlar bugün geçerli mi?</li><li><i>2</i>Telefonu arayın, e-postaya bir deneme yazın</li><li><i>3</i>Künye sayfasının adresi İLANBİS’teki kayıtla aynı mı?</li><li><i>4</i>Künye bağlantısı her sayfanın altında mı?</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te BİK 2027 için <span class="green">künye alanı panelde hazır;</span> künye sayfası Google’a da bildirilir.</div>'),
('hikaye-kampanya-2-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’ye<br><span class="red">2 gün</span> var.</h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Yeni yıla eski dertlerle<br>girmek zorunda değilsiniz.</p>'
 '<ul style="margin-top:56px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>Link kaybı asla yaşamıyorsunuz</li><li><i>✓</i>1 ay kullanın</li><li><i>✓</i>Memnun kalmazsanız ödemeyin</li></ul>'
 '<div class="wa">'+WA+'0850 307 55 13</div><p style="text-align:center;font-size:36px;margin-top:26px;font-weight:800">WhatsApp’tan yazın 👆</p>'),
]
async def main():
    async with async_playwright() as p:
        exe='/usr/bin/google-chrome'
        b=await (p.chromium.launch(executable_path=exe) if os.path.exists(exe) else p.chromium.launch())
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,(n,s) in enumerate(C,1):
            await pg.set_content(page(s,1080,1350,i,T)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}{n}.jpg',type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        for n,s in S:
            await pg.set_content(page(s,1080,1920)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
