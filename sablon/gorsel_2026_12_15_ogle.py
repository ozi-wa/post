import asyncio,re
from playwright.async_api import async_playwright
src=open('/home/claude/post/sablon/gorsel_2026_12_13_ogle.py').read()
exec(src.split('S=[')[0])  # CSS, WA, page
OUT='/home/claude/post/gorseller/2026-12-15/'
CSS+='''
.k{display:flex;gap:30px;align-items:flex-start;margin-top:46px}
.k .no{flex:none;width:96px;height:96px;border-radius:24px;background:#e11d2e;font-weight:900;font-size:52px;display:flex;align-items:center;justify-content:center}
.k h3{font-weight:900;font-size:56px;line-height:1.1;letter-spacing:-1px}
.k p{font-size:35px;margin-top:16px;line-height:1.36}
.chk{font-weight:800;font-size:31px;color:#2ee57a;margin-top:14px}
.cl li{font-size:40px;margin-bottom:26px}.cl li i{background:transparent;border:4px solid #2ee57a;color:#2ee57a;width:50px;height:50px}
'''
T=7
def K(no,h,p,c): return f'<div class="k"><div class="no">{no}</div><div><h3>{h}</h3><p>{p}</p><div class="chk">☐ {c}</div></div></div>'
C=[
('karusel-2027-kontrol-1','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:90px;font-size:100px">2027’ye<br>girmeden<br>haber sitenizde<br><span class="red">7 kontrol</span></h1><p style="font-size:44px;margin-top:50px">31 Aralık’a kadar 30 dakikanızı ayırın.<br>Ocak’ta sürpriz yaşamayın.</p><p class="green" style="font-weight:800;font-size:40px;margin-top:60px">🔖 Kaydedin, tek tek işaretleyin →</p>'),
('karusel-2027-kontrol-2','<span class="tag">GOOGLE</span>'+K(1,'Search Console','“Sayfalar” raporunda dizine eklenmeyen haberlerin nedenine bakın. “Güvenlik ve manuel işlemler” boş mu?','Uyarı yok')+K(2,'Haber site haritası','Google Haberler site haritası yalnızca son 2 günün haberlerini, en fazla 1.000 adres içermeli. Site haritaları bölümünde durumu “Başarılı” mı?','Site haritası güncel')),
('karusel-2027-kontrol-3','<span class="tag">ARŞİV</span>'+K(3,'Yedek kimde?','Son yedek ne zaman alındı? Sadece yazılım firmasının sunucusunda mı, yoksa sizin hesabınızda da var mı? Bir kez geri yüklemeyi deneyin; denenmemiş yedek, yedek değildir.','Yedek benim elimde')+'<div class="box" style="font-size:38px;margin-top:70px">Yıllarca girdiğiniz haberler sitenizin tek gerçek sermayesi. <span class="red">Anahtarı başkasında olmasın.</span></div>'),
('karusel-2027-kontrol-4','<span class="tag">HIZ</span>'+K(4,'Mobil hız','PageSpeed Insights’ta mobil sonucunuza bakın. Google’ın “iyi” eşikleri: LCP ≤ 2,5 sn · INP ≤ 200 ms · CLS ≤ 0,1. Reklam kodları sayfayı kilitliyor mu?','Üçü de yeşil')+K(5,'SSL ve https','Sertifikanın bitiş tarihine bakın. http adresleri https’ye gidiyor mu? Haberlerde http görsel kalmasın.','Kilit simgesi sorunsuz')),
('karusel-2027-kontrol-5','<span class="tag">GELİR</span>'+K(6,'ads.txt','siteniz.com/ads.txt açılıyor mu? AdSense’in verdiği satır içinde mi? AdSense panelinde ads.txt uyarısı varsa gelir kaçırıyor olabilirsiniz.','ads.txt doğru')+'<span class="tag" style="margin-top:60px">MEVZUAT</span>'+K(7,'BİK 1 Ocak 2027','Teknik kurallardaki değişiklikleri resmi duyurudan okuyun. Künye, reklam alanları, İLANBİS’e bildirilecek site haritası ve kategori adresleri hazır mı?','BİK listesi tamam')),
('karusel-2027-kontrol-6','<span class="tag">ÖZET</span><h2 style="font-size:76px">Kaydedin, ekibinize<br>gönderin.</h2><ul class="cl" style="margin-top:50px"><li><i></i>Search Console temiz</li><li><i></i>Haber site haritası güncel</li><li><i></i>Yedek benim elimde</li><li><i></i>Mobil hız yeşil</li><li><i></i>SSL / https sorunsuz</li><li><i></i>ads.txt doğru</li><li><i></i>BİK 2027 hazır</li></ul>'),
('karusel-2027-kontrol-7','<span class="tag">2’DEN FAZLA BOŞ KUTU MU?</span><h2 style="font-size:78px">Bunları her yıl<br>elle kovalamak<br><span class="red">zorunda değilsiniz.</span></h2><p style="font-size:38px">Teleks’te Google Haberler site haritası, BİK 2027 uyumu ve her gün kendi Google Drive’ınıza yedek hazır gelir.</p><div class="box" style="font-size:40px;margin-top:40px;text-align:center"><span class="green">1 ay kullanın,</span><br>memnun kalmazsanız ödemeyin.</div><div class="wa" style="height:120px;font-size:50px;margin-top:40px">'+WA+'0850 307 55 13</div>'),
]
S=[
('hikaye-ipucu-chatgpt-5-kural','<span class="tag">HABERCİYE İPUCU</span><h1 style="margin-top:90px;font-size:80px">ChatGPT’ye<br>haber yazdırırken<br><span class="red">5 kural</span></h1>'
 '<ul style="margin-top:60px"><li><i>1</i>Bilgiyi siz verin; yapay zekâ teyit etmez, siz edin</li><li><i>2</i>İsim, unvan, tarih ve rakamı tek tek kontrol edin</li><li><i>3</i>“Şok, flaş, olay” abartısını silin</li><li><i>4</i>Kendi gözleminizi, alıntınızı, yerel ayrıntıyı ekleyin</li><li><i>5</i>Son onay her zaman editörde</li></ul>'
 '<div class="box" style="margin-top:10px;font-size:36px;text-align:center">Teleks panelinde <span class="green">yapay zekâ izi göstergesi</span>, metniniz “makine” kokuyorsa yazarken uyarır.</div>'),
('hikaye-kampanya-demo','<span class="tag">KAMPANYA</span><h1 style="margin-top:110px;font-size:86px">Demo panelde<br>her yazılım<br><span class="red">güzel görünür.</span></h1>'
 '<p style="font-size:46px;margin-top:40px;font-weight:800">Siz kendi haberlerinizle,<br>kendi trafiğinizle deneyin.</p>'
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
