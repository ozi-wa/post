# Teleks özellik bilgisi (sürüm geçmişinden, v1.0.1–v1.0.27, 23.10–12.12.2026)

Kaynak: Oğuzhan'ın 12.12.2026'da paylaştığı panel sürüm geçmişi. Repo herkese açık olduğu için ham metin değil, yalnızca
içerikte kullanılabilecek müşteriye dönük özellikler burada. Teknik altyapı/güvenlik ayrıntılarını (sunucu, iç servis adları,
dosya yolları) paylaşımlarda kullanma. "Deneme" diye işaretli özellikleri "yeni / deneme aşamasında" diye anlat.
Özellik adlarını panelde geçtiği gibi kullan; rakam uydurma, aşağıdaki rakamlar sürüm notunda geçen rakamlardır.

## Yeni ve dikkat çekici (Aralık 2026) — içerik için en taze malzeme
- **Canlı haberde maç kartı** (v1.0.25–26): canlı anlatılan Süper Lig maçında haberin üstünde skor, golcüler ve dakikaları,
  maç durumu (1. YARI / DEVRE ARASI / MAÇ SONU), ilk 11'ler, yedekler, teknik sorumlular, stadyum ve hakemler (VAR/AVAR).
  Maç açılır listeden seçilir; veriler maç saatinde dakikada bir yenilenir, okurun ekranında skor sayfa yenilenmeden güncellenir.
  Telefonda kadrolar "Kadrolar ve hakemler" altında kapalı gelir. Gelişmeleri editör yine madde madde girer.
- **Manşet kilitleme** (v1.0.24): bir manşeti sırasına sabitle; yeni manşetler, ajans haberleri, sürükle-bırak onu yerinden oynatmaz.
- **Kategori sayfası şablonları** (v1.0.27): kategoriye konuya uygun kartlar ekleyen "Sayfa şablonu".
- **Google Drive yedeği** (v1.0.23): sitenin tüm içeriği (haberler, görseller, galeriler, köşe yazarları, sayfalar, reklamlar…)
  her gün kendiliğinden kendi Google Drive'ınıza, ay ay zip olarak. Açık biçim (zip/JSON). Teleks yalnızca kendi yedek klasörünü görür.
  Yedek alınamazsa panelde uyarı + e-posta. → "Arşiviniz sizin" mesajı.
- **Yapay zekâ izi göstergesi** (v1.0.23): haber metni yazarken Türkçe yapay zekâ dedektörüne ölçtürülür; "AI %20 · İnsan %80"
  gibi gösterge (yeşil/sarı/kırmızı). Kırmızıysa kendi bilgileriniz, alıntılar, yerel ayrıntılar eklemeniz önerilir.
  Kesin hüküm değil, editöre ipucu; okura gösterilmez; metinler saklanmaz. 50 kelimeden kısa metin ölçülmez.
  NOT: "Haber AI eklentisi açık sitelerde" çalışıyor — pakete dahil mi, ek mi belli değil; paylaşımda fiyat/paket iddiası yapma.
- **Panel menüsünde Favoriler**, Genel Bakış'ta her açılışta yeni bir söz (v1.0.22–23).
- **Canlı gelişmelerde zengin editör** (kalın, bağlantı, liste, alıntı); ileri saatli gelişme girilemez (v1.0.22).
- **10 yeni header** (v1.0.21; toplamda 20+ header, footer/manşet/sürmanşet/kategori için 5'er yeni tasarım, Video ve Foto Galeri modülleri).
- **Aynı görsel iki kez kaydedilmiyor**; yapay zekâ görselleri WebP'ye (3–4 MB PNG → ~600 KB) (v1.0.20).
- **WhatsApp'ta haber görseli düzgün çıkıyor**: paylaşımda 1200 px hafif kopya (~150–250 KB) (v1.0.19).

## Yapay zekâ
- **Yapay zekâ bağlayıcısı (deneme)**: ChatGPT, Claude gibi uygulamayı siteye bağlayıp sohbetten yönetmek ("bugünkü haberleri listele",
  "taslak yaz, bu görseli kapağa koy, yarın 09.00'da yayınla"). Her sitede ayrıca açılır (destekle iletişim). Erişim seviyesi seçilir:
  Okuma / İçerik (taslak, yayınlayamaz) / Yayın / Site yönetimi. Panel yetkisinin dışına çıkamaz; her işlem kullanıcı adıyla kayda geçer.
  Raporlar sorulabilir: okunma, trafik kaynağı, en çok okunanlar, Google tıklamaları, 404'ler.
- **Panel asistanı (deneme)**: panel köşesinde sohbet ("son haberi manşetin başına al", "dünkü kar haberini yayından kaldır").
- Bağlayıcıdan canlı haber açma/kapama, gelişme ekleme; sosyal medyaya farklı görsel ("bu haberi Instagram'da şu fotoğrafla paylaş").
- Yapay zekâ başlık ve spot önerileri.

## Sosyal medya ve dağıtım
- Facebook sayfası, Instagram (işletme/içerik üreticisi) ve Threads'e otomatik paylaşım; her platform ayrı aç/kapa, haber bazında seçim,
  "Tekrar dene", son paylaşımlar ve hata nedeni listesi. Threads bağlantısı 60 gün geçerli, kendiliğinden yenileniyor.
- Ana sayfa linki paylaşılınca logo kartı (1200×630).
- Mobil uygulama (ek modül) olan sitelerde panelden anlık bildirim (tüm okurlar / kategori takipçileri / test cihazları), açılma sayıları,
  haber formunda "Uygulamaya bildirim gönder" anahtarı; uygulamada hava, namaz, eczane, döviz/altın, akaryakıt, puan durumu, deprem, gazete manşetleri.

## Google / SEO / BİK
- Google Haberler site haritası yalnızca Google'a açık haberleri gönderir; yayıncı adı = marka adı; yayıncı logosu 112×112 şartına uygun.
- Haber sayfasında "Google'da tercih edilen kaynak olarak ekle" şeridi (görselin hemen altında).
- Editör profil sayfası (/ad-soyad-kimdir) ve yazarın gerçek kişi olarak Google'a bildirilmesi (Haberler/Discover güven sinyali);
  yayın ilkeleri, etik ilkeler, düzeltme politikası, künye sayfaları da bildirilir.
- Kategoriye "Haberlerin konumu" (yerel haber → Google'a o şehirde geçen haber olarak bildirilir).
- "Tanıtım / sponsorlu içerik" kategorisi: Google'a sponsorlu bildirilir, Haberler site haritasına girmez, okura etiket gösterir.
- Bağlantı başına dofollow/nofollow/sponsored/ugc; Dış Bağlantılar (backlink) sayfası.
- "Benzer haber" uyarısı (kök kelimelerle; aynı gün aynı konu varsa güncellemeyi önerir).
- Link değişince eski link 301 ile yenisine; zincir oluşmaz. Eski AMP adresleri, /index.php adresleri, büyük harf/eğik çizgi varyasyonları 301.
  404 listesi, tek tık "410 yap", tek düğmeyle temizleme. Taşınan siteler için eski link kalıplarına özel yönlendirme.
- Servis sayfaları (hava, eczane, döviz…) kopya içerik sayılmasın diye varsayılan olarak dizine kapalı.
- llms.txt ve yapay zekâ ajanları için kaynak kataloğu.
- **BİK 1 Ocak 2027 Teknik Kurallar Tebliği değişikliklerine uyum** (v1.0.10): reklam alanları, künye alanı, video/galeri içerik türü,
  İLANBİS'e bildirilecek site haritası ve kategori adresleri panelde hazır.

## Hız (Core Web Vitals)
- Reklam kodları (AdSense, Admatic…) ve özel kodlar ilk etkileşimde ya da en geç 4 sn sonra çalışır (sürüm notundaki örnek: mobil PageSpeed
  80'lerden 46'ya düşüren durum giderildi).
- Manşet görseli önceden yükleniyor (LCP); aşağıdaki modüllerin görselleri ekrana yaklaşınca iniyor; slaytlar ilk etkileşimde dönmeye başlıyor.
- Gazete manşetleri kapakları küçük WebP (~25 KB/kapak; yavaş bağlantıda ~30 sn → ~9 sn).
- Tüm haber görselleri 16:9, 1600×900 önerisi; görsel hiçbir yerde kırpılmıyor (boşluk bulanık kopyayla dolar).

## Editör ve yayın akışı
- Manşet Yönetimi, manşet kilitleme, planlanmış manşet yayına girince 1. sıraya geçer, en fazla 25 manşet.
- Yeni haberde Son dakika/Manşet/Sürmanşet işaretsiz gelir (yanlışlıkla manşete düşmez). Yayın saati, yayınlandığı an.
- İşaretler sütunu (SD, M, SM, ÖÇ, AS, İ) tek tıkla aç/kapa; toplu işlem.
- İlgili haber kutuları (paragraf aralarına), Çok Okunanlar süre seçimi (24 saat / 7 gün / 30 gün / tüm zamanlar), sonsuz haber (isteğe bağlı).
- X, Facebook, YouTube linki yapıştırınca gömme. Görsel dosya adı başlıktan üretilir (Google Görseller).
- Önizleme: yayında olmayan haber, yalnızca panel kullanıcısına, 12 saat geçerli, noindex.
- Bildirim zili, haftalık (pazartesi 08:00) ve aylık rapor, panelden destek talebi, "Kesintisiz yayında" sayacı, Hesabım, iki adımlı doğrulama.
- Panel adresi siteniz.com/teleks.
- Sağ sütun "Siteyi tasarla"dan düzenlenir: Hava Durumu, Namaz Vakitleri, Nöbetçi Eczane, Akaryakıt, Puan Durumu, Son Depremler, E-Bülten…
- Haber sayfasında "Dinle" (sesli okuma), künye şeridi (yayınlanma/güncellenme/okuma süresi).

## Bu bilgilerden çıkan içerik fikirleri (konu havuzuna eklendi)
1. Reels: "Maçı canlı anlatırken skoru elle mi güncelliyorsunuz?" → maç kartı (Süper Lig haftası öncesi/maç günü paylaş).
2. Reels/karusel: "Arşiviniz kimde?" → her gün kendi Google Drive'ınıza otomatik yedek.
3. Karusel: "Haberiniz yapay zekâ kokuyor mu?" → yapay zekâ izi göstergesi + insan dokunuşu ipuçları (alıntı, yerel ayrıntı, kendi gözlem).
4. Reels: "Manşetiniz kendi kendine kayıyor mu?" → manşet kilitleme.
5. Karusel: "BİK 1 Ocak 2027 değişiklikleri: kontrol listesi" (önceki havuzdaki BİK 2027 konusunu bu bilgilerle güçlendir).
6. Hikâye ipucu: "WhatsApp'ta haber görseliniz çıkmıyor mu?" (büyük PNG → hafif kopya).
7. Karusel: "Google'da tercih edilen kaynak olun" + editör profil sayfası.
8. Reels: "Sosyal medyaya tek tek mi atıyorsunuz?" — otomatik paylaşım (10.12'de işlendi; Threads/Instagram ayrıntısıyla 17.12 sonrası tekrar edilebilir).
9. Hikâye serisi: "Bu hafta Teleks'e ne geldi?" — sürüm notlarından haftalık 3 madde (her Cuma/Cumartesi).
