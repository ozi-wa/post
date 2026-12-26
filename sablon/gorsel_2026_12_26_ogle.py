import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-26"))  # CSS, WA, page, ek stiller
T=8
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-manset-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:88px">Okur ana sayfanızı<br>açtı.<br><span class="red">Manşette ne<br>gördü?</span></h1>'
 '<p style="font-size:40px;margin-top:40px">Manşet, sitenizin vitrini. Çoğu sitede ise <b>sabah kurulup unutulan</b> bir slayt.</p>'
 '<p style="font-size:40px;margin-top:20px;font-weight:800">Manşet düzeninde <span class="green">6 kural.</span></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, yarın sabah manşete bakarken açın →</p>'),
('karusel-manset-2','<span class="tag">KURAL 1–2</span>'
 +K(1,'Az manşet, çok tıklama','Slayt 20 haber döndürüyorsa sondakileri kim görüyor? Kalabalık manşet, hiçbirini öne çıkarmaz.','Analitikte manşet tıklamalarına bakın; az tıklananı sürmanşete indirin.')
 +K(2,'Kendi haberiniz kaymasın','Özel haberinizi 1. sıraya koydunuz, ajans akışı başladı, bir saat sonra 6. sırada.','Günün haberini sırasına sabitleyin; akış altından aksın.')),
('karusel-manset-3','<span class="tag">KURAL 3–4</span>'
 +K(3,'Önce şehriniz','Ulusal haberi okur zaten her yerde görüyor. Sizi açmasının sebebi şehrinin haberi.','1. sırayı yerel habere ayırın; ulusal gelişme sürmanşette.')
 +K(4,'Sabahın manşeti akşam hâlâ orada mı?','09:00’da kurulan manşet akşam 20:00’de aynıysa düzenli okur “yeni bir şey yok” der.','Sabah, öğle, akşam: günde en az 3 kez manşete bakın.')),
('karusel-manset-4','<span class="tag">KURAL 5</span>'
 +K(5,'Görselin üstüne yazı basmayın','Görsele gömülü başlık telefonda okunmaz, arama motoru da okuyamaz.','Başlık ayrı, kısa ve net; görsel olayı anlatsın.')
 +'<div class="box" style="font-size:36px;margin-top:56px">Manşet görseli olaydan olsun:<br>yer, insan, an.<br><span class="red">Logo ya da arşiv fotoğrafı değil.</span></div>'),
('karusel-manset-5','<span class="tag">KURAL 6</span>'
 +K(6,'Telefonda açıp bakın','Manşeti bilgisayarda kuruyorsunuz, okurunuz büyük ihtimalle telefondan bakıyor.','Başlık kesiliyor mu? Görselde yüz, kafa kırpılmış mı?')
 +'<div class="box" style="font-size:36px;margin-top:56px">Kendi telefonunuzdan, mobil veriyle açın.<br><span class="green">Okurunuz siteyi öyle görüyor.</span></div>'),
('karusel-manset-6','<span class="tag">YARIN SABAH 5 DAKİKA</span><h2 style="font-size:60px;margin-top:40px">Manşeti açın,<br><span class="red">bu listeyle</span> bakın.</h2>'
 '<ul class="sm" style="margin-top:40px"><li><i>☐</i>Manşette kaç haber dönüyor?</li><li><i>☐</i>1. sırada günün haberi mi var?</li><li><i>☐</i>Yerel haber üst sırada mı?</li><li><i>☐</i>Dünden kalan manşet var mı?</li><li><i>☐</i>Görselde yazı var mı?</li><li><i>☐</i>Telefonda başlık kesiliyor mu?</li></ul>'
 '<p class="note">Bir tanesine bile “emin değilim” dediyseniz, bugün düzeltin.</p>'),
('karusel-manset-7','<span class="tag">ŞEHRİN DİĞER SİTESİ</span><h2 style="font-size:70px;margin-top:60px">Aynı haberi<br>ikiniz de girdiniz.</h2>'
 '<p style="font-size:42px;margin-top:40px">Okur hangisini hatırlar?</p>'
 '<div class="box" style="font-size:40px;margin-top:50px">Haberi <span class="red">manşette tutanı.</span><br><br>Manşet düzeni bir alışkanlık değil,<br><span class="green">her gün verilen bir karar.</span></div>'),
('karusel-manset-8','<span class="tag">TELEKS’TE</span><h2 style="font-size:64px;margin-top:50px">Manşet<br>yerinde durur,<br><span class="green">siz haber yazarsınız.</span></h2>'
 '<p style="font-size:35px">Manşet kilitleme ile haber sırasında kalır; planladığınız manşet saati gelince 1. sıraya geçer; görsel hiçbir yerde kırpılmaz.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-pazar-planli','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:80px">Pazar günü<br>siteniz<br><span class="red">sessiz mi?</span></h1>'
 '<p style="font-size:38px;margin-top:30px">Okur pazar da sitenize giriyor. Son haber cuma akşamından kalmışsa <b>bir daha bakmayabilir.</b></p>'
 '<ul style="margin-top:46px"><li><i>1</i>Hafta içi biriken dosya haberlerini ayırın</li><li><i>2</i>Röportaj, fotoğraf haberi, “geçmişte bugün”</li><li><i>3</i>Cumartesiden pazar 09:00 ve 13:00’e planlayın</li><li><i>4</i>Son dakika için bir nöbetçi belirleyin</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te haber ileri saate planlanır; <span class="green">planlanan manşet saati gelince 1. sıraya geçer.</span></div>'),
('hikaye-kampanya-yeni-yil-karari','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:82px">Yeni yıl<br>listenizde<br><span class="red">“siteyi düzelt”</span><br>yine var mı?</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Bu kez ertelemeyin.</p>'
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
