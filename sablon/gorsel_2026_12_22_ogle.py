import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-22/'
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
('karusel-arsiv-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:88px">Yılların<br>arşivi<br><span class="red">bu gece<br>nerede duruyor?</span></h1>'
 '<p style="font-size:42px;margin-top:46px">Haber sitesi yedeğinde çoğu kişinin <b>hiç kontrol etmediği 6 soru.</b></p>'
 '<p style="font-size:36px;margin-top:24px;opacity:.75">“Yedek alınıyor” demek, geri dönebileceğiniz anlamına gelmez.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, yılbaşından önce bakın →</p>'),
('karusel-arsiv-2','<span class="tag">KİMDE?</span>'
 +K(1,'Yedek kimin hesabında?','Yedek yalnızca yazılım firmasının ya da hosting firmasının sunucusundaysa, o yedeğe siz değil, onlar karar verir.','Kendi hesabınızda (kendi bulutunuz, kendi diskiniz) bir kopya var mı?')
 +K(2,'Aynı sunucuda mı duruyor?','Sitenin yanında duran yedek, sunucu çöktüğünde ya da saldırıda siteyle birlikte gider.','Eski kural hâlâ geçerli: en az bir kopya başka bir yerde dursun.')),
('karusel-arsiv-3','<span class="tag">NE KADAR?</span>'
 +K(3,'Ne sıklıkla alınıyor?','Haftalık yedek, haftanın son gününe kadar girdiğiniz bütün haberleri riske atar.','Günde onlarca haber giriyorsanız yedek de her gün alınmalı.')
 +K(4,'Görseller de içinde mi?','Bazı yedekler yalnızca veritabanını kapsar. Haber metni gelir, fotoğraflar, galeriler, köşe yazarı görselleri gelmez.','Yedeğin içinde ne olduğunu bir kez açıp bakın.')),
('karusel-arsiv-4','<span class="tag">AÇILIYOR MU?</span>'
 +K(5,'Hiç geri yüklediniz mi?','Denenmemiş yedek, kriz anında ilk kez açılıyorsa bir umuttur, plan değildir.','Yılda bir kez küçük bir deneme yapın: bir kategoriyi geri açabiliyor musunuz?')
 +BX('Yedeğin <span class="green">okunabilir bir biçimde</span> (zip, JSON gibi açık biçim) olması, yazılım değiştirdiğinizde de işinize yarar.')),
('karusel-arsiv-5','<span class="tag">FARK EDİLİYOR MU?</span>'
 +K(6,'Yedek alınamazsa kim duyuyor?','Disk dolar, şifre değişir, yedek sessizce durur. Haftalarca kimse fark etmez.','Yedek başarısız olduğunda size uyarı geliyor mu?')
 +'<p class="note">Bonus: alan adınız kimin adına kayıtlı, panel ve hosting şifreleri kimde? Arşiv kadar onlar da sizin olmalı.</p>'),
('karusel-arsiv-6','<span class="tag">ÖZET</span><h2 style="font-size:70px;margin-top:40px">Bu gece<br>6 soru sorun.</h2><ul class="cl" style="margin-top:40px">'
 '<li><i></i>Yedek benim hesabımda mı?</li><li><i></i>Siteden ayrı bir yerde mi?</li><li><i></i>Her gün alınıyor mu?</li><li><i></i>Görseller de içinde mi?</li><li><i></i>Hiç geri açıp denedim mi?</li><li><i></i>Alınamazsa haberim olur mu?</li></ul>'
 '<p class="note" style="margin-top:0">Birine bile “bilmiyorum” dediyseniz, yazılımcınıza bugün sorun.</p>'),
('karusel-arsiv-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:68px;margin-top:50px">Arşiviniz<br>sizin.</h2>'
 '<p style="font-size:36px">Sitenin tüm içeriği her gün kendiliğinden kendi Google Drive’ınıza, ay ay zip olarak gider. Yedek alınamazsa panelde uyarı ve e-posta.</p>'
 '<div class="box" style="font-size:38px;margin-top:34px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:30px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:20px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-spot','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:80px">Spotunuz<br>başlığı<br><span class="red">tekrar mı<br>ediyor?</span></h1>'
 '<p style="font-size:40px;margin-top:40px;font-weight:800">Okur başlığı okudu. Spot ona yeni bir şey söylemeli:</p>'
 '<ul style="margin-top:40px"><li><i>1</i>Başlıktaki cümleyi kopyalamayın</li><li><i>2</i>Başlıkta olmayan: ne zaman, nerede, kim</li><li><i>3</i>1–2 cümle; ilk paragrafla aynı olmasın</li><li><i>4</i>“Ayrıntılar haberimizde” ile bitirmeyin</li></ul>'
 '<p style="font-size:34px;margin-top:0">Test: başlığı kapatın. Spot tek başına anlaşılıyor mu?</p>'
 '<div class="box" style="margin-top:34px;font-size:34px;text-align:center">Teleks’te yapay zekâ başlık ve spot <span class="green">önerir</span>; karar her zaman editörde.</div>'),
('hikaye-kampanya-tasima','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">Siz haber<br>yazın.<br><span class="red">Taşımayı<br>biz yapalım.</span></h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Yayına ara vermeden, kendi haberlerinizle deneyin.</p>'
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
