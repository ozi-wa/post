import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-19/'
os.makedirs(OUT,exist_ok=True)
CSS+='''
.k{display:flex;gap:30px;align-items:flex-start;margin-top:52px}
.k .no{flex:none;width:96px;height:96px;border-radius:24px;background:#e11d2e;font-weight:900;font-size:52px;display:flex;align-items:center;justify-content:center}
.k h3{font-weight:900;font-size:52px;line-height:1.1;letter-spacing:-1px}
.k p{font-size:33px;margin-top:14px;line-height:1.36}
.fix{font-weight:800;font-size:31px;color:#2ee57a;margin-top:12px;line-height:1.3}
.cl li{font-size:38px;margin-bottom:22px}.cl li i{background:transparent;border:4px solid #2ee57a;color:#2ee57a;width:50px;height:50px}
.ex{margin-top:26px;border-radius:24px;padding:22px 30px;font-weight:600;font-size:32px;line-height:1.4}
.ex.bad{border:3px solid #e11d2e;background:rgba(225,29,46,.12)}
.ex.good{border:3px solid #2ee57a;background:rgba(46,229,122,.10)}
.ex b{display:block;font-weight:900;font-size:26px;letter-spacing:3px;margin-bottom:10px}
'''
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
def BX(t): return f'<div class="box" style="font-size:36px;margin-top:56px">{t}</div>'
def EX(bad,good): return f'<div class="ex bad"><b>✗ ZAYIF</b>{bad}</div><div class="ex good"><b>✓ GÜÇLÜ</b>{good}</div>'
C=[
('karusel-adsense-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:90px">AdSense<br>yine <span class="red">“hayır”</span><br>dedi.</h1>'
 '<p style="font-size:42px;margin-top:46px">Ret e-postası çoğu zaman tek satırlık genel bir başlık verir. Sebebi siz bulursunuz.</p>'
 '<p style="font-size:42px;margin-top:24px">Başvurudan önce <b>6 kontrol.</b></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:46px">🔖 Kaydedin, başvurmadan önce açın →</p>'),
('karusel-adsense-2','<span class="tag">İÇERİK</span>'
 +K(1,'Kopya haber yığını','Ajans metnini hiçbir şey eklemeden yayınlamak, sitede özgün içerik bırakmaz. AdSense kendine özgü değeri olmayan siteleri istemiyor.','Yerel ayrıntı, kendi fotoğrafınız, bir alıntı ekleyin.')
 +K(2,'Boş kategoriler','Menüde tıklanınca 2 haber çıkan ya da “yakında” yazan bölümler, site yarım izlenimi verir.','İçi dolmayan kategoriyi menüden kaldırın.')),
('karusel-adsense-3','<span class="tag">GEZİNME</span>'
 +K(3,'Okur yolunu bulamıyor','Menü telefonda açılmıyor, arama çalışmıyor, linkler 404 veriyor… İnceleyen de aynı yolu yürür.','Telefondan menüyü, aramayı, 5 rastgele linki deneyin.')
 +BX('Siteyi <span class="green">ilk kez gelen okur</span> gibi gezin. Takıldığınız her yer başvurunuzda da takılır.')),
('karusel-adsense-4','<span class="tag">SAYFALAR</span>'
 +K(4,'Gizlilik ve iletişim yok','Reklam gösteren site çerez kullanımını açıklamak zorunda. Kim olduğunuz da görünmeli.','Gizlilik politikası, çerez bilgisi, iletişim ve künye alt menüde.')
 +K(5,'Site inceleme günü kapalı','Başvuru incelenirken site açılmıyor ya da çok yavaşsa sonuç değişebilir.','Başvuru haftasında sunucu taşımayın, bakım yapmayın.')),
('karusel-adsense-5','<span class="tag">REKLAM</span>'
 +K(6,'ads.txt ve yerleşim','ads.txt dosyası yoksa ya da hatalıysa reklam geliri kısıtlanabilir. Reklam, habere karışıp yanlış tıklatacak yerde durmamalı.','siteniz.com/ads.txt açılıyor mu? Reklamlar “Reklam” etiketiyle ayrı mı?')
 +BX('Onaydan sonra da geçerli: <span class="red">yanıltıcı yerleşim</span> sonradan da sorun çıkarır.')),
('karusel-adsense-6','<span class="tag">ÖZET</span><h2 style="font-size:72px;margin-top:40px">Başvurudan önce<br>6 soru.</h2><ul class="cl" style="margin-top:44px">'
 '<li><i></i>Haberlerde kendi katkımız var mı?</li><li><i></i>Boş kategori kaldı mı?</li><li><i></i>Menü ve arama telefonda çalışıyor mu?</li><li><i></i>Gizlilik, iletişim, künye var mı?</li><li><i></i>Site hızlı ve açık mı?</li><li><i></i>ads.txt ve reklam yerleşimi temiz mi?</li></ul>'
 '<p class="green" style="font-weight:800;font-size:36px;margin-top:10px">Reklamı yöneten arkadaşınıza gönderin.</p>'),
('karusel-adsense-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:70px;margin-top:50px">Reklam alanı<br>aramazsınız.</h2>'
 '<p style="font-size:36px">12 reklam alanı panelde hazır. Reklam kodları sayfayı yavaşlatmasın diye ilk etkileşimde çalışır. Künye ve kurumsal sayfalar yerinde.</p>'
 '<p class="note" style="margin-top:18px">Onay kararı Google’ındır; biz zemini hazırlarız.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:30px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:20px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-guncelleme-tarihi','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:84px">Haberi<br>güncellediniz.<br><span class="red">Okura da<br>söylediniz mi?</span></h1>'
 '<ul style="margin-top:56px"><li><i>1</i>Yayın tarihi ve güncelleme tarihi ayrı ayrı görünsün</li><li><i>2</i>Tarihin yanında saat de olsun; son dakikada saat her şeydir</li><li><i>3</i>Virgül düzelttiniz diye haberi “yeni” göstermeyin; Google bunu önermiyor</li><li><i>4</i>Önemli değişikliği metinde belirtin: “Haber, valilik açıklamasıyla güncellendi.”</li></ul>'
 '<div class="box" style="margin-top:0;font-size:34px;text-align:center">Teleks’te haber sayfasındaki künye şeridi <span class="green">yayınlanma ve güncellenme</span> zamanını gösterir.</div>'),
('hikaye-kampanya-2027-13-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’ye<br><span class="red">13 gün</span> var.</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Yeni yıla yeni siteyle girin. Kararı 1 ay sonra verin.</p>'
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
