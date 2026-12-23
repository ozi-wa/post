import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-23/'
os.makedirs(OUT,exist_ok=True)
CSS+='''
.k{display:flex;gap:30px;align-items:flex-start;margin-top:52px}
.k .no{flex:none;width:96px;height:96px;border-radius:24px;background:#e11d2e;font-weight:900;font-size:52px;display:flex;align-items:center;justify-content:center}
.k h3{font-weight:900;font-size:52px;line-height:1.1;letter-spacing:-1px}
.k p{font-size:33px;margin-top:14px;line-height:1.36}
.fix{font-weight:800;font-size:31px;color:#2ee57a;margin-top:12px;line-height:1.3}
.big{display:flex;gap:34px;align-items:center;margin-top:44px}
.big .pc{flex:none;width:250px;font-weight:900;font-size:120px;letter-spacing:-4px;color:#ff2d3f;line-height:1}
.big p{margin-top:0;font-size:36px;font-weight:700}
.sm li{font-size:42px;margin-bottom:26px}
.calc{margin-top:30px;border:3px dashed rgba(255,255,255,.35);border-radius:26px;padding:30px 36px;font-weight:800;font-size:40px;line-height:1.6}
.calc u{display:inline-block;width:150px;border-bottom:5px solid #2ee57a;text-decoration:none}
'''
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-aktarim-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:86px">Başka siteden<br>haber mi<br>alıyorsunuz?<br><span class="red">Yeni kural:<br>%10 ve %30.</span></h1>'
 '<p style="font-size:40px;margin-top:40px">19 Aralık’ta Resmî Gazete’de yayımlanan BİK yönetmelik değişikliği, <b>kopyala-yapıştır haberciliğe sınır</b> koydu.</p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, haber girerken açın →</p>'),
('karusel-aktarim-2','<span class="tag">KURAL</span><h2 style="font-size:64px;margin-top:40px">İki sayı,<br>bir şart.</h2>'
 '<div class="big"><div class="pc">%10</div><p>Başka yayınlardan aktarılan içerik, haber sayısının ya da yüzölçümünün <span class="green">%10’unu geçemez.</span></p></div>'
 '<div class="big"><div class="pc">%30</div><p>Aktardığınız her bir haber ya da köşe yazısının <span class="green">en fazla %30’una</span> yer verebilirsiniz.</p></div>'
 '<div class="box" style="font-size:34px;margin-top:44px"><b>Şart:</b> alıntı yapılan yayının adı ve gerekli bilgiler <span class="green">açıkça</span> yazılmalı.</div>'
 '<p class="note">Kaynak: Resmî İlan ve Reklam Yönetmeliğinde Değişiklik, Resmî Gazete 19.12.2026.</p>'),
('karusel-aktarim-3','<span class="tag">NE DEMEK?</span><h2 style="font-size:64px;margin-top:40px">Kopyala-yapıştır<br>haber, <span class="red">sizin<br>haberiniz sayılmıyor.</span></h2>'
 '<p style="font-size:36px">Mesleki ya da fikrî bir emek katılmadan yapılan aktarım ve otomatik üretim, <b>özgün içerik</b> sayılmıyor.</p>'
 '<div class="box" style="font-size:33px;margin-top:40px">Ajans aboneliğiyle aldığınız haberde de <span class="green">ajansın adını belirtmek</span> zorunlu. Ajans haberlerinin %10 sınırına nasıl yansıdığını yönetmelik metninden ya da BİK’ten teyit edin.</div>'),
('karusel-aktarim-4','<span class="tag">KENDİNİZ SAYIN</span><h2 style="font-size:64px;margin-top:40px">Bu akşam<br><span class="red">5 dakikanızı</span><br>ayırın.</h2>'
 '<ul class="sm" style="margin-top:36px"><li><i>1</i>Geçen haftanın haber listesini açın</li><li><i>2</i>Başka siteden aldıklarınızı işaretleyin</li><li><i>3</i>Hesabı kendiniz yapın:</li></ul>'
 '<div class="calc">Toplam haber: <u></u><br>%10 sınırı (÷10): <u></u><br>Başka yerden alınan: <u></u></div>'
 '<p class="note">Son satır ikinci satırdan büyükse, sorun yazılımda değil alışkanlıkta.</p>'),
('karusel-aktarim-5','<span class="tag">ÖZGÜNLEŞTİRİN · 1</span>'
 +K(1,'Yerel açı bulun','Ankara’daki karar sizin şehrinizde kimi, nasıl etkiliyor? Ulusal haberi yerel habere çeviren tek cümle budur.','“Bizim ilde bu ne demek?” sorusuyla başlayın.')
 +K(2,'Kendi fotoğrafınızı kullanın','Aynı ajans fotoğrafı yüzlerce sitede aynı. Sahadan tek bir kare bile haberi sizin yapar.','Muhabir yoksa telefonla çekilmiş net bir kare yeter.')),
('karusel-aktarim-6','<span class="tag">ÖZGÜNLEŞTİRİN · 2</span>'
 +K(3,'Bir telefon açın','Muhtar, esnaf, oda başkanı, il müdürlüğü… Yerel bir yetkilinin iki cümlesi haberi ajans metninden ayırır.','Alıntıyı tırnak içinde, adıyla verin.')
 +K(4,'Bilgi ekleyin','Geçen yıl ne olmuştu? Şehirde kaç kişiyi ilgilendiriyor? Nerede, hangi saatte?','Aktardığınızı kısaltın, eklediğinizi büyütün.')
 +'<p class="note">Her durumda: kaynağı haberin içinde açıkça yazın.</p>'),
('karusel-aktarim-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:66px;margin-top:50px">Yapay zekâ<br>önerir,<br><span class="green">editör yazar.</span></h2>'
 '<p style="font-size:35px">Yapay zekâ izi göstergesi, metin fazla “makine gibi” okunuyorsa kendi bilginizi, alıntınızı, yerel ayrıntınızı eklemenizi hatırlatır. Son onay editörde.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-fotograf-alti','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:80px">Haber<br>fotoğrafının<br>altına<br><span class="red">ne yazıyorsunuz?</span></h1>'
 '<ul style="margin-top:56px"><li><i>1</i>Başlığı tekrar etmeyin; fotoğrafta ne görüldüğünü yazın</li><li><i>2</i>Kim, nerede, ne zaman: tek cümle</li><li><i>3</i>Fotoğrafı çekenin ya da ajansın adını yazın</li><li><i>4</i>Alt metni (alt) ayrıca doldurun: görme engelli okur ve arama motoru onu okur</li></ul>'
 '<div class="box" style="margin-top:10px;font-size:34px;text-align:center">Teleks’te görsel dosya adı <span class="green">haber başlığından</span> kendiliğinden üretilir.</div>'),
('hikaye-kampanya-9-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">Yeni yıla<br><span class="red">9 gün.</span><br>Panel yine<br>aynı mı?</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Yılın ilk haberini yeni panelden girin.</p>'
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
