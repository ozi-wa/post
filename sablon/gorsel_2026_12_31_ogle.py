import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-31"))  # CSS, WA, page, ek stiller
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-tasima-kontrol-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:78px">2027’de paneli<br>değiştirecek<br>misiniz?<br><span class="red">Arşiviniz yolda<br>kaybolmasın.</span></h1>'
 '<p style="font-size:39px;margin-top:40px">“Taşıdık, trafik düştü” hikâyelerinin çoğu aynı yerden çıkar: <b>eski haberler yeni sitede bulunamaz.</b></p>'
 '<p style="font-size:39px;margin-top:20px;font-weight:800">Taşıma gününden önce <span class="green">6 kontrol.</span></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:36px">🔖 Kaydedin, taşıma günü açın →</p>'),
('karusel-tasima-kontrol-2','<span class="tag">KONTROL 1–2</span>'
 +K(1,'Eski adres listesini şimdi indirin','Taşımadan sonra eski panele girebileceğiniz garanti değil.','Site haritasını, Search Console’daki sayfa listesini ve en çok okunan haberleri bugün bir dosyaya alın.')
 +K(2,'Rastgele 20 eski linki seçin','Google’daki, WhatsApp gruplarındaki, başka sitelerdeki her eski link hâlâ birinin elinde.','Taşıma günü bu 20 linki yeni sitede tek tek açın. Hepsi aynı habere çıkmalı.')),
('karusel-tasima-kontrol-3','<span class="tag">KONTROL 3–4</span>'
 +K(3,'Eski haberin tarihi bugüne dönmesin','Yayın tarihi taşınmazsa 2019’daki haber “bugün” yayınlanmış görünür.','5 yıllık bir haberi açın: tarih, saat, güncellenme bilgisi doğru mu?')
 +K(4,'Görsel, yazar, kategori gelmiş mi?','Metin taşınır ama görsel boş kutu kalır, yazar “admin” olur, kategori karışır.','Her kategoriden birer eski haber açın; görsel, imza ve kategori yerinde mi bakın.')),
('karusel-tasima-kontrol-4','<span class="tag">KONTROL 5</span>'
 +K(5,'Kodlar yeni sitede yerinde mi?','Siteyi taşıdınız, ölçümü taşımayı unuttunuz: trafik “düştü” sanırsınız.','Taşıma günü tek tek kontrol edin:')
 +'<div class="box" style="font-size:33px;margin-top:40px">☐ BİK Analitik kodu<br>☐ Google Analytics / ölçüm kodu<br>☐ ads.txt dosyası ve reklam kodları<br>☐ Search Console doğrulaması<br>☐ Google Haberler site haritası</div>'),
('karusel-tasima-kontrol-5','<span class="tag">KONTROL 6</span>'
 +K(6,'Taşıma gününü haber takvimine göre seçin','Seçim gecesi, maç akşamı, büyük bir olayın ertesi günü taşıma yapılmaz.','Sakin bir gün seçin, eski sitenin tam yedeği sizde kalsın.')
 +'<div class="box" style="font-size:33px;margin-top:40px"><b>Taşımadan sonraki ilk hafta:</b><br>☐ Search Console’da “bulunamadı” (404) sayısına her gün bakın<br>☐ Artış varsa: hangi eski adres kaçmış?<br>☐ 20 linki bir kez daha deneyin</div>'),
('karusel-tasima-kontrol-6','<span class="tag">ÖZETLE</span><h2 style="font-size:62px;margin-top:50px">Trafik<br>taşımada değil,<br><span class="red">kontrol edilmeyen<br>linkte</span> kaybolur.</h2>'
 '<p style="font-size:37px;margin-top:30px">Paneli değiştirmek korkulacak iş değil. <b>Listesiz taşımak</b> korkulacak iş.</p>'
 '<div class="box" style="font-size:36px;margin-top:44px;text-align:center">Kaydedin.<br><span class="green">Taşımayı konuşan arkadaşınıza gönderin.</span></div>'),
('karusel-tasima-kontrol-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:60px;margin-top:50px">Taşımayı<br><span class="green">biz yapıyoruz.</span></h2>'
 '<p style="font-size:36px">İçerikleriniz ücretsiz taşınır, ayarlar yapılır. <b>Link kaybı asla yaşamıyorsunuz.</b></p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-panel-sifre','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:72px">Yeni yıl.<br>Panelinize<br><span class="red">kimler hâlâ<br>girebiliyor?</span></h1>'
 '<p style="font-size:38px;margin-top:30px">Ayrılan muhabir, stajyer, eski ajans… <b>Hesapları açık kalır, şifre yıllarca aynı kalır.</b></p>'
 '<ul style="margin-top:46px"><li><i>1</i>Kullanıcı listesini açın, ayrılanları kapatın</li><li><i>2</i>Ortak kullanılan şifre varsa bugün değiştirin</li><li><i>3</i>Herkes yalnızca işine yetecek yetkide mi?</li><li><i>4</i>Yönetici hesaplarında iki adımlı doğrulama açık mı?</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks panelinde <span class="green">iki adımlı doğrulama</span> var. Bu gece 2 dakikanızı alır.</div>'),
('hikaye-kampanya-yilbasi','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:84px">Bu gece<br><span class="red">2026 bitiyor.</span></h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Kararı bu gece vermeyin.<br>1 ay sonra verin.</p>'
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
