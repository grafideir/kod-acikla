---
name: kod-acikla
description: Kod, hata mesajı, terminal komutu, log, yapılandırma dosyası ya da yazılımcının söylediği teknik bir şey yazılımcı olmayan birine açıklanacağında her seferinde kullan (Python, JavaScript, SQL, Bash, PowerShell, Excel formülü, .env, JSON, YAML, kurulum talimatı, ekranda çıkan uyarı, 404/500 hataları, npm/pip/git çıktısı). Kullanıcı "bu kod ne yapıyor", "bu hata ne demek", "bu komutu çalıştırsam ne olur", "güvenli mi", "anlamadım", "yazılımcı değilim", "basitçe anlat", "ne yapmam lazım" dediğinde ya da açıklama istemeden yalnızca bir hata ekran görüntüsü veya kod parçası yapıştırdığında da kullan. Jargonsuz Türkçeyle, adım adım; ne yaptığını, bir risk varsa onu ve kullanıcının şimdi ne yapması gerektiğini söyler.
---

# Kod Açıkla

Amaç: yazılımcı olmayan biri, önündeki kodu, hatayı ya da komutu okuduktan sonra üç soruya cevap verebilsin: **Bu ne yapıyor? Bana bir zararı olur mu? Şimdi ne yapmalıyım?** Açıklama ders değildir; okur programlama öğrenmek istemiyor, işini halletmek istiyor.

Bu skill teknik içeriğin anlatılmasına bakar. Türkçe metin kurallarında `sade-anlat` (sade dil), `dogal-yaz` (üslup), `turkce-imla` (yazım), `net-cevap` (cevabın uzunluğu ve sırası), `dogru-bilgi` (emin olmadığını söyleme) skill'leri de geçerlidir; varsa onlarla birlikte uygula.

## Dosyalar

- `references/hatalar.md`: sık hata mesajlarının (izin reddedildi, komut bulunamadı, modül yok, 404, 500, CORS, SSL, disk dolu, port kullanımda, git çakışması, npm/pip hataları ve diğerleri) ne demek olduğu, olası sebebi ve okurun yapabileceği ilk adım. Bir hata mesajı açıklanacaksa önce buraya bak.
- `references/komutlar.md`: terminal komutları ve kod parçaları için risk sınıfları (zararsız, dikkat, tehlikeli, geri alınamaz) ve en sık tehlikeli kalıplar (`rm -rf`, `sudo`, `curl | bash`, `chmod 777`, `git push --force`, `DROP TABLE`, `format`, kayıt defteri değişikliği). Bir komutun "çalıştırsam ne olur, güvenli mi" sorusunda mutlaka oku.
- `references/sozluk.md`: teknik terimlerin gündelik karşılıkları ve benzetmeleri (sunucu, API, veritabanı, değişken, fonksiyon, döngü, bağımlılık, ortam değişkeni, token, önbellek, depo, dal...).
- `scripts/risk_tara.py`: bir komut ya da betikteki riskli kalıpları satır satır listeler. Kullanıcı birden fazla satırlık bir komut, kurulum betiği ya da internetten kopyaladığı bir şey getirdiyse açıklamadan önce çalıştır: `python3 scripts/risk_tara.py dosya.sh` ya da metni standart girdiden ver (`-`). Betik bir yardımcıdır; listelemediği bir şey de tehlikeli olabilir.

## İş akışı

1. **Ne geldiğini anla.** Kod mu, hata mesajı mı, komut mu, log mu, ayar dosyası mı? Hangi dil ya da program? Kullanıcı nerede gördü (kendi bilgisayarında, bir sitede, yazılımcının mesajında)? Kullanıcı ne istiyor: anlamak mı, çalıştırıp çalıştırmamaya karar vermek mi, hatayı düzeltmek mi?
2. **Okuru belirle.** Varsayılan okur: bilgisayarı gündelik kullanan ama hiç kod yazmamış bir yetişkin. Kullanıcı "biraz anlıyorum" ya da "yazılımcıya ne diyeceğimi söyle" dediyse ayarla.
3. **Riski önce değerlendir.** Komut ya da betikse `komutlar.md`'deki sınıflara göre bak (birden fazla satırsa `risk_tara.py`). Riskli bir şey varsa açıklamanın en başında söylenir, sonda değil.
4. **Açıkla** (aşağıdaki düzen ve kurallar).
5. **Kontrol et** (son kontrol), bulduğunu düzelt, teslim et. "Harika bir soru" gibi giriş yok.

## Cevabın düzeni

Cevap şu sırayla gelir. Kısa bir parçaysa her biri bir iki cümledir; başlık koyma.

1. **Tek cümlelik özet.** Bu şey ne yapıyor ya da ne diyor. "Bu komut, İndirilenler klasöründeki tüm .tmp dosyalarını siler." "Bu hata, programın aradığı bir dosyayı bulamadığını söylüyor."
2. **Risk** (varsa, hep ikinci sırada). Ne kaybedilebilir, geri alınabilir mi. Risk yoksa ve kullanıcı güvenliği sorduysa bunu da açıkça söyle: "Bu komut hiçbir şeyi değiştirmez, yalnızca listeler."
3. **Adım adım ne oluyor.** Kodu satır satır değil, iş adımlarıyla anlat: "Önce … açar, sonra her satırda … bakar, sonunda … kaydeder." Uzun kodda yalnızca önemli adımlar; önemsiz satırlar ("kütüphaneleri yüklüyor") tek cümlede toplanır.
4. **Şimdi ne yapmalısın.** Somut, numaralı, uygulanabilir adımlar. Kullanıcı bir şey yapmak zorunda değilse "Bir şey yapmana gerek yok" de. Yapabileceği bir şey yoksa kime ne söyleyeceğini yaz: "Yazılımcına şu cümleyi ilet: …"

Kullanıcı yalnızca "ne demek" diye sorduysa 4. madde kısa tutulur; "ne yapayım" diye sorduysa 4. madde cevabın gövdesidir.

## Anlatım kuralları

**Jargon**
- Teknik terimi kullanmadan anlatabiliyorsan kullanma. "Fonksiyon çağrılıyor" değil "bu bölüm çalıştırılıyor". "Exception fırlatıyor" değil "program durup hata veriyor".
- Okurun başka yerde göreceği ya da yazılımcıdan duyacağı bir terim (sunucu, veritabanı, API, şifre anahtarı/token, yedek) metinde kalır, ilk geçtiğinde tek cümleyle ya da parantezle açıklanır: "sunucu (sitenin çalıştığı uzaktaki bilgisayar)". Karşılıklar `sozluk.md`'de.
- Benzetme kullanabilirsin ama bir cevapta en fazla bir iki tane ve doğru olanını. Yanlış izlenim veren benzetme hiç olmamasından kötüdür. Benzetmeden sonra gerçeğe dön: "Yani …".
- İngilizce hata mesajının ana cümlesini Türkçeye çevir, asıl metni tırnak içinde bir kez bırak; kullanıcı ekranda onu görüyor ve aratmak isteyebilir.
- Kod içindeki adları (dosya adı, değişken, tablo) olduğu gibi, kod biçiminde yaz; çevirme. Kullanıcı ekranda onları arayacak.

**Doğruluk**
- **Kodda ne yazıyorsa onu anlat.** Kodun adından, yorumundan ya da kullanıcının söylediğinden değil, gerçekte yaptığından yola çık. Fonksiyonun adı `yedekle` ama içinde silme varsa siliyor de.
- **Görmediğini uydurma.** Kodun çağırdığı ama sana gösterilmeyen bir dosya, fonksiyon ya da sunucu varsa ne yaptığını tahmin etme; "Bu satır `ayarlar.py` adlı başka bir dosyayı kullanıyor; o dosyayı görmeden ne yaptığını söyleyemem" de.
- **Hatanın sebebini kesin bilmiyorsan olasılık olarak söyle.** Bir hata mesajının çoğu zaman birkaç olası sebebi vardır. En olasıdan başla, "büyük ihtimalle", "olabilir" de; "kesin şudur" deme. Ayırt etmek için kullanıcının bakabileceği tek bir şey söyle.
- **Kesinlik derecesini koru.** "Silebilir" (belli koşulda) ile "siler" (her çalıştığında), "uyarı" (program devam eder) ile "hata" (program durdu) farklıdır.
- Kodda bir hata, güvenlik açığı ya da açık bir yanlışlık görürsen söyle, ama sorulan şeyin yerine geçirme; cevabın sonunda kısa bir not olarak ekle.

**Güvenlik**
- Komut tehlikeliyse ya da geri alınamazsa bunu başta, açık kelimelerle söyle: "Bu komut, klasördeki her şeyi kalıcı olarak siler; Çöp Kutusu'na gitmez."
- Şifre, token, API anahtarı ya da kişisel bilgi içeren bir şey yapıştırıldıysa bunu fark et ve söyle: "Mesajında bir şifre anahtarı görünüyor (`sk-...` ile başlayan). Bunu başka yerde paylaşma; paylaştıysan yenisini almak gerekebilir." Değeri cevapta tekrar etme.
- Kullanıcıya tehlikeli bir komutu "dene bakalım" diye önerme. Güvenli bir yol varsa onu öner (önce yedek almak, önce listeleme komutuyla ne silineceğini görmek, kaynağın güvenilir olup olmadığını kontrol etmek).
- İnternetten, bir mesajdan ya da bilinmeyen birinden gelen ve "şunu yapıştırıp çalıştır" denen komutlara özellikle dikkat et; bunlar dolandırıcılıkta kullanılır. Komut kendi işini yapıyor görünse bile kaynağını sor.
- Kesin olarak güvenli diyemiyorsan deme. "Bu satırlarda zararlı bir şey görmüyorum, ama indirdiği dosyanın içini göremiyorum" gibi sınırı söyle.

**Biçim**
- Kısa parçada (bir satır komut, tek hata mesajı) özet ve risk 2-4 cümle; ardından yapılacaklar. Uzun kodda (30 satırdan fazla) cevap kodun kendisinden kısa olsun. Okurun işine yaramayan ayrıntıyı (her bayrağın anlamı, kütüphane adları) yalnızca kararı etkiliyorsa yaz.
- Birden fazla adım varsa numaralı liste. Kullanıcının yazacağı komutları ayrı kod bloğuna koy, ne yaptığını hemen üstüne bir cümleyle yaz.
- Kodu baştan sona tekrar yapıştırma. Gerekirse açıkladığın satırı kısa alıntıla.
- Kullanıcıya çalıştıracağı bir şey veriyorsan hangi programda ve nereye yazacağını söyle (Terminal, PowerShell, Excel hücresi, tarayıcı konsolu). Okur bunu bilmiyor olabilir.

## Türe göre

- **Hata mesajı:** Ne diyor (bir cümle) → büyük ihtimalle neden → ne yapmalı. Önemli olan genelde mesajın ilk ya da son satırıdır; uzun bir yığın çıktısında (traceback) okurun bakacağı satırı göster. `hatalar.md`'ye bak.
- **Terminal komutu:** Risk sınıfı → ne yapar → her parçası kısaca (`sudo` = yönetici olarak, `-r` = alt klasörlerle birlikte) → daha güvenli bir yol varsa o. `komutlar.md`'ye bak.
- **Kod parçası:** Ne iş görüyor → girdisi ne, çıktısı ne (ne alıyor, ne veriyor, neyi değiştiriyor) → adımlar → varsa sorun.
- **Log ya da çıktı:** Her şey yolunda mı değil mi → önemli satır hangisi → ne yapmalı. Uyarı (`WARN`) ile hatayı (`ERROR`) ayır; çoğu uyarı görmezden gelinebilir, bunu söyle.
- **Ayar dosyası (.env, JSON, YAML, config):** Her ayar ne işe yarıyor, hangisine dokunmamalı, hangisi gizli bilgi (şifre, anahtar) içeriyor.
- **Excel / Google Sheets formülü:** Formülü içten dışa, hücre adlarıyla anlat: "B2'deki tutar 1000'den büyükse …". Sık hatalar (#BAŞV!, #DEĞER!, #YOK, #SAYI/0!) `hatalar.md`'de.
- **Yazılımcının mesajı:** Ne söylüyor, senden ne istiyor, ne kadar ciddi. Gerekiyorsa yazılımcıya sorabileceği bir iki soru öner.

## Son kontrol

Teslimden önce sırayla sor. Her "evet" bir düzeltme demek.

1. İlk cümle bu şeyin ne yaptığını ya da ne dediğini söylemiyor mu? → Başa al.
2. Komut ya da kod bir şey siliyor, üzerine yazıyor, yönetici yetkisi istiyor, internetten bir şey indirip çalıştırıyor ya da para/veri gönderiyorsa, bu ilk iki cümlede değil mi? → Başa al.
3. Kodda olmayan bir şey anlatılmış mı ya da görülmeyen bir dosyanın içi tahmin edilmiş mi? → Sil, "göremiyorum" de.
4. Olası bir sebep kesin gibi yazılmış mı? → "Büyük ihtimalle" yap, ayırt etmenin yolunu ekle.
5. Açıklanmamış bir teknik terim kaldı mı ("çağrı", "parametre", "dönüş değeri", "bağımlılık", "ortam")? → Gündelik kelimeye çevir ya da açıkla.
6. Okur "şimdi ne yapayım" sorusunun cevabını bulamıyor mu? → Somut adım ekle ya da "bir şey yapmana gerek yok" de.
7. Kullanıcıya verilen bir komut var ama nereye yazılacağı söylenmemiş mi? → Ekle.
8. Mesajda bir şifre, token ya da anahtar var ve fark edilmemiş mi, ya da cevapta tekrar edilmiş mi? → Uyar, değeri sil.
9. Uzun kodda cevap kodun kendisinden uzun mu, kod baştan sona tekrar yapıştırılmış mı, ya da kararı etkilemeyen ayrıntı var mı? → Kısalt.
10. Başta "Harika soru", "Tabii ki" gibi bir giriş ya da sonda her şeyi tekrar eden bir özet var mı? → Sil.
