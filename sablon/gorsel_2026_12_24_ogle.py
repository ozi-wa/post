import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-24"))  # CSS, WA, page, ek stiller
T=8
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-yilbasi-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:84px">31 Aralık gecesi<br>saat 23:50.<br><span class="red">Siteniz<br>kimin elinde?</span></h1>'
 '<p style="font-size:40px;margin-top:40px">Herkes kutlamada. Son dakika ise <b>tatil tanımıyor.</b> Yılbaşı nöbetine girmeden önce 6 hazırlık.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, 31 Aralık sabahı açın →</p>'),
('karusel-yilbasi-2','<span class="tag">HAZIRLIK · 1</span>'
 +K(1,'Derlemeleri bugünden yazın','“Şehrimizde 2026” gibi yıl sonu haberleri son güne bırakılınca aceleye gelir. Bu hafta yazın, 31 Aralık sabahına planlayın.','Ay ay bir olay seçin; eski haberlerinize bağlantı verin.')+'<div class="calc" style="font-size:36px">Ocak: <u></u><br>Şubat: <u></u><br>Mart: <u></u><br>… Aralık: <u></u></div>'+'<p class="note">Her ay için tek olay, tek paragraf, eski habere bir bağlantı. Okur derlemeden eski haberlere de geçer.</p>'),
('karusel-yilbasi-3','<span class="tag">HAZIRLIK · 2–3</span>'
 +K(2,'Nöbetçiyi ismen belirleyin','“Kim müsaitse girer” planı, gece 02:00’de kimsenin girmemesi demektir. Saat saat bir isim, bir de yedek isim yazın.','Nöbet listesini ekibin WhatsApp grubuna sabitleyin.')
 +K(3,'Herkes kendi hesabıyla girsin','Tek şifreyi yarım ekip kullanıyorsa, gece yanlış giden haberi kimin girdiğini bilemezsiniz.','Paylaşılan şifreyi bu hafta değiştirin.')),
('karusel-yilbasi-4','<span class="tag">HAZIRLIK · 4</span>'
 +K(4,'Son dakika kalıbını hazırlayın','Gece olay olduğunda ilk 10 dakika her şeydir. Başlık kalıbı, “nerede / ne zaman / kaynak” satırı ve “gelişmeler eklenecek” notu hazır dursun.','İlk bilgiyi kısa girin, sonra canlı haberle güncelleyin.')+'<div class="calc" style="font-size:34px;line-height:1.5"><span class="red">SON DAKİKA</span> · [İlçe]’de [olay]<br>Nerede: <u></u> · Saat: <u></u><br>Kaynak: <u></u><br><span class="green">Gelişmeler haberimize eklenecek.</span></div>'+'<p class="note">Teyitsiz bilgiyi kalıp yüzünden girmeyin: kaynak satırı boşsa haber bekler.</p>'),
('karusel-yilbasi-5','<span class="tag">HAZIRLIK · 5</span>'
 +K(5,'Manşeti gece kendi hâline bırakmayın','Gece akan ajans haberleri, sabah için seçtiğiniz özel haberi aşağı itebilir. 1 Ocak sabahı okur ilk neyi görecek, siz karar verin.','Sabah manşetini önceden seçin, sırasını kontrol edin.')+'<div class="box" style="font-size:34px;margin-top:44px">Nöbetçiye tek kural yazın: <b>gece gelen ajans haberi</b> son dakika akışına girer; manşetin <span class="green">1. sırasına dokunmaz.</span></div>'),
('karusel-yilbasi-6','<span class="tag">HAZIRLIK · 6 + BONUS</span>'
 +K(6,'Yenileme tarihlerine bakın','Alan adı, hosting, SSL ve kayıtlı ödeme kartı… Biri yılbaşı tatiline denk gelirse site sessizce kapanabilir.','Tarihleri bugün takvime yazın.')
 +K('+','Yedeği tatilden önce alın','Gece bir şey ters giderse dönülecek yer, dünkü yedektir.','Yedeğin nerede durduğunu ve nasıl geri yükleneceğini bilin.')),
('karusel-yilbasi-7','<span class="tag">KONTROL LİSTESİ</span><h2 style="font-size:64px;margin-top:40px">31 Aralık sabahı<br><span class="red">5 dakika.</span></h2>'
 '<ul class="sm" style="margin-top:36px"><li><i>✓</i>Derlemeler planlandı</li><li><i>✓</i>Nöbet listesi gruba sabitlendi</li><li><i>✓</i>Herkesin kendi hesabı var</li><li><i>✓</i>Son dakika kalıbı hazır</li><li><i>✓</i>1 Ocak manşeti seçildi</li><li><i>✓</i>Yenileme tarihleri ve yedek kontrol edildi</li></ul>'
 '<p class="note">Bu kareyi ekibinize gönderin.</p>'),
('karusel-yilbasi-8','<span class="tag">TELEKS’TE</span><h2 style="font-size:64px;margin-top:50px">Gece nöbeti<br>kişide kalsın,<br><span class="green">iş panelde.</span></h2>'
 '<p style="font-size:35px">Haberi saatine planlarsınız, sabah manşetini kilitlersiniz; yedek her gün kendi Google Drive’ınıza alınır.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-yil-sonu','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:78px">“2026’da en çok<br>ne okundu?”<br><span class="red">Tahminle değil,<br>veriyle yazın.</span></h1>'
 '<ul style="margin-top:56px"><li><i>1</i>Search Console → Performans → tarih: son 12 ay</li><li><i>2</i>“Sayfalar” sekmesi: en çok tıklanan 10 haber</li><li><i>3</i>Listeyi ay ay dağıtın, her habere bağlantı verin</li><li><i>4</i>Başlıkta şehir adı + 2026; 31 Aralık sabahı yayına planlayın</li></ul>'
 '<div class="box" style="margin-top:10px;font-size:34px;text-align:center">Eski haberleriniz <span class="green">yeniden okunur</span>, derleme kendiliğinden güncel kalır.</div>'),
('hikaye-kampanya-ocak','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:84px">2027’nin<br>ilk haberini<br><span class="red">yeni panelden</span><br>girin.</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Taşımayı tatilde biz yapalım.</p>'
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
