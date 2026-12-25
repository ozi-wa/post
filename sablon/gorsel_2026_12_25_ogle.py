import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_23_ogle.py').read()
exec(src.split('T=7')[0].replace("2026-12-23","2026-12-25"))  # CSS, WA, page, ek stiller
CSS+='''
.tb{margin-top:34px;border-collapse:collapse;width:100%;font-weight:800;font-size:30px}
.tb td{border-bottom:3px solid rgba(255,255,255,.15);padding:18px 8px;vertical-align:middle}
.tb td.q{width:56%}
.tb .ck{display:inline-block;width:40px;height:40px;border:4px solid rgba(255,255,255,.55);border-radius:10px;vertical-align:middle;margin-right:8px}
.tb th{font-size:26px;opacity:.7;text-align:left;padding:0 8px 10px}
'''
T=7
def K(no,h,p,f): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="fix">→ {f}</div></div></div>'
C=[
('karusel-bik-uyumlu-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:90px">Teklifte<br>“BİK uyumlu”<br>yazıyor.<br><span class="red">Peki neye<br>uyumlu?</span></h1>'
 '<p style="font-size:40px;margin-top:40px">Bu iki kelime artık her teklifte var. Satıcıya sormanız gereken <b>6 soru.</b></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:40px">🔖 Kaydedin, teklif gelince açın →</p>'),
('karusel-bik-uyumlu-2','<span class="tag">SORU 1–2</span>'
 +K(1,'Reklam alanları işaretli mi?','Yeni teknik kılavuzda reklam alanlarının kodda işaretlenmesi isteniyor (data-bik-reklam).','“Sitemde bir reklam alanının kodunu gösterir misiniz?”')
 +K(2,'“Mahreç” yerine “kaynak” var mı?','Haberde kaynağın belirtildiği alan, kılavuzda “kaynak” olarak geçiyor.','“Haber formunda kaynak alanı nerede?”')),
('karusel-bik-uyumlu-3','<span class="tag">SORU 3–4</span>'
 +K(3,'Yazar ve bölüm etiketi her haberde mi?','Haberin yazarı ve kategorisi sayfada etiketle belirtilmeli (articleAuthor / articleSection).','“Bir haberimde yazar etiketi nasıl görünüyor?”')
 +K(4,'İLANBİS’e ne bildirilecek?','Site haritası ve kategori adresleri İLANBİS üzerinden bildiriliyor.','“Bu adresleri panelden alabiliyor muyum?”')),
('karusel-bik-uyumlu-4','<span class="tag">SORU 5</span>'
 +K(5,'Yapay zekâ yazıyorsa, son söz kimde?','Resmî Gazete, 19 Aralık 2026: emek katılmadan, otomatik üretilen içerik özgün sayılmıyor.','“Yapay zekâ haberi tek tıkla mı yayınlıyor, yoksa önerip editöre mi bırakıyor?”')
 +'<div class="box" style="font-size:36px;margin-top:56px">“Tek tıkla yüzlerce haber” vaadi,<br>BİK açısından <span class="red">sayılmayan haber</span><br>demek olabilir.</div>'),
('karusel-bik-uyumlu-5','<span class="tag">SORU 6</span>'
 +K(6,'Kural yine değişirse kim öder?','Yönetmelikte bazı hükümler 1 Ocak 2027’de, bazıları 1 Temmuz 2027’de başlıyor. Değişiklik bitmedi.','“Bu güncellemeler pakete dahil mi, ayrı ücretli mi? Yazılı verir misiniz?”')
 +'<div class="box" style="font-size:36px;margin-top:56px">Asıl soru bugün uyumlu olması değil;<br><span class="green">6 ay sonra da uyumlu kalması.</span></div>'),
('karusel-bik-uyumlu-6','<span class="tag">CEVAPLARI YAZIN</span><h2 style="font-size:60px;margin-top:40px">Satıcı “hepsi var” derse:<br><span class="red">ekranda gösterin</span> deyin.</h2>'
 '<table class="tb"><tr><th></th><th>Gösterdi</th><th>Söyledi</th><th>Ücretli</th></tr>'
 +''.join(f'<tr><td class="q">{q}</td><td><span class="ck"></span></td><td><span class="ck"></span></td><td><span class="ck"></span></td></tr>' for q in ['1 · Reklam işareti','2 · Kaynak alanı','3 · Yazar/bölüm etiketi','4 · İLANBİS adresleri','5 · Son onay editörde','6 · Güncelleme dahil'])
 +'</table><p class="note">Kuralların ayrıntısı için BİK duyurularını esas alın. Bu liste teklif karşılaştırmak içindir.</p>'),
('karusel-bik-uyumlu-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:64px;margin-top:50px">Uyumu<br>sözle değil,<br><span class="green">panelde görün.</span></h2>'
 '<p style="font-size:35px">BİK 2027 için reklam alanları, künye, İLANBİS site haritası ve kategori adresleri panelde hazır; yapay zekâ önerir, son onay editörde.</p>'
 '<div class="box" style="font-size:38px;margin-top:30px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:28px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:18px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-okur-20-saniye','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:80px">Okur habere girdi,<br>3 saniyede çıktı.<br><span class="red">BİK onu<br>saymayabilir.</span></h1>'
 '<p style="font-size:36px;margin-top:30px">Yeni düzenlemede trafik okur bazlı: sitenin kategorisine göre <b>20 ya da 40 saniye</b> kalan okur sayılıyor.</p>'
 '<ul style="margin-top:46px"><li><i>1</i>Asıl bilgi ilk paragrafta olsun</li><li><i>2</i>Reklam haberin üstünü kapatmasın</li><li><i>3</i>Paragraf arasına ilgili haber koyun</li><li><i>4</i>Sayfa telefonda hızlı açılsın</li></ul>'
 '<div class="box" style="margin-top:0;font-size:32px;text-align:center">Teleks’te ilgili haber kutuları paragraf aralarına girer, <span class="green">reklam kodları ilk etkileşimde</span> çalışır.</div>'
 '<p class="note" style="text-align:center">Süre ayrıntısı için BİK duyurusuna bakın.</p>'),
('hikaye-kampanya-7-gun','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’ye<br><span class="red">7 gün var.</span><br>Paneli yine<br>ertelemeyin.</h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Riski biz alıyoruz.</p>'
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
