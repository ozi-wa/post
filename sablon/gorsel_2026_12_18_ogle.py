import asyncio,os
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-18/'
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
('karusel-baslik-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:96px">Haberi<br>önce siz<br>girdiniz.<br><span class="red">Tıklanan<br>onunki oldu.</span></h1>'
 '<p style="font-size:42px;margin-top:46px">Çoğu zaman fark haberde değil, <b>başlıkta.</b></p>'
 '<p style="font-size:42px;margin-top:24px">Haber başlığında <b>6 kural.</b></p>'
 '<p class="green" style="font-weight:800;font-size:38px;margin-top:46px">🔖 Kaydedin, başlık yazarken açın →</p>'),
('karusel-baslik-2','<span class="tag">İLK KELİMELER</span>'
 +K(1,'Asıl bilgi başta','Uzun başlık arama sonucunda ve telefonda kesilebilir. Kesilen kısımda haber kalmasın.','Ne oldu, ilk 4–5 kelimede.')
 +EX('Dün akşam saatlerinde ilçemizde meydana gelen olayda, sürücü…','Merkez’de devrilen tırın sürücüsü yaralandı')
 +K(2,'Yer adı yazın','Okur “Merkez” diye değil, ilçe ve mahalle adıyla arıyor.','Şehir, ilçe, mahalle adı başlıkta.')
 +'<p class="note" style="margin-top:14px">Örnek başlıklar temsilidir.</p>'),
('karusel-baslik-3','<span class="tag">TIK TUZAĞI</span>'
 +K(3,'“Bakın ne oldu” yazmayın','Google, Discover için yanıltıcı ya da abartılı başlıklardan kaçınılmasını istiyor. Okur da bir kez kandırılır.','Merakı olgu ile uyandırın.')
 +EX('ŞOK! Herkes bunu konuşuyor… Bakın ne oldu!','Belediye otobüs ücretlerine yeni tarife: öğrenci bileti değişmedi')
 +BX('Başlık bir <span class="red">söz</span> verir. Haber o sözü <span class="green">ilk paragrafta</span> tutmazsa okur geri döner.')),
('karusel-baslik-4','<span class="tag">BİÇİM</span>'
 +K(4,'Her başlık tek olsun','Aynı başlıkla iki haber açmayın. Google her sayfanın kendine özgü bir başlığı olmasını öneriyor.','Gelişme varsa başlığa yeni bilgiyi yazın.')
 +K(5,'Büyük harf ve ünlem yağmuru yok','TÜMÜ BÜYÜK HARF bağırır, okunmaz. Üç ünlem güven sarsar.','Normal cümle düzeni, en fazla bir vurgu.')
 +BX('Okur sizi <span class="green">sakin ve net</span> başlıktan tanır. Bağıran başlık her sitede var.')),
('karusel-baslik-5','<span class="tag">SON KONTROL</span>'
 +K(6,'Sesli okuyun','Tek nefeste okunmuyorsa uzundur. Anlamak için ikinci kez okuyorsanız karışıktır.','Kısaltın, dolgu kelimeyi atın, tek bilgi bırakın.')
 +'<div class="box" style="font-size:36px;margin-top:56px">Kendinize sorun:<br><b>“Bu başlığı görüp de haberi okumayan biri, yine de olayı öğrenmiş olur mu?”</b><br><span class="green">Cevap evetse başlık doğru.</span></div>'),
('karusel-baslik-6','<span class="tag">ÖZET</span><h2 style="font-size:72px;margin-top:40px">Yayından önce<br>6 soru.</h2><ul class="cl" style="margin-top:44px">'
 '<li><i></i>Asıl bilgi ilk kelimelerde mi?</li><li><i></i>Yer adı var mı?</li><li><i></i>Tık tuzağı kelime var mı?</li><li><i></i>Başlık sitede tek mi?</li><li><i></i>Büyük harf, ünlem temiz mi?</li><li><i></i>Sesli okuyunca anlaşılıyor mu?</li></ul>'
 '<p class="green" style="font-weight:800;font-size:36px;margin-top:10px">Muhabirinize, editörünüze gönderin.</p>'),
('karusel-baslik-7','<span class="tag">TELEKS’TE</span><h2 style="font-size:72px;margin-top:50px">Boş sayfaya<br>bakmazsınız.</h2>'
 '<p style="font-size:38px">Haberi yazınca yapay zekâ <b>başlık ve spot önerir.</b> Seçen, düzelten, yayınlayan siz olursunuz. Karar editörde.</p>'
 '<div class="box" style="font-size:38px;margin-top:40px;text-align:center"><span class="green">1 ay kullanın,</span> memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:116px;font-size:48px;margin-top:34px">'+WA+'0850 307 55 13</div>'
 '<p style="text-align:center;font-size:34px;margin-top:22px;font-weight:800">teleks.com.tr</p>'),
]
S=[
('hikaye-ipucu-gorsel-adi','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:80px;font-size:84px">Haber görselini<br><span class="red">“IMG_4521.jpg”</span><br>diye mi<br>yüklüyorsunuz?</h1>'
 '<p style="font-size:40px;margin-top:40px">Google görseli dosya adından ve açıklamasından anlar.</p>'
 '<ul style="margin-top:46px"><li><i>1</i><span>Dosya adı haberi anlatsın: <b>sahil-yangin.jpg</b></span></li><li><i>2</i>Görsele kısa bir açıklama (alt metin) yazın</li><li><i>3</i>Görsel, haberin konusuyla gerçekten ilgili olsun</li><li><i>4</i>Büyük ve net görsel seçin, logolu ekran görüntüsü değil</li></ul>'
 '<div class="box" style="margin-top:0;font-size:34px;text-align:center">Teleks’te görsel dosya adı <span class="green">haber başlığından</span> kendiliğinden üretilir.</div>'),
('hikaye-kampanya-2027-panel','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">2027’yi<br>yine aynı<br>panelle mi<br><span class="red">açacaksınız?</span></h1>'
 '<p style="font-size:44px;margin-top:40px;font-weight:800">Denemenin bedelini siz ödemeyin.</p>'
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
