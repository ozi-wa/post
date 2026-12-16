import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-16/'
os.makedirs(OUT,exist_ok=True)
CSS+='''
.k{display:flex;gap:30px;align-items:flex-start;margin-top:56px}
.k .no{flex:none;width:96px;height:96px;border-radius:24px;background:#e11d2e;font-weight:900;font-size:52px;display:flex;align-items:center;justify-content:center}
.k h3{font-weight:900;font-size:54px;line-height:1.1;letter-spacing:-1px}
.k p{font-size:34px;margin-top:16px;line-height:1.36}
.chk{font-weight:800;font-size:31px;color:#2ee57a;margin-top:14px}
.cl li{font-size:38px;margin-bottom:24px}.cl li i{background:transparent;border:4px solid #2ee57a;color:#2ee57a;width:50px;height:50px}
.tb{width:100%;border-collapse:separate;border-spacing:0 14px;margin-top:40px}
.tb td{font-weight:700;font-size:36px;padding:18px 26px;background:rgba(255,255,255,.06);border-top:3px solid rgba(255,255,255,.15);border-bottom:3px solid rgba(255,255,255,.15)}
.tb td:first-child{border-left:3px solid rgba(255,255,255,.15);border-radius:20px 0 0 20px;width:42%}
.tb td:last-child{border-right:3px solid rgba(255,255,255,.15);border-radius:0 20px 20px 0;color:rgba(255,255,255,.45);letter-spacing:4px}
.tb tr.sum td{background:rgba(225,29,46,.18);border-color:#e11d2e;font-weight:900}
.cols{display:flex;gap:18px;margin-top:56px}
.col{flex:1;border:3px solid rgba(255,255,255,.2);border-radius:24px;padding:24px 18px;text-align:center;background:rgba(255,255,255,.05)}
.col b{display:block;font-weight:900;font-size:32px;letter-spacing:2px;opacity:.8}
.col span{display:block;font-size:58px;margin-top:18px;font-weight:900}
.col.hi{border-color:#e11d2e;background:rgba(225,29,46,.16)}
'''
T=7
def K(no,h,p,c): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="chk">→ Sorun: {c}</div></div></div>'
def BX(t): return f'<div class="box" style="font-size:38px;margin-top:64px">{t}</div>'
C=[
('karusel-teklif-tik-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:94px">Haber yazılımı<br>teklifi geldi mi?<br><span class="red">Tik hangi<br>sütunda?</span></h1>'
 '<div class="cols"><div class="col"><b>PAKET 1</b><span class="red">✗</span></div><div class="col"><b>PAKET 2</b><span class="red">✗</span></div><div class="col hi"><b>PAKET 3</b><span class="green">✓</span></div></div>'
 '<p style="font-size:38px;margin-top:40px">En çok lazım olan özellik bazen en pahalı sütunda durur.</p><p class="green" style="font-weight:800;font-size:38px;margin-top:30px">🔖 Kaydedin, teklif gelince açın →</p>'),
('karusel-teklif-tik-2','<span class="tag">YAPAY ZEKÂ VE MEVZUAT</span>'
 +K(1,'Yapay zekâ hangi pakette?','“Yapay zekâ var” yazması yetmez. Başlık ve spot önerisi hangi pakette? Kullanım ücreti ayrıca mı ödeniyor?','“Bu özellik benim alacağım pakette var mı?”')
 +K(2,'BİK uyumu hangi pakette?','Resmi ilan almayı düşünüyorsanız BİK teknik kuralları ve 1 Ocak 2027 değişiklikleri hangi pakette karşılanıyor?','“BİK için ek ücret çıkar mı?”')+BX('Teklifteki her ✓ için <span class="green">“hangi pakette?”</span> diye yazılı cevap isteyin. Sözlü “o da var” yetmez.')),
('karusel-teklif-tik-3','<span class="tag">MOBİL VE ARŞİV</span>'
 +K(3,'Mobil uygulama dahil mi?','Ayrı mı satılıyor, üst pakette mi? Mağazaya yükleme ve güncellemeler kimde?','“Uygulamanın toplam bedeli ne?”')
 +K(4,'Günlük yedek var mı?','Yedek her gün alınıyor mu, nerede duruyor? Yalnızca firmanın sunucusunda mı, sizin hesabınızda da var mı?','“Yedeğimi kendim indirebilir miyim?”')+BX('Yıllarca girdiğiniz haberler sitenizin tek sermayesi. <span class="red">Anahtarı başkasında olmasın.</span>')),
('karusel-teklif-tik-4','<span class="tag">ZAMAN VE RİSK</span>'
 +K(5,'Sosyal medyaya otomatik paylaşım?','Haber yayınlanınca Facebook, Instagram, Threads’e kendiliğinden gidiyor mu, yoksa her haberi elle mi atacaksınız?','“Hangi platformlar, hangi pakette?”')
 +K(6,'Deneme mi, demo mu?','Demo panel örnek haberlerle güzel görünür. Kendi haberlerinizle, kendi trafiğinizle kullanmadan karar vermek zorunda mısınız?','“Kendi sitemde deneyebilir miyim?”')+BX('Günde kaç haber giriyorsunuz? Her birini 3 platforma elle atmak kaç dakika? <span class="red">Bir ayı hesaplayın.</span>')),
('karusel-teklif-tik-5','<span class="tag">HESABINI YAP</span><h2 style="font-size:70px;margin-top:40px">Bir de 5 yıllık<br>toplamı <span class="red">kendiniz</span><br>yazın.</h2>'
 '<table class="tb"><tr><td>Lisans / yenileme</td><td>________ ₺</td></tr><tr><td>Sunucu (hosting)</td><td>________ ₺</td></tr><tr><td>Mobil uygulama</td><td>________ ₺</td></tr><tr><td>Yedek, ek modül</td><td>________ ₺</td></tr><tr class="sum"><td>5 YIL TOPLAM</td><td>________ ₺</td></tr></table>'
 '<p style="font-size:34px;margin-top:26px">İlk yıl ucuz görünen teklif, ikinci yılın faturasıyla birlikte okunmalı.</p>'),
('karusel-teklif-tik-6','<span class="tag">ÖZET</span><h2 style="font-size:72px;margin-top:40px">Teklifi açın,<br>tek tek sorun.</h2><ul class="cl" style="margin-top:46px">'
 '<li><i></i>Yapay zekâ hangi pakette?</li><li><i></i>BİK uyumu hangi pakette?</li><li><i></i>Mobil uygulama dahil mi?</li><li><i></i>Günlük yedek benim hesabımda mı?</li><li><i></i>Otomatik sosyal paylaşım var mı?</li><li><i></i>Kendi sitemde deneyebilir miyim?</li><li><i></i>5 yıllık toplam ne?</li></ul>'
 '<p class="green" style="font-weight:800;font-size:36px;margin-top:10px">Ekibinize, ortağınıza gönderin.</p>'),
('karusel-teklif-tik-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:76px;margin-top:50px">Tikler tek<br>sütunda.</h2>'
 '<p style="font-size:38px">Yapay zekâ ile başlık/spot önerisi, BİK 2027 uyumu, Facebook/Instagram/Threads’e otomatik paylaşım ve her gün kendi Google Drive’ınıza yedek aynı lisansta.</p>'
 '<div class="box" style="font-size:40px;margin-top:40px;text-align:center">Teklife değil, kendi sitenize bakın:<br><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:120px;font-size:50px;margin-top:40px">'+WA+'0850 307 55 13</div>'),
]
S=[
('hikaye-ipucu-kesfedildi','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:74px">Search Console:<br><span class="red">“Keşfedildi – şu anda<br>dizine eklenmedi”</span><br>ne demek?</h1>'
 '<p style="font-size:40px;margin-top:40px">Google haberinizin adresini biliyor ama <b>henüz taramadı.</b> Sıraya koydu.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>Sunucu yavaşsa Google taramayı erteler: Ayarlar › Tarama istatistikleri</li><li><i>2</i>Boş etiket, kopya eczane/hava sayfalarını dizine kapatın</li><li><i>3</i>Yeni haberi ana sayfadan ve ilgili haberlerden linkleyin</li><li><i>4</i>Haber site haritası güncel kalsın</li></ul>'
 '<div class="box" style="margin-top:0;font-size:34px;text-align:center">Teleks’te servis sayfaları varsayılan olarak <span class="green">dizine kapalı</span>, Haberler site haritası kendiliğinden güncellenir.</div>'),
('hikaye-kampanya-teklif','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:84px">Teklif tablosuna<br>bakarak<br><span class="red">karar vermeyin.</span></h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Kendi sitenizde,<br>kendi haberlerinizle görün.</p>'
 '<ul style="margin-top:56px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>Link kaybı asla yaşamıyorsunuz</li><li><i>✓</i>1 ay kullanın</li><li><i>✓</i>Memnun kalmazsanız ödemeyin</li></ul>'
 '<div class="wa">'+WA+'0850 307 55 13</div><p style="text-align:center;font-size:36px;margin-top:26px;font-weight:800">WhatsApp’tan yazın 👆</p>'),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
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
