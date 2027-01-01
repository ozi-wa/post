import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2027-01-01"))  # CSS, WA, page, ek stiller
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-bik-analitik-4-rakam-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:80px">BİK Analitik’i<br>en son ne zaman<br>açtınız?</h1>'
 '<p style="font-size:40px;margin-top:40px">Resmî ilan hakkınız o ekrandaki rakamlara bağlı. Kurallar <b>19 Aralık 2026’da</b> değişti.</p>'
 '<p style="font-size:44px;margin-top:30px;font-weight:900">Bu hafta <span class="red">4 rakama</span> bakın.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, cuma günü açın →</p>'),
('karusel-bik-analitik-4-rakam-2','<span class="tag">RAKAM 1</span>'
 +K(1,'Tekil, doğrudan tekil, sayfa görüntüleme','Trafik üç rakamla ölçülüyor. Çoğu site yalnızca “toplam ziyaret”e bakıp geçiyor.','Üçünü her hafta aynı tabloya yazın. Hangisi geriliyor, bir bakışta görün.')
 +'<div class="box" style="font-size:33px;margin-top:44px"><b>Doğrudan tekil düşükse:</b> okur sizi adınızla açmıyor, sosyal medyadan tesadüfen geliyor. Şehir sizi “ilk bakılan site” olarak tanımıyor.</div>'),
('karusel-bik-analitik-4-rakam-3','<span class="tag">RAKAM 2</span>'
 +K(2,'Okur kaç saniye kalıyor?','Okur bazlı trafikte süre şartı var: <b>1–5. kategoride 20 sn, genelde 40 sn.</b> Girip çıkan okur sayılmayabilir.','Süre kısaysa şu üçüne bakın:')
 +'<div class="box" style="font-size:33px;margin-top:40px">☐ Haber telefonda geç mi açılıyor?<br>☐ Reklam, haberin üstünü kapatıyor mu?<br>☐ Haberin sonunda ve arasında “ilgili haber” var mı?</div>'),
('karusel-bik-analitik-4-rakam-4','<span class="tag">RAKAM 3</span>'
 +K(3,'10 günlük performans','Değerlendirme artık 10 günlük dilimlerle. Tek günlük patlama, boş geçen günleri kurtarmaz.','Son 10 güne gün gün bakın. Trafiği çöken gün var mı? O gün kaç haber girdiniz?')
 +'<div class="box" style="font-size:33px;margin-top:44px"><b>Hafta sonu ve bayram boşluğu</b> en sık görülen çukurdur. Planlı yayınla haberleri önceden sıraya koyun.</div>'),
('karusel-bik-analitik-4-rakam-5','<span class="tag">RAKAM 4</span>'
 +K(4,'Yurt dışı trafik oranı','Yurt dışından gelen trafiğin yalnızca %20’si hesaba katılıyor.','Trafiğinizin ne kadarı yurt dışından? Oran yüksekse nereden geldiğine bakın.')
 +'<div class="box" style="font-size:33px;margin-top:44px">Gece bir anda onlarca kat artan, tek ülkeden gelen trafik <b>sevindirmez, sorun çıkarır.</b> Saatini not edin, kaydını tutun, barındırma firmanıza sorun.</div>'),
('karusel-bik-analitik-4-rakam-6','<span class="tag">HAFTALIK KART</span><h2 style="font-size:58px;margin-top:40px">Her cuma<br><span class="green">5 dakika.</span></h2>'
 '<div class="calc" style="font-size:36px;line-height:1.9">Tekil: <u></u> · geçen hafta: <u></u><br>Doğrudan tekil: <u></u><br>Sayfa görüntüleme: <u></u><br>Ortalama kalma: <u></u> sn<br>Yurt dışı oranı: %<u></u><br>En zayıf gün: <u></u></div>'
 '<p style="font-size:34px;margin-top:30px">Ekran görüntüsünü alın, yanına not düşün. <b>Düşüşü ay sonunda değil, aynı hafta görün.</b></p>'
 '<p style="font-size:26px;margin-top:20px;opacity:.7">Ayrıntılar BİK duyurularında. Bu kart hatırlatma amaçlıdır.</p>'),
('karusel-bik-analitik-4-rakam-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:58px;margin-top:50px">Okur kalsın diye<br><span class="green">sayfa hızlı açılır.</span></h2>'
 '<p style="font-size:35px">Reklam kodları ilk etkileşimde çalışır, haberin arasına ilgili haber kutuları girer.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-stajyer-kadro','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:74px">Kadronuzdaki<br>stajyer<br><span class="red">artık sayılmıyor<br>olabilir.</span></h1>'
 '<p style="font-size:38px;margin-top:30px">19 Aralık 2026’dan beri <b>aktif öğrenciler kadroda sayılmıyor.</b></p>'
 '<p style="font-size:34px;margin-top:20px">İstisnalar: yüksek lisans, doktora, açıköğretim ve uzaktan eğitim öğrencileri.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>Kadro listenizi bugün açın</li><li><i>2</i>Öğrenci olanları işaretleyin</li><li><i>3</i>Hangi programda okuduklarını sorun</li><li><i>4</i>Ek gösterge hesabınızı buna göre yapın</li></ul>'
 '<p style="font-size:28px;text-align:center;opacity:.75;margin-top:10px">Ayrıntı BİK duyurusunda · teleks.com.tr</p>'),
('hikaye-kampanya-yeni-yil','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:82px">2027’nin<br><span class="red">ilk günü.</span></h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Geçen yılın dertleri<br>bu yıla taşınmak zorunda değil.</p>'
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
