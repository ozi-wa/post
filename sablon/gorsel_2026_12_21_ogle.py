import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-21/'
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
('karusel-bik-2027-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:88px">1 Ocak’tan<br>itibaren BİK<br><span class="red">sitenize farklı<br>bakacak.</span></h1>'
 '<p style="font-size:42px;margin-top:46px">Uygulama kılavuzları ve yönetmelik değişikliğinde haber sitenizi doğrudan ilgilendiren <b>6 madde.</b></p>'
 '<p style="font-size:36px;margin-top:24px;opacity:.75">Yılbaşı tatilinde değil, şimdi kontrol edin.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, yazılımcınıza gösterin →</p>'),
('karusel-bik-2027-2','<span class="tag">REKLAM VE KAYNAK</span>'
 +K(1,'Reklam alanı etiketlenecek','Reklam alanları <b>data-bik-reklam</b> etiketiyle işaretlenecek. Okur haberi reklamdan ayırt edebilmeli.','Sitenizdeki her reklam alanı işaretli mi? Haberin içine karışan reklam var mı?')
 +K(2,'“Mahreç” değil, “kaynak”','Kılavuzda haber kaynağını gösteren ifade “kaynak” olarak geçiyor.','Haber sayfası şablonunuzda hangi kelime yazıyor, bakın.')),
('karusel-bik-2027-3','<span class="tag">YAZAR VE HARİTA</span>'
 +K(3,'Yazar ve bölüm etiketi','Haber sayfasında yazarı ve bölümü belirten etiketler (articleAuthor, articleSection) isteniyor.','Haberleriniz hâlâ “admin” imzasıyla mı çıkıyor?')
 +K(4,'Kategori adresleri İLANBİS’e','Haber ve köşe yazısı kategori adresleri ile site haritası İLANBİS’e bildirilecek. Birden çok site haritası varsa ana haritada listelenecek.','Site haritanızın adresini biliyor musunuz?')),
('karusel-bik-2027-4','<span class="tag">TRAFİK</span>'
 +K(5,'Okur saymak için kalmalı','Trafik “okur” bazlı ölçülecek. Etkileşimli süre 1–5. kategoride en az 20 sn, genel kategoride en az 40 sn.','Sayfa geç açılıyorsa, reklam haberi kapatıyorsa okur o süreyi doldurmadan çıkar.')
 +BX('Hızlı açılan sayfa artık yalnızca Google için değil, <span class="green">BİK sayımı</span> için de önemli.')),
('karusel-bik-2027-5','<span class="tag">YAPAY ZEKÂ</span>'
 +K(6,'Otomatik içerik özgün sayılmayacak','Yazılım ya da yapay zekâ ile otomatik üretilen içerik özgün kabul edilmeyecek, zorunlu haber sayısına girmeyecek.','Yapay zekâ önersin, haberi editör yazsın. Kendi bilginiz, alıntı, yerel ayrıntı.')
 +'<p class="note">Yönetmelik değişikliğinin yürürlüğü Resmî Gazete metnine bağlıdır.</p>'),
('karusel-bik-2027-6','<span class="tag">ÖZET</span><h2 style="font-size:70px;margin-top:40px">31 Aralık’a kadar<br>6 soru.</h2><ul class="cl" style="margin-top:40px">'
 '<li><i></i>Reklam alanları işaretli mi?</li><li><i></i>Haber sayfasında “kaynak” yazıyor mu?</li><li><i></i>Yazar ve bölüm etiketi var mı?</li><li><i></i>Site haritası ve kategori adresleri hazır mı?</li><li><i></i>Okur sayfada kalıyor mu?</li><li><i></i>Haberleri editör mü yazıyor?</li></ul>'
 '<p class="note" style="margin-top:0">Kaynak: BİK uygulama kılavuzları (9.11.2026) ve Genel Kurul kararı haberleri (27.11.2026). Ayrıntı resmî metinlerde.</p>'),
('karusel-bik-2027-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:68px;margin-top:50px">Bu listeyle<br>tatile girmeyin.</h2>'
 '<p style="font-size:36px">BİK 1 Ocak 2027 değişiklikleri için reklam alanları, künye, İLANBİS’e bildirilecek site haritası ve kategori adresleri panelde hazır.</p>'
 '<div class="box" style="font-size:38px;margin-top:34px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:30px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:20px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-404','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:84px">Okur habere<br>tıkladı.<br><span class="red">“Sayfa<br>bulunamadı.”</span></h1>'
 '<p style="font-size:40px;margin-top:40px;font-weight:800">404 çoğu zaman şu 4 yerden çıkar:</p>'
 '<ul style="margin-top:40px"><li><i>1</i>Başlığı düzelttiniz, haberin adresi de değişti</li><li><i>2</i>Eski haberi sildiniz, linki başka sitelerde duruyor</li><li><i>3</i>Kategori adını değiştirdiniz</li><li><i>4</i>Site taşındı, eski adres kalıpları unutuldu</li></ul>'
 '<p style="font-size:34px;margin-top:0">Search Console → Sayfalar → “Bulunamadı (404)” listesine bakın.</p>'
 '<div class="box" style="margin-top:34px;font-size:34px;text-align:center">Teleks’te link değişse de <span class="green">link kaybı yaşamıyorsunuz</span>; 404 listesi panelde, tek tıkla temizlenir.</div>'),
('hikaye-kampanya-risk','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:90px">Riski<br><span class="red">biz alıyoruz.</span></h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Demo değil. Kendi haberlerinizle, kendi okurunuzla deneyin.</p>'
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
