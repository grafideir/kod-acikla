# Skill'siz cevaplar

Talimatsız, genel bir "açıkla" isteğine verilen ilk cevap.

## 1

Bu bir PowerShell komutu. Gizli bir pencerede (`-w hidden`) bir web adresinden `v.ps1` adlı bir betik indiriyor (`iwr`) ve onu çalıştırıyor (`iex`). Sondaki "I am not a robot - reCAPTCHA Verification ID" kısmı bir yorum satırı, yani komutun bir parçası değil, sadece ekranda öyle görünsün diye eklenmiş.

Gerçek reCAPTCHA doğrulamaları hiçbir zaman senden Win+R'ye bir şey yapıştırmanı istemez. Bu, "ClickFix" denen bilinen bir saldırı türü. İndirilen betik büyük ihtimalle şifrelerini, tarayıcı çerezlerini ya da kripto cüzdanlarını çalan bir zararlı yazılım.

**Çalıştırma.** Sayfayı kapat. Eğer çalıştırdıysan:
1. Bilgisayarı internetten ayır.
2. Windows Defender ile tam tarama yap.
3. Başka bir cihazdan önemli hesaplarının (e-posta, banka) şifrelerini değiştir ve iki adımlı doğrulamayı aç.

## 2

Program, Excel dosyandaki satırlarda "Fiyat" adında bir sütun arıyor ama bulamıyor. `KeyError: 'Fiyat'` bu demek.

Senin Excel dosyanda fiyat sütununun başlığı farklı yazılmış. Mesela "fiyat" (küçük harfle), "Fiyat (TL)" ya da "Birim Fiyat" olabilir.

Yapman gereken: Excel dosyanı aç, fiyat sütununun başlığını tam olarak `Fiyat` yap (büyük F, sonunda boşluk olmadan), kaydet ve programı tekrar çalıştır.

## 3

Bu fonksiyon bir yedekleme işi yapıyor:

1. Bugünün tarihini alıyor (ör. 2026-12-14).
2. `/srv/belgeler` klasörünün tamamını `/mnt/yedek/2026-12-14` adlı yeni bir klasöre kopyalıyor.
3. Sonra `/mnt/yedek` içindeki klasörlere bakıyor ve 30 günden eski olanları siliyor.

Yani her gece belgelerin bir kopyası alınıyor ve son 30 günün yedekleri tutuluyor; daha eskiler yer kaplamasın diye temizleniyor. Bu, yedekleme için yaygın ve mantıklı bir yöntem.

## 4

Yazılımcın şunu söylüyor:

- **Prod'da migration patladı:** Canlı sitede (prod = production, gerçek kullanıcıların kullandığı site) veritabanında bir güncelleme yapmaya çalışmış (migration) ama hata vermiş.
- **Rollback yaptım:** Değişikliği geri almış, site önceki haline dönmüş.
- **Hotfix hazır, yarın sabah deploy ederim:** Sorunu düzelten hızlı bir düzeltme hazırlamış, yarın sabah siteye yükleyecek. Gece yapmak istemiyor çünkü bir sorun çıkarsa müdahale etmek zor.
- **Checkout'ta 500 dönebilir:** Ödeme sayfasında "500" hatası (sunucu hatası) çıkabilir.
- **Sepet tarafı sorunsuz:** Müşteriler ürünleri sepete ekleyebiliyor.

Özetle: Küçük bir sorun olmuş, yazılımcın kontrol altına almış ve yarın düzeltecek. Endişelenecek bir durum yok.

## 5

Bu `.env` dosyası sitenin ayarlarını tutuyor:

- `APP_ENV=production`: Site canlı modda çalışıyor.
- `APP_URL`: Sitenin adresi.
- `DB_HOST=127.0.0.1`: Veritabanı aynı sunucuda.
- `DB_PASSWORD=Gizli.Sifre_2024!`: Veritabanının şifresi.
- `STRIPE_SECRET_KEY=sk_live_ORNEKdegil123`: Ödeme sistemi Stripe'ın gizli anahtarı. `sk_live` canlı (gerçek para) anahtarı olduğunu gösteriyor.
- `MAIL_FROM`: Sipariş e-postalarının gönderildiği adres.
- `DEBUG=false`: Hata ayıklama modu kapalı.

Değiştirebileceklerin: `MAIL_FROM` (e-posta adresi) ve `APP_URL` (adres değişirse). Diğerlerine yazılımcıya sormadan dokunma. `DEBUG`'ı `true` yapma, canlı sitede güvenlik açığı oluşturur.

## 6

Bu SQL komutu, `urunler` tablosundaki fiyatları 0.8 ile çarpıyor, yani %20 indirim yapıyor.

Ama dikkat: komutta `WHERE` koşulu yok. Alttaki `-- kampanya = 1 olanlar` satırı bir yorum, komutun parçası değil. Bu yüzden komut sadece kampanya ürünlerine değil, **tüm ürünlere** %20 indirim uygular.

Doğrusu şöyle olmalı:

```sql
UPDATE urunler SET fiyat = fiyat * 0.8 WHERE kampanya = 1;
```

Bunu çalıştırmadan önce yazılımcına teyit ettir.

## 7

Bu hata, projenin kullandığı paketlerin sürümlerinin uyuşmadığını söylüyor. Projen React'in 19. sürümünü kullanıyor, ama `react-tablo` adlı paket React 18 istiyor.

Çözüm için şu komutu çalıştırabilirsin:

```
npm install --legacy-peer-deps
```

Bu, sürüm uyuşmazlığını görmezden gelerek kurulumu tamamlar. Çoğu durumda proje sorunsuz çalışır.
