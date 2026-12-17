import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-17/'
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
.meter{display:flex;height:64px;border-radius:32px;overflow:hidden;margin-top:40px;font-weight:900;font-size:30px}
.meter div{display:flex;align-items:center;justify-content:center}
'''
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ Çözüm: {f}</div></div></div>'
def BX(t): return f'<div class="box" style="font-size:36px;margin-top:56px">{t}</div>'
C=[
('karusel-ai-kokusu-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:96px">Haberiniz<br><span class="red">yapay zekâ</span><br>kokuyor mu?</h1>'
 '<p style="font-size:42px;margin-top:50px">Okur bunu ilk paragrafta sezer. Sonra bir daha sizin haberinize tıklamaz.</p>'
 '<p style="font-size:42px;margin-top:30px"><b>6 işaret</b> ve her birinin çözümü.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:50px">🔖 Kaydedin, yayından önce açın →</p>'),
('karusel-ai-kokusu-2','<span class="tag">GİRİŞ VE KAPANIŞ</span>'
 +K(1,'“Günümüzde…” diye açılıyor','Olay ancak üçüncü cümlede çıkıyor.','İlk cümlede ne oldu, nerede, ne zaman.')
 +K(2,'“Sonuç olarak…” diye bitiyor','Son paragraf yalnızca özet ya da öğüt.','Kapanışa yeni bilgi: sonraki adım, tarih.')
 +'<div class="ex bad"><b>✗ KOKUYOR</b>Günümüzde trafik sorunu şehrimizin en önemli gündem maddelerinden biri hâline gelmiştir.</div>'
 '<div class="ex good"><b>✓ HABER</b>İstasyon Caddesi’nde altyapı çalışması nedeniyle trafik bugün 09.00’dan itibaren tek şeritten akıyor.</div>'
 '<p class="note" style="margin-top:14px">Örnek cümleler temsilidir.</p>'),
('karusel-ai-kokusu-3','<span class="tag">KAYNAK VE AYRINTI</span>'
 +K(3,'Kimse konuşmuyor','“Uzmanlar uyarıyor”, “vatandaşlar tepkili”… Ama ortada ne bir isim ne bir alıntı var.','Adı ve unvanıyla en az bir kişinin kendi cümlesi, tırnak içinde.')
 +K(4,'Her yer olabilir','Sokak adı, mahalle, saat yok. Haber, kendi şehrinizin değil, herhangi bir şehrin.','Yerel ayrıntı ekleyin: mahalle, sokak, saat, kurum adı.')
 +BX('Yapay zekâ olay yerinde değildi. <span class="green">Siz oradaydınız.</span> Haberi sizin haberiniz yapan şey, onun bilmediği ayrıntı.')),
('karusel-ai-kokusu-4','<span class="tag">DİL</span>'
 +K(5,'Sıfat yağmuru','“Büyük önem taşıyan”, “son derece kritik”, “dikkat çekici bir gelişme”… Cümle uzuyor, bilgi artmıyor.','Sıfatı silin, yerine olgu yazın. “Kritik” değil, neden kritik?')
 +K(6,'Hep üçlü sıralama','“Hızlı, güvenli ve etkili”, “ekonomik, sosyal ve kültürel”… Her paragrafta aynı ritim.','Sesli okuyun. Kulağa broşür gibi geliyorsa cümleyi kısaltın.')
 +BX('Kural basit: <span class="red">okur sizin sesinizi duymalı,</span> bir şablonun sesini değil.')),
('karusel-ai-kokusu-5','<span class="tag">YAYINDAN ÖNCE 30 SANİYE</span><h2 style="font-size:70px;margin-top:40px">Yapay zekâya<br>yazdırdıysanız<br><span class="green">bunları kontrol edin.</span></h2>'
 '<ul class="cl" style="margin-top:44px"><li><i></i>İsimler ve unvanlar doğru mu?</li><li><i></i>Rakamlar kaynakla aynı mı?</li><li><i></i>Tarih ve saat doğru mu?</li><li><i></i>Alıntılar gerçekten söylenmiş mi?</li><li><i></i>Başlık metnin söylemediği bir şey vaat ediyor mu?</li></ul>'
 '<p style="font-size:34px;margin-top:6px">Yapay zekâ önerir. <b>İmza sizin.</b></p>'),
('karusel-ai-kokusu-6','<span class="tag">ÖZET</span><h2 style="font-size:72px;margin-top:40px">6 işaret,<br>6 çözüm.</h2><ul class="cl" style="margin-top:44px">'
 '<li><i></i>İlk cümlede olay</li><li><i></i>Kapanışta yeni bilgi</li><li><i></i>İsimli bir alıntı</li><li><i></i>Yerel ayrıntı</li><li><i></i>Sıfat yerine olgu</li><li><i></i>Sesli okuma testi</li></ul>'
 '<p class="green" style="font-weight:800;font-size:36px;margin-top:10px">Muhabirinize, editörünüze gönderin.</p>'),
('karusel-ai-kokusu-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:72px;margin-top:50px">Yazarken<br>görürsünüz.</h2>'
 '<p style="font-size:37px">Haberi yazarken panelde <b>yapay zekâ izi göstergesi</b> çıkar. Kırmızıysa kendi bilgilerinizi, alıntıları, yerel ayrıntıyı eklemeniz önerilir. Kesin hüküm değil, editöre ipucu; okura gösterilmez.</p>'
 '<div class="meter"><div style="width:22%;background:#e11d2e">AI</div><div style="width:78%;background:#2ee57a;color:#0b1530">İNSAN</div></div><p class="note" style="margin-top:12px">Gösterge temsilidir.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:34px">'+WA+'0850 307 55 13</div>'),
]
S=[
('hikaye-ipucu-yazar-sayfasi','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:80px">Google<br>soruyor:<br><span class="red">“Bu haberi<br>kim yazdı?”</span></h1>'
 '<p style="font-size:40px;margin-top:40px">“Editör” ya da “Haber Merkezi” imzası bu soruya cevap değil.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>Her muhabirin adıyla bir profil sayfası olsun</li><li><i>2</i>Kısa özgeçmiş: kaç yıldır, hangi alanda haber yapıyor</li><li><i>3</i>Haberin altında yazar adı o sayfaya linklensin</li><li><i>4</i>Künye, yayın ilkeleri, düzeltme politikası sayfalarınız açık olsun</li></ul>'
 '<div class="box" style="margin-top:0;font-size:34px;text-align:center">Teleks’te editör profil sayfası hazır gelir; yazar <span class="green">gerçek kişi olarak</span> Google’a bildirilir.</div>'),
('hikaye-kampanya-karar','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">Kararı<br>bugün değil,<br><span class="red">1 ay sonra</span><br>verin.</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Önce kendi haberlerinizle kullanın.</p>'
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
