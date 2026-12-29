import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-29"))  # CSS, WA, page, ek stiller
T=8
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-yil-sonu-derleme-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:78px">“2026’da<br>şehrimizde<br>neler oldu?”<br><span class="red">Bu haberi<br>herkes yazacak.</span></h1>'
 '<p style="font-size:39px;margin-top:40px">Çoğu site 31 Aralık gecesi aceleyle <b>12 başlığı alt alta dizer.</b> Okur bir kez bakar, çıkar.</p>'
 '<p style="font-size:39px;margin-top:20px;font-weight:800">Okunan yıl sonu derlemesi için <span class="green">6 adım.</span></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, bugün başlayın →</p>'),
('karusel-yil-sonu-derleme-2','<span class="tag">ADIM 1–2</span>'
 +K(1,'Hafızadan değil, arşivden başlayın','Aklınızda kalan olaylar, okurun en çok okuduğu haberlerle aynı olmayabilir.','Çok okunanları 30 gün / tüm zamanlar diye açın; yılın listesini oradan çıkarın.')
 +K(2,'Ay ay tek olay, tek cümle','12 uzun paragraf yerine her aya bir olay ve bir cümle. Okur yılı 1 dakikada gözden geçirsin.','“Ocak: …” “Şubat: …” diye kısa ara başlık kullanın.')),
('karusel-yil-sonu-derleme-3','<span class="tag">ADIM 3</span>'
 +K(3,'Her maddeden kendi haberinize bağlantı verin','Derleme, yılın haberlerinize açılan kapı olsun. Okur merak ettiğine dokunsun, sitede kalsın.','Her cümleye o olayı ilk verdiğiniz haberin linkini koyun.')
 +'<div class="box" style="font-size:34px;margin-top:46px">Bir derleme haberi =<br><span class="green">12 eski haberinize yeniden okur.</span></div>'),
('karusel-yil-sonu-derleme-4','<span class="tag">ADIM 4</span>'
 +K(4,'“Peki sonra ne oldu?” satırını ekleyin','Yıl içinde başlayıp yarım kalan hikâyeler: açılmayan yol, biten ihale, süren dava. Okur en çok bunu merak eder.','Her maddenin altına bugünkü son durumu tek satırla yazın.')
 +'<div class="box" style="font-size:33px;margin-top:46px">Bu satır derlemeyi <b>kopya listeden</b> çıkarır,<br><span class="green">yeni bilgi</span> yapar.</div>'),
('karusel-yil-sonu-derleme-5','<span class="tag">ADIM 5</span>'
 +K(5,'Şehrin sesini katın','Esnaf, muhtar, öğrenci, emekli: “2026 sizin için nasıl geçti?” sorusuna 3–5 kısa cevap.','Bugün sahaya çıkın ya da telefonla sorun; kendi fotoğrafınızı çekin.')
 +'<div class="box" style="font-size:33px;margin-top:46px">Başka sitenin derlemesinde<br><span class="red">bu sesler olmaz.</span><br>Sizinkini farklı yapan bu.</div>'),
('karusel-yil-sonu-derleme-6','<span class="tag">ADIM 6</span>'
 +K(6,'Bugün yazın, saatini kurun','31 Aralık gecesi son dakikayla uğraşırken derleme yazılmaz.','Haberi bugün bitirin, yayın saatini planlayın; gece nöbetine boş masayla girin.')
 +'<div class="box" style="font-size:32px;margin-top:40px"><b>Başlık için:</b><br>☐ Yıl ve şehir adı başlıkta mı?<br>☐ Kendi fotoğrafınız var mı?<br>☐ Her maddede link var mı?<br>☐ “Son durum” satırları yazıldı mı?</div>'),
('karusel-yil-sonu-derleme-7','<span class="tag">ŞEHRİN DİĞER SİTESİ</span><h2 style="font-size:62px;margin-top:50px">O da yazacak.<br><span class="red">Muhtemelen<br>gece yarısı,<br>aceleyle.</span></h2>'
 '<p style="font-size:38px;margin-top:30px">Siz bugün başlarsanız 1 Ocak sabahı okurun açtığı derleme <b>sizinki olur.</b></p>'
 '<div class="box" style="font-size:36px;margin-top:44px;text-align:center">Kaydedin.<br><span class="green">Bugün 1 saat ayırın.</span></div>'),
('karusel-yil-sonu-derleme-8','<span class="tag">TELEKS’TE</span><h2 style="font-size:60px;margin-top:50px">Arşiv hazır,<br><span class="green">saat kurulu.</span></h2>'
 '<p style="font-size:35px">Çok Okunanlar’ı 24 saat, 7 gün, 30 gün ya da tüm zamanlar diye görürsünüz; haberi planlı yayına alırsınız; ilgili haber kutuları okuru arşivinize taşır.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-kutlama-mesajlari','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:74px">1 Ocak sabahı<br><span class="red">20 kutlama<br>mesajı</span> geldi.<br>20 haber mi?</h1>'
 '<p style="font-size:38px;margin-top:30px">Ana sayfa aynı fotoğrafla, aynı cümleyle dolar. <b>Okur hiçbirine dokunmaz.</b></p>'
 '<ul style="margin-top:46px"><li><i>1</i>Tek derleme haber yapın, başlıkta şehir adı</li><li><i>2</i>Her mesajdan tek cümle, kimin söylediğiyle</li><li><i>3</i>Bülteni olduğu gibi basmayın</li><li><i>4</i>Gün içinde gelen yeni mesajı aynı habere ekleyin</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te aynı gün aynı konuda haber girerken <span class="green">“benzer haber” uyarısı</span> güncellemeyi önerir.</div>'),
('hikaye-kampanya-3-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’ye<br><span class="red">3 gün</span> var.</h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Paneli değiştirmek için<br>“uygun zaman” bekliyorsanız,<br>o zaman bu.</p>'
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
