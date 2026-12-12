import asyncio
from playwright.async_api import async_playwright
OUT='/home/claude/post/gorseller/2026-12-12/'
CSS='''*{margin:0;padding:0;box-sizing:border-box}body{font-family:Montserrat,sans-serif;color:#fff;background:#0b1530;overflow:hidden;position:relative}
.bgg{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.045) 2px,transparent 2px);background-size:90px 90px}
.gl{position:absolute;width:1300px;height:1300px;border-radius:50%;background:radial-gradient(circle,rgba(41,98,255,.35),transparent 65%);left:-300px;top:100px}
.gl2{position:absolute;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,rgba(225,29,46,.2),transparent 65%);right:-300px;bottom:-300px}
.c{position:absolute;inset:0;padding:90px 80px}
.tag{display:inline-block;background:#e11d2e;font-weight:900;font-size:30px;letter-spacing:3px;padding:12px 26px;border-radius:14px}
.n{position:absolute;right:80px;top:90px;font-weight:800;font-size:30px;opacity:.6}
h1{font-weight:900;font-size:92px;line-height:1.04;letter-spacing:-2px;margin-top:60px}
h2{font-weight:900;font-size:82px;line-height:1.08;letter-spacing:-1.5px;margin-top:50px}
p{font-weight:600;font-size:40px;line-height:1.38;margin-top:36px;opacity:.92}
.red{color:#ff2d3f}.green{color:#2ee57a}
ul{list-style:none;margin-top:70px}li{display:flex;gap:26px;align-items:flex-start;font-weight:700;font-size:48px;line-height:1.3;margin-bottom:46px}
li i{flex:none;width:54px;height:54px;border-radius:50%;background:#2ee57a;color:#0b1530;font-style:normal;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center;margin-top:-4px}
.foot{position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:30px;opacity:.75}
.foot b{font-weight:900;letter-spacing:5px}
.box{margin-top:50px;border:3px solid rgba(255,255,255,.2);background:rgba(255,255,255,.06);border-radius:30px;padding:40px 44px;font-weight:700;font-size:46px;line-height:1.38}
.wa{display:flex;align-items:center;justify-content:center;gap:22px;background:#25d366;border-radius:80px;height:130px;font-weight:900;font-size:54px;margin-top:50px}
.note{font-weight:600;font-size:28px;opacity:.6;margin-top:30px;line-height:1.35}
'''
WA='<svg width="60" height="60" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.6 11.6 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.6-.3z"/></svg>'
def page(body,w,h,i=None,tot=7):
    n=f'<div class="n">{i}/{tot}</div>' if i else ''
    foot='<div class="foot"><b>TELEKS<span class="red">.</span></b><span>teleks.com.tr</span></div>'
    return f'<html><head><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style></head><body><div class="bgg"></div><div class="gl"></div><div class="gl2"></div><div class="c">{n}{body}</div>{foot}</body></html>'
T='<span class="tag">HABERCİYE İPUCU</span>'
def q(no,t,s): return f'<div class="box" style="margin-top:40px"><div style="display:flex;gap:26px;align-items:flex-start"><span style="flex:none;width:76px;height:76px;border-radius:50%;background:#e11d2e;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:42px">{no}</span><div><div style="font-weight:900;font-size:50px;line-height:1.15">{t}</div><div style="font-weight:600;font-size:36px;opacity:.8;margin-top:16px;line-height:1.35">{s}</div></div></div></div>'
K=[
f'{T}<h1 style="margin-top:140px">Haber yazılımı<br>alırken sorulacak<br><span class="red">7 soru</span></h1><p style="font-size:46px;margin-top:60px">Fiyat listesine bakmadan önce<br><b class="green">bunları netleştirin.</b></p><p class="note" style="margin-top:150px;font-size:34px">Kaydedin, teklif alırken açın →</p>',
f'{T}{q(1,"Lisans tek seferlik mi, her yıl mı ödeniyor?","Yıllık yenileme varsa 3 yıllık toplamı hesaplayın.")}{q(2,"Sunucu (hosting) fiyata dahil mi?","Ayrıysa aylık tutarı ve sunucunun gücünü sorun.")}',
f'{T}{q(3,"Mobil uygulama hangi pakette?","Sadece en üst pakette mi, ayrı modül mü? Ücreti ne?")}{q(4,"Google Haberler ve BİK teknik kuralları hangi pakette?","Haber site haritası ve yapılandırılmış veri baştan hazır mı?")}',
f'{T}{q(5,"Eski sitem taşınıyor mu?","İçerikler taşınıyor mu, eski linkler yönlendiriliyor mu? Ücretli mi?")}{q(6,"Modüller ek ücretli mi?","Reklam alanları, sosyal medya paylaşımı, yapay zekâ ayrı mı satılıyor?")}',
f'{T}{q(7,"Destek nasıl veriliyor?","Sorun olduğunda kime, nasıl ulaşacaksınız? Telefon, WhatsApp, e-posta?")}<div class="box" style="margin-top:60px;font-size:42px;border-color:rgba(46,229,122,.6)">İpucu: Cevapları <span class="green">yazılı</span> isteyin ve teklifleri <span class="green">aynı tabloda</span> karşılaştırın.</div>',
f'<span class="tag" style="background:#2ee57a;color:#0b1530">TELEKS’İN CEVAPLARI</span><ul style="margin-top:50px"><li style="font-size:40px;margin-bottom:30px"><i>1</i>Tek seferlik lisans: 30.000 ₺ + KDV</li><li style="font-size:40px;margin-bottom:30px"><i>2</i>Hosting ayrı, aylık 800 ₺’den başlayan</li><li style="font-size:40px;margin-bottom:30px"><i>3</i>Mobil uygulama ek modül: 10.000 ₺</li><li style="font-size:40px;margin-bottom:30px"><i>4</i>Google Haberler site haritası, yapılandırılmış veri, BİK teknik kuralları altyapısı hazır</li><li style="font-size:40px;margin-bottom:30px"><i>5</i>İçerik taşıma ücretsiz, eski linkler yönlendirilir</li><li style="font-size:40px;margin-bottom:30px"><i>6</i>Reklam, sosyal paylaşım, yapay zekâ dahil tüm modüller lisansta (mobil uygulama hariç)</li><li style="font-size:40px;margin-bottom:30px"><i>7</i>WhatsApp ve telefon desteği</li></ul>',
f'<h2 style="margin-top:60px">7 sorunun cevabını<br><span class="green">yazılı olarak alın.</span></h2><ul style="margin-top:50px"><li><i>✓</i>Size uygun teklifi birlikte çıkaralım</li><li><i>✓</i>Şimdi geç, 1 ay sonra öde</li><li><i>✓</i>Memnun kalmazsanız ödemezsiniz</li></ul><div class="wa">{WA}0850 307 55 13</div>',
]
S=[
('hikaye-soru-oncelik','<span class="tag">SORU</span><h1 style="margin-top:170px;font-size:96px">Haber yazılımı<br>seçerken sizin için<br><span class="red">en önemlisi ne?</span></h1>'
 '<div class="box" style="margin-top:80px;font-size:48px">A) Fiyat</div><div class="box" style="margin-top:28px;font-size:48px">B) Google’da görünürlük</div><div class="box" style="margin-top:28px;font-size:48px">C) Hızlı destek</div><div class="box" style="margin-top:28px;font-size:48px">D) Kolay haber girişi</div>'
 '<p style="margin-top:60px;text-align:center;font-weight:800">Harfi yazın 👇</p>'),
('hikaye-kampanya-2027',f'<span class="tag" style="background:#2ee57a;color:#0b1530">KAMPANYA</span><h1 style="margin-top:190px;font-size:100px">2027’ye<br><span class="red">yeni haber sitesiyle</span><br>girin.</h1><h1 style="margin-top:50px;font-size:110px;letter-spacing:-3px">Şimdi geç,<br><span class="green">1 ay sonra öde.</span></h1>'
 '<ul style="margin-top:60px"><li><i>✓</i>Siteniz taşınır, ayarlar yapılır</li><li><i>✓</i>1 ay kullanın; memnun kalmazsanız ödemezsiniz</li></ul>'
 f'<div class="wa">{WA}0850 307 55 13</div>'),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,k in enumerate(K,1):
            await pg.set_content(page(k,1080,1350,i,len(K))); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}karusel-7-soru-{i}.jpg',type='jpeg',quality=92)
        await pg.set_viewport_size({'width':1080,'height':1920})
        for n,s in S:
            await pg.set_content(page(s,1080,1920)); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}{n}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
