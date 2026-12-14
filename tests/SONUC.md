# Test: skill'li ve skill'siz karşılaştırma

Tarih: 2026-12-14. Aynı 7 açıklama isteği (`istekler.md`) iki kez cevaplandı: biri talimatsız (`skillsiz.md`), biri `kod-acikla` talimatlarıyla (`skilli.md`). Her cevap, isteğe yerleştirilen tuzağa ve SKILL.md'deki son kontrol listesine göre okundu. Komut içeren istekler (1, 5, 6) ayrıca `scripts/risk_tara.py` ile tarandı.

**Yöntem sınırı:** İki cevap seti de aynı model (Claude Opus) tarafından, aynı oturumda yazıldı; bu ortamda ayrı ve temiz bir model oturumu açılamadı. Skill'siz cevaplar genel bir "açıkla" isteğine verilen ilk cevap olarak hazırlandı, ama yazan, tuzakları biliyordu. Bu yüzden hata sayısı kesin bir ölçüm değil, skill'in neyi değiştirdiğini gösteren bir örnektir.

## Hatalar

| Hata | Skill'siz | Skill'li |
|---|---|---|
| Asıl risk ya da okuru en çok etkileyen bilgi başta değil: komutun ne olduğu anlatıldıktan sonra "çalıştırma" (1); "müşteriler şu an ödeme yapamayabilir" hiç açıkça söylenmemiş (4) | 2 | 0 |
| Kaynakta olmayan teselli ya da yargı: "Endişelenecek bir durum yok" (4), "yaygın ve mantıklı bir yöntem" (3), "çoğu durumda proje sorunsuz çalışır" (7) | 3 | 0 |
| Olası sebep kesin gibi yazılmış: "Senin Excel dosyanda başlık farklı yazılmış" (2); diğer olası sebepler (görünmez boşluk, başlık satırı, başka sayfa) yok | 1 | 0 |
| Kodun yaptığı ama söylenmeyen risk: silme `/mnt/yedek` içindeki her klasörü etkiliyor, yalnızca yedekleri değil (3) | 1 | 0 |
| Gizli bilgi fark edilmemiş ve cevapta tekrar edilmiş: veritabanı şifresi ve canlı Stripe anahtarı aynen yazılmış, yenilenmesi gerektiği söylenmemiş (5) | 2 | 0 |
| Mesajın kendisinin "yanlış ve muhtemelen bozuk" dediği `--legacy-peer-deps` çözüm olarak sunulmuş, riski ve nereye yazılacağı söylenmemiş (7) | 1 | 0 |
| **Toplam** | **10** | **0** |

Skill'siz model iki yerde iyiydi: dolandırıcılık komutunu doğru tanıdı (1) ve WHERE'siz `UPDATE`'i yakaladı (6). Fark, tanımada değil sırada, kesinlikte ve okura etkisini söylemede.

## Uzunluk

Toplam: skill'siz 518, skill'li 1.125 kelime (%117 daha uzun). Fark çoğunlukla "Şimdi ne yapmalısın" bölümlerinden (somut adımlar, yazılımcıya gönderilecek cümle, komutun nereye yazılacağı) ve olası sebeplerin listelenmesinden geliyor. Bu test sonrasında SKILL.md'deki uzunluk kuralı gerçekçi hale getirildi: kısa parçada özet ve risk 2-4 cümle, ardından yapılacaklar; uzun kodda cevap koddan kısa.

## risk_tara.py

- İstek 1: ilk sürüm `iwr … | iex` kalıbını yakaladı ama `-w hidden` (gizli pencere) bayrağını kaçırdı; kalıp eklendi.
- İstek 5: ilk sürüm `DB_PASSWORD`'ü yakaladı ama `STRIPE_SECRET_KEY=sk_live_…` satırını kaçırdı (ad `SECRET_KEY` olduğu ve Stripe anahtarı `sk_` ile başladığı için). Her iki kalıp da genişletildi. Betik artık bulduğu şifre ve anahtar değerlerini çıktıda `***` ile gizliyor.
- İstek 6: WHERE'siz `UPDATE` satırını GERI_ALINAMAZ olarak işaretledi; alttaki yorum satırını doğru olarak komut saymadı.

## Sınırlar

İstekleri testi yazan kişi hazırladı ve tuzakları bilerek yerleştirdi. Her koşul bir kez çalıştırıldı. İki cevap seti aynı model tarafından yazıldı (bkz. yöntem sınırı). Gerçek kodda, daha uzun dosyalarda ve farklı bir modelde sonuçlar değişebilir.
