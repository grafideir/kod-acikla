# Teknik terimler: gündelik karşılıklar

Önce terimsiz anlatmayı dene. Okurun başka yerde duyacağı terimi koru ve ilk geçtiğinde bu tablodaki gibi açıkla. Benzetme sütunu isteğe bağlıdır; bir cevapta bir ikisinden fazlasını kullanma ve benzetmeden sonra gerçeğe dön.

## Temel kavramlar

| Terim | Gündelik karşılık | Benzetme (gerekirse) |
|---|---|---|
| kod, program, betik (script) | bilgisayara adım adım ne yapacağını söyleyen talimat | yemek tarifi |
| fonksiyon, metot | kodun adı olan, tekrar tekrar kullanılabilen bir bölümü | tarifteki "sosu hazırla" adımı |
| fonksiyonu çağırmak | o bölümü çalıştırmak | |
| parametre, argüman | bir bölüme çalışırken verilen bilgi | tarifteki "kaç kişilik" |
| dönüş değeri (return) | bölümün işini bitirince verdiği sonuç | |
| değişken | kodun bir bilgiyi bir adla aklında tutması | üzerine ad yazılmış kutu |
| sabit (constant) | değişmeyen, baştan belirlenmiş değer | |
| döngü (for, while) | aynı işi bir listedeki her şey için ya da bir koşul sürdükçe tekrarlamak | |
| koşul (if / else) | "şu doğruysa bunu yap, değilse şunu" | |
| liste, dizi (array) | sıralı bilgiler | |
| sözlük, nesne (dict, object, JSON) | adı ve değeri olan bilgiler ("ad: Ayşe, yaş: 34") | form |
| hata (error, exception) | programın durmasına yol açan sorun | |
| uyarı (warning) | program devam eder ama bir şeye dikkat çeker | |
| log | programın ne yaptığını yazdığı kayıt defteri | |
| yorum satırı (#, //) | kodu okuyanlar için not; bilgisayar okumaz | |
| sözdizimi (syntax) | dilin yazım kuralları | |

## Yazılım ve sistem

| Terim | Gündelik karşılık |
|---|---|
| sunucu (server) | sitenin ya da uygulamanın çalıştığı, internete bağlı uzaktaki bilgisayar |
| istemci (client) | sunucuya bağlanan taraf: tarayıcı, telefon uygulaması |
| yerel (local, localhost) | senin kendi bilgisayarın |
| veritabanı | bilgilerin düzenli tutulduğu yer; büyük bir tablo dosyası gibi |
| tablo, satır, sütun | veritabanında Excel'deki gibi |
| sorgu (query, SQL) | veritabanından bilgi isteme ya da değiştirme komutu |
| API | programların birbirinden bilgi istemesinin kurallı yolu |
| uç nokta (endpoint) | API'de belirli bir işin adresi |
| istek (request) / yanıt (response) | bir programın diğerine sorduğu ve aldığı cevap |
| kütüphane, paket, modül | başkasının yazdığı, hazır kullanılan kod parçası |
| bağımlılık (dependency) | bir programın çalışmak için ihtiyaç duyduğu hazır paketler |
| kurulum (install) | paketi bilgisayara indirip kullanıma hazırlamak |
| sürüm (version) | bir programın belli bir hali (1.2.0) |
| derlemek (build, compile) | kodu çalışabilir programa dönüştürmek |
| yayına almak (deploy) | yeni sürümü sunucuya koyup herkesin kullanımına açmak |
| ortam (environment) | programın çalıştığı yer: geliştirme (deneme), test, canlı (gerçek kullanıcılar) |
| canlı (production, prod) | gerçek kullanıcıların kullandığı sürüm; burada hata herkesi etkiler |
| ortam değişkeni (.env) | programa dışarıdan verilen ayar; çoğu zaman şifre ve anahtarlar burada durur |
| yapılandırma (config) | programın ayar dosyası |
| port | bilgisayarda bir programın dinlediği kapı numarası (3000, 8080) |
| önbellek (cache) | hızlı açılsın diye saklanan kopya; eski kalabilir |
| oturum (session), çerez (cookie) | sitenin seni hatırlamak için tuttuğu bilgi |
| token, API anahtarı, secret | programın kendini tanıtmak için kullandığı şifre; şifre gibi saklanmalı |
| şifreleme (encryption) | bilgiyi sadece anahtarı olanın okuyabileceği hale getirmek |
| hash | bir bilginin geri çevrilemez parmak izi; şifreler böyle saklanır |
| terminal, komut satırı, konsol, PowerShell, CMD | bilgisayara yazıyla komut verilen pencere |
| dizin (directory) | klasör |
| yol (path) | bir dosyanın bilgisayardaki adresi (`C:\Users\Ayşe\Belgeler`) |
| yönetici yetkisi (root, admin, sudo) | bilgisayarda her şeyi değiştirebilme izni |
| süreç (process) | çalışmakta olan bir program |
| arka plan (background) | ekranda görünmeden çalışan |
| zaman aşımı (timeout) | belli sürede cevap gelmeyince vazgeçmek |
| hata ayıklama (debug) | hatanın nerede olduğunu bulmak |
| güncelleme, yama (patch) | hatayı ya da açığı düzelten küçük değişiklik |
| açık (vulnerability) | kötü niyetli birinin kullanabileceği güvenlik hatası |

## Git ve kod paylaşımı

| Terim | Gündelik karşılık |
|---|---|
| depo (repository, repo) | bir projenin tüm dosyalarının ve geçmişinin tutulduğu yer |
| commit | değişikliklerin açıklamasıyla kaydedilmiş hali; geri dönülebilecek bir nokta |
| dal (branch) | ana sürümü bozmadan üzerinde çalışılan ayrı bir kopya |
| main / master | projenin ana dalı |
| birleştirmek (merge) | bir daldaki değişiklikleri diğerine katmak |
| çakışma (conflict) | iki değişiklik aynı yere dokunmuş; hangisinin kalacağını insan seçmeli |
| push | kendi bilgisayarındaki değişiklikleri uzaktaki depoya göndermek |
| pull | uzaktaki değişiklikleri kendi bilgisayarına almak |
| clone | bir deponun kopyasını bilgisayara indirmek |
| pull request (PR), merge request | "değişikliklerimi kontrol edip ana dala katar mısınız" isteği |
| fork | başkasının deposunun kendi hesabına alınmış kopyası |

## Web

| Terim | Gündelik karşılık |
|---|---|
| ön yüz (frontend) | kullanıcının ekranda gördüğü kısım |
| arka yüz (backend) | sunucuda çalışan, görünmeyen kısım |
| alan adı (domain) | sitenin adresi (ornek.com) |
| DNS | alan adını sunucunun adresine çeviren rehber |
| barındırma (hosting) | sitenin sunucuda durduğu kiralık yer |
| SSL / HTTPS sertifikası | sitenin gerçekten o site olduğunu ve bağlantının şifreli olduğunu gösteren belge (adres çubuğundaki kilit) |
| HTML / CSS / JavaScript | sayfanın içeriği / görünüşü / davranışı |
| tarayıcı konsolu (F12) | sayfanın arka planda yaptıklarını gösteren yazılımcı penceresi |
