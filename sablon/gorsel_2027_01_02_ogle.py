import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2027-01-02"))  # CSS, WA, page, ek stiller
T=8
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-ocak-ilk-uyari-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:60px;font-size:78px">Ocak’ın ilk<br>uyarısı <span class="red">sizin<br>sitenize</span> gelmesin.</h1>'
 '<p style="font-size:40px;margin-top:40px">Yeni kurallar 1 Ocak’ta başladı. İlk ihlalde uyarı, <b>1 yıl içinde tekrarında resmî ilan hakkı kaybı.</b></p>'
 '<p style="font-size:44px;margin-top:30px;font-weight:900">Bugün <span class="red">6 maddeye</span> bakın.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, pazartesi ekibe açın →</p>'),
('karusel-ocak-ilk-uyari-2','<span class="tag">MADDE 1–2</span>'
 +K(1,'Reklamlar işaretli mi?','Reklam alanları <b>data-bik-reklam</b> ve <b>data-bik-reklam-id</b> ile işaretlenmeli.','Sayfanın kaynağını açın, reklamın çevresinde bu etiketi arayın.')
 +K(2,'“Mahreç” değil, “kaynak”','Haberde kaynağın yazıldığı alan artık “kaynak” diye geçiyor.','Son 10 haberinize bakın: kaynak yazıyor mu, boş mu?')),
('karusel-ocak-ilk-uyari-3','<span class="tag">MADDE 3</span>'
 +K(3,'Başka siteden aldığınız haber','Aktarılan içerik haber sayısının ya da yüzölçümünün <b>%10’unu</b> geçemez. Tek haberden en fazla <b>%30</b> doğrudan aktarım, yayının adı açıkça.','Bu haftanın haberlerini sayın. Kaçı başka yerden geldi?')
 +'<div class="calc" style="font-size:36px;line-height:1.8">Bu hafta toplam haber: <u></u><br>Başka yayından gelen: <u></u><br>Oran: %<u></u></div>'),
('karusel-ocak-ilk-uyari-4','<span class="tag">MADDE 4</span>'
 +K(4,'Tek tıkla üretilen haber','Emek katılmadan otomatik üretilen içerik <b>özgün sayılmıyor</b> (Resmî Gazete, 19 Aralık 2026).','Yapay zekâ önersin, editör yazsın. Yerel ayrıntı, kendi fotoğrafınız, yetkili görüşü ekleyin.')
 +'<div class="box" style="font-size:33px;margin-top:44px"><b>Yasak değil.</b> Sayılmayan şey, kimsenin dokunmadığı metin.</div>'),
('karusel-ocak-ilk-uyari-5','<span class="tag">MADDE 5</span>'
 +K(5,'Künye adresiniz güncel mi?','Künye sayfanızın adresi İLANBİS’teki kayıtla aynı olmalı.','Künyeyi açın, adresi kopyalayın, İLANBİS’te bildirdiğiniz adresle karşılaştırın.')
 +'<div class="box" style="font-size:33px;margin-top:44px">☐ İsim ve unvanlar güncel mi?<br>☐ Telefon çalıyor, e-posta gidiyor mu?<br>☐ Künye bağlantısı her sayfada mı?</div>'),
('karusel-ocak-ilk-uyari-6','<span class="tag">MADDE 6</span>'
 +K(6,'Resmî ilan telefonda görünüyor mu?','1 Ocak 2027’den itibaren resmî ilan <b>coğrafi sınırsız</b>; masaüstü, mobil site ve varsa uygulamada tüm ziyaretçilere gösterilmeli.','Şimdi telefonunuzdan kendi ilan sayfanızı açın. İlan görseli orada mı?')
 +'<div class="box" style="font-size:33px;margin-top:44px">Wi-Fi’yi kapatın, mobil veriyle de deneyin. <b>Masaüstünde görünmesi yetmiyor.</b></div>'),
('karusel-ocak-ilk-uyari-7','<span class="tag">KONTROL KARTI</span><h2 style="font-size:58px;margin-top:40px">Pazartesi<br><span class="green">10 dakika.</span></h2>'
 '<div class="calc" style="font-size:38px;line-height:1.75">☐ Reklam etiketi<br>☐ “Kaynak” alanı dolu<br>☐ Aktarım oranı %10 altında<br>☐ Her haberde editör emeği<br>☐ Künye adresi = İLANBİS<br>☐ İlan telefonda görünüyor</div>'
 '<p style="font-size:34px;margin-top:30px">Tik atamadığınız madde, <b>bu haftanın ilk işi.</b></p>'
 '<p style="font-size:26px;margin-top:16px;opacity:.7">Ayrıntılar BİK duyurularında. Bu kart hatırlatma amaçlıdır.</p>'),
('karusel-ocak-ilk-uyari-8','<span class="tag">TELEKS’TE</span><h2 style="font-size:58px;margin-top:50px">Reklam alanları, künye,<br><span class="green">İLANBİS adresleri</span><br>panelde hazır.</h2>'
 '<p style="font-size:35px">Siz haberinizle uğraşın.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-kar-tatili','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:76px">Kar yağdı.<br>Okurun tek<br>sorusu var:<br><span class="red">“Okul var mı?”</span></h1>'
 '<p style="font-size:38px;margin-top:34px">Cevap başlıkta değilse okur bir sonraki siteye geçer.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>Başlıkta ilçe adı + tarih</li><li><i>2</i>İlk cümlede cevap: var / yok</li><li><i>3</i>Kaynak: valilik ya da kaymakamlık açıklaması</li><li><i>4</i>Yeni haber açmayın, aynı haberi güncelleyin + saat yazın</li></ul>'
 '<p style="font-size:28px;text-align:center;opacity:.75;margin-top:10px">Kaydedin, ilk karda lazım olacak · teleks.com.tr</p>'),
('hikaye-kampanya-1-ay','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:80px">Yeni yıl,<br><span class="red">aynı panel mi?</span></h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Karar vermek için<br>demo değil, 1 ay gerçek kullanım.</p>'
 '<ul style="margin-top:56px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>Link kaybı asla yaşamıyorsunuz</li><li><i>✓</i>1 ay kendi haberlerinizle kullanın</li><li><i>✓</i>Memnun kalmazsanız ödemeyin</li></ul>'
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
