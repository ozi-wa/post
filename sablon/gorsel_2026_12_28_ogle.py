import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-28"))  # CSS, WA, page, ek stiller
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-yapay-zeka-kurali-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:70px;font-size:80px">Yapay zekâ<br>masanıza geldi.<br><span class="red">Kuralınız<br>hazır mı?</span></h1>'
 '<p style="font-size:39px;margin-top:40px">Aralıkta iki haber düştü: biri yapay zekâyı gazeteciye <b>veriyor</b>, diğeri emeksiz kullanımı <b>saymıyor.</b></p>'
 '<p style="font-size:39px;margin-top:20px;font-weight:800">Haber masası için <span class="green">5 kural.</span></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, ekibinizle paylaşın →</p>'),
('karusel-yapay-zeka-kurali-2','<span class="tag">NE OLDU?</span><h2 style="font-size:62px;margin-top:40px">Aynı ay,<br>iki haber.</h2>'
 '<div class="box" style="font-size:34px;margin-top:40px"><span class="green">22 Aralık</span><br>İletişim Başkanı Duran, gazeteciler için Türkçe bir yapay zekâ dil modelini <b>2027’de paylaşmayı hedeflediklerini</b> açıkladı.</div>'
 '<div class="box" style="font-size:34px;margin-top:30px"><span class="red">19 Aralık</span><br>Resmî Gazete’deki BİK yönetmelik değişikliği: mesleki emek katılmadan <b>otomatik üretilen içerik özgün sayılmıyor.</b></div>'
 '<p class="note">Kaynak: haberler.com / DHA 22.12.2026 · Resmî İlan ve Reklam Yönetmeliğinde Değişiklik, RG 19.12.2026.</p>'),
('karusel-yapay-zeka-kurali-3','<span class="tag">YANİ?</span><h2 style="font-size:66px;margin-top:50px">Yapay zekâ<br><span class="green">yasak değil.</span><br>Emeksiz haber<br><span class="red">sayılmıyor.</span></h2>'
 '<p style="font-size:37px;margin-top:30px">Araç masanıza her gün biraz daha yaklaşacak. Fark, onu <b>nasıl</b> kullandığınızda.</p>'
 '<div class="box" style="font-size:36px;margin-top:44px">Soru artık “kullanalım mı?” değil.<br><span class="green">“Masamızda kuralı ne?”</span></div>'),
('karusel-yapay-zeka-kurali-4','<span class="tag">KURAL 1–2</span>'
 +K(1,'Yapay zekâ önerir, editör yazar','Başlık seçenekleri, spot taslağı, uzun metnin özeti: işinizi hızlandırır. Haberi kuran yine siz olun.','Taslağı olduğu gibi yayına almayın; kendi cümlenizle yeniden kurun.')
 +K(2,'İsim, rakam, tarih: hepsini teyit edin','Yapay zekâ akıcı yazar ama yanlışı da aynı güvenle yazabilir.','Her özel adı, sayıyı ve tarihi kaynağından tek tek kontrol edin.')),
('karusel-yapay-zeka-kurali-5','<span class="tag">KURAL 3–4</span>'
 +K(3,'Sahadan bir şey ekleyin','Yapay zekâ sizin şehrinizde değil. Yerel ayrıntıyı, yetkilinin sözünü, sahadaki kareyi bilemez.','Her habere en az bir yerel bilgi ya da kendi fotoğrafınızı koyun.')
 +K(4,'Haberin altında gerçek bir isim olsun','“Admin” imzası okura da arama motoruna da güven vermez.','Haberi kim kontrol ettiyse onun adı yazsın.')),
('karusel-yapay-zeka-kurali-6','<span class="tag">KURAL 5</span>'
 +K(5,'Yayın düğmesine insan basar','Sohbetten yazılan taslak, editör okumadan yayına girmesin.','Son okumayı ve son onayı bir kişiye verin.')
 +'<div class="box" style="font-size:33px;margin-top:46px"><b>Masaya asın:</b><br>☐ Öneri mi, haber mi?<br>☐ İsim, rakam, tarih teyitli mi?<br>☐ Yerel ayrıntı var mı?<br>☐ İmza gerçek kişi mi?<br>☐ Son onayı kim verdi?</div>'),
('karusel-yapay-zeka-kurali-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:62px;margin-top:50px">Yapay zekâ<br>hızlandırır,<br><span class="green">karar editörde.</span></h2>'
 '<p style="font-size:35px">Başlık ve spot önerileri gelir; yapay zekâ izi göstergesi metne yerel ayrıntı eklemeniz gerektiğinde size ipucu verir; son onay her zaman editörde.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-son-dakika-bandi','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:78px">Son dakika<br>bandında<br><span class="red">dünkü haber</span><br>mi duruyor?</h1>'
 '<p style="font-size:38px;margin-top:30px">Okur bandı her açışta aynı haberi görürse <b>“son dakika”ya inanmayı bırakır.</b></p>'
 '<ul style="margin-top:46px"><li><i>1</i>Son dakika: yeni ve acil gelişme, her haber değil</li><li><i>2</i>Gelişme durulunca işareti kaldırın</li><li><i>3</i>Gün sonunda bandı bir kez kontrol edin</li><li><i>4</i>Bant boş kalabilir; doldurmak zorunda değilsiniz</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te yeni haber son dakika işaretsiz gelir; <span class="green">İşaretler sütununda SD tek tıkla kapanır.</span></div>'),
('hikaye-kampanya-4-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’ye<br><span class="red">4 gün</span> var.</h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Yeni yılın ilk haberini<br>yeni panelle girin.</p>'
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
