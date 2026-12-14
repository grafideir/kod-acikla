# Sık hata mesajları

Her hata için: ne demek, büyük ihtimalle neden, okurun yapabileceği ilk adım. Sebepler olasılıktır; hep "büyük ihtimalle" diye anlat ve en olasıdan başla. Mesajın asıl metnini tırnak içinde bir kez bırak.

Uzun bir hata çıktısında (traceback, stack trace) okura bakacağı satırı göster:
- **Python:** en alttaki satır asıl hatadır (`KeyError: 'fiyat'`). Hemen üstündeki `File "...", line 42` satırı hatanın nerede olduğunu söyler.
- **JavaScript / Node:** genelde ilk satır asıl hatadır (`TypeError: ...`), altındaki `at ...` satırları yolu gösterir.
- **Java / C#:** `Exception` ya da `Error` geçen ilk satır, sonra `Caused by:` satırları.
- **npm / pip:** çıktının sonundaki `ERR!` ya da `ERROR:` satırları; üstteki uzun liste çoğu zaman gürültüdür.

## Dosya, izin, sistem

| Mesaj | Ne demek | Büyük ihtimalle neden | İlk adım |
|---|---|---|---|
| `Permission denied`, `Access is denied`, `EACCES` | Program bir dosyaya ya da klasöre dokunmak istedi, izni yok. | Dosya başka kullanıcıya ait, yönetici yetkisi gerekiyor ya da dosya başka bir programda açık. | Dosyayı kullanan programı kapat. Yetki gerekiyorsa körü körüne `sudo` ekleme; komutun ne yaptığını bilmeden yönetici yetkisi verme. |
| `No such file or directory`, `FileNotFoundError`, `ENOENT`, `cannot find the path` | Aranan dosya ya da klasör o yerde yok. | Yanlış klasördesin, dosya adı yanlış yazılmış (büyük/küçük harf de sayılır), dosya henüz oluşturulmamış. | Dosyanın gerçekten orada olup olmadığına bak; komutu doğru klasörde çalıştırdığını kontrol et. |
| `command not found`, `is not recognized as an internal or external command` | Bilgisayar yazdığın komutu tanımıyor. | O program kurulu değil, ya da kurulu ama bilgisayar nerede olduğunu bilmiyor (PATH). Yazım hatası da olabilir. | Komutu doğru yazdığını kontrol et; programın kurulu olduğundan emin ol. Kurduysan terminali kapatıp aç. |
| `No space left on device`, `disk full` | Disk dolu. | Diskte yer kalmamış. | Gereksiz büyük dosyaları sil ya da başka diske taşı. |
| `Address already in use`, `EADDRINUSE`, `port 3000 is already in use` | Programın kullanmak istediği "kapı numarası" (port) başka bir program tarafından kullanılıyor. | Aynı program zaten açık, ya da önceki çalıştırma kapanmamış. | Açık olan terminal pencerelerini kontrol et, eskisini kapat. |
| `Killed`, `out of memory`, `MemoryError`, `JavaScript heap out of memory` | Programın belleği (RAM) yetmedi, sistem programı durdurdu. | İşlenen dosya çok büyük ya da bilgisayarın belleği az. | Diğer programları kapatıp tekrar dene; devam ederse yazılımcıya söyle. |
| `Segmentation fault`, `core dumped` | Program kendi içinde ciddi bir hatayla çöktü. | Programın kendisinde bir hata; kullanıcının yaptığı bir şeyden olması zayıf ihtimal. | Programı güncelle; devam ederse yazılımcıya ya da destek ekibine bildir. |

## Kurulum ve paketler

| Mesaj | Ne demek | Büyük ihtimalle neden | İlk adım |
|---|---|---|---|
| `ModuleNotFoundError: No module named 'x'`, `Cannot find module 'x'` | Kod, `x` adlı hazır bir parçayı (kütüphane) kullanmak istiyor ama bilgisayarda bulamıyor. | O parça kurulmamış ya da başka bir Python/Node kurulumuna kurulmuş. | Projenin kurulum talimatını uygula (`pip install -r requirements.txt`, `npm install`). |
| `npm ERR! ERESOLVE`, `peer dependency`, `conflicting dependency` | Kurulacak parçaların sürümleri birbiriyle uyuşmuyor. | Projedeki paketlerden biri diğerinin eski/yeni sürümünü istiyor. | Yazılımcıya ilet; `--force` ya da `--legacy-peer-deps` eklemek bazen işe yarar ama sorunu gizleyebilir. |
| `pip: error: externally-managed-environment` | Sistem, Python paketlerinin doğrudan sisteme kurulmasını engelliyor. | Yeni Linux/macOS sürümleri bunu korumak için engeller. | Proje için ayrı bir ortam (`python3 -m venv .venv`) kullanılmalı; talimatta yoksa yazılımcıya sor. |
| `SyntaxError` | Kodun yazımında bir hata var; program okuyamadı bile. | Eksik parantez, tırnak, iki nokta; ya da kod başka bir dilin/sürümün kodu. | Kodu sen yazmadıysan nereden kopyaladığına bak, eksik kopyalanmış olabilir. |
| `IndentationError` | Python'da satır başı boşlukları karışık. | Kopyalarken boşluklar bozulmuş. | Kodu yeniden, düzgün kopyala. |
| `deprecated`, `DeprecationWarning` | Uyarı, hata değil: kullanılan bir şey ileride kaldırılacak. | Eski bir yöntem kullanılıyor. | Program çalışıyorsa şimdilik bir şey yapmana gerek yok. |

## Kodun çalışması sırasında

| Mesaj | Ne demek | Büyük ihtimalle neden | İlk adım |
|---|---|---|---|
| `KeyError: 'x'`, `undefined is not an object`, `Cannot read properties of undefined (reading 'x')`, `NoneType has no attribute` | Kod `x` adlı bir bilgiyi aradı, bulamadı ya da bilgi boştu. | Girdi dosyasında ya da gelen veride beklenen alan yok, boş, ya da adı farklı. | Kullandığın dosyada o sütun/alan var mı ve adı aynı mı, bak. |
| `TypeError`, `ValueError`, `invalid literal for int()` | Kod bir bilginin türünü yanlış buldu (sayı beklerken yazı gibi). | Girdide sayı yerine yazı, boş hücre ya da virgül/nokta farkı (1.000,50 / 1,000.50). | Girdi dosyasındaki ilgili değere bak. |
| `ZeroDivisionError`, `#SAYI/0!`, `#DIV/0!` | Sıfıra bölme. | Bölen değer boş ya da 0. | O hücreyi/değeri kontrol et. |
| `IndexError: list index out of range` | Kod bir listenin olmayan sırasına baktı (5 elemanlı listenin 6.sı). | Girdi beklenenden kısa. | Girdi dosyasında eksik satır/sütun var mı bak. |
| `RecursionError`, `Maximum call stack size exceeded` | Kod kendini durmadan tekrar çağırdı. | Kodda bir hata. | Yazılımcıya ilet. |
| `Timeout`, `timed out`, `ETIMEDOUT` | Beklenen cevap zamanında gelmedi. | İnternet yavaş, karşı taraf meşgul ya da kapalı. | Biraz sonra tekrar dene; internet bağlantını kontrol et. |

## Web ve internet

| Mesaj | Ne demek | İlk adım |
|---|---|---|
| `400 Bad Request` | Gönderilen istek hatalı ya da eksik. | Formdaki/isteğin bilgilerini kontrol et. |
| `401 Unauthorized` | Giriş yapılmamış ya da şifre/anahtar yanlış. | Yeniden giriş yap; API anahtarı kullanılıyorsa doğru ve süresi geçmemiş mi bak. |
| `403 Forbidden` | Kim olduğun biliniyor ama buna izin yok. | Yetkin olup olmadığını yöneticiye sor. |
| `404 Not Found` | Aranan sayfa ya da adres yok. | Adresi kontrol et; sayfa taşınmış ya da silinmiş olabilir. |
| `429 Too Many Requests`, `rate limit` | Kısa sürede çok fazla istek gönderildi. | Bir süre bekle; otomatik bir araçsa daha yavaş çalışacak şekilde ayarlanmalı. |
| `500 Internal Server Error` | Karşıdaki sunucuda (sitenin çalıştığı bilgisayar) bir hata oldu; senin hatan değil. | Biraz sonra tekrar dene; site senin değilse bekle, seninse yazılımcıya log'ları sor. |
| `502 Bad Gateway`, `503 Service Unavailable`, `504 Gateway Timeout` | Sunucu kapalı, aşırı yüklü ya da cevap vermiyor. | Bekleyip tekrar dene. Sitenin sahibiysen barındırma (hosting) panelini kontrol et. |
| `CORS`, `blocked by CORS policy` | Tarayıcı, bir sitenin başka bir siteden bilgi çekmesine güvenlik için izin vermedi. | Kullanıcının düzeltebileceği bir şey değil; sunucu ayarı değişmeli. Yazılımcıya ilet. |
| `ERR_CERT`, `SSL`, `certificate has expired`, `self-signed certificate` | Sitenin güvenlik sertifikası geçersiz, süresi dolmuş ya da tanınmıyor. | Tanımadığın bir sitede devam etme. Kendi sitense sertifikayı yenile. Kurumsal ağdaysan BT ekibine sor. |
| `ENOTFOUND`, `DNS_PROBE`, `Could not resolve host` | Adres bulunamadı. | Adresi doğru yazdığını ve internetin çalıştığını kontrol et. |
| `ECONNREFUSED`, `Connection refused` | Bağlanılmak istenen program çalışmıyor ya da kapıyı (portu) kapatmış. | İlgili programın (veritabanı, yerel sunucu) açık olduğundan emin ol. |

## Git

| Mesaj | Ne demek | İlk adım |
|---|---|---|
| `CONFLICT (content): Merge conflict in x` | İki kişi (ya da iki dal) aynı dosyanın aynı yerini farklı değiştirmiş; git hangisini tutacağını bilemiyor. | Dosyada `<<<<<<<`, `=======`, `>>>>>>>` arasını bul; hangisinin kalacağına karar ver. Emin değilsen yazılımcıya sor. |
| `rejected ... (fetch first)`, `non-fast-forward` | Uzaktaki depoda senin bilgisayarında olmayan değişiklikler var. | Önce `git pull`. `--force` ile gönderme; başkasının işini silebilir. |
| `fatal: not a git repository` | Bulunduğun klasör bir git deposu değil. | Doğru klasörde olduğunu kontrol et. |
| `Authentication failed`, `Permission denied (publickey)` | GitHub/GitLab seni tanımadı. | Giriş bilgilerini ya da erişim anahtarını yenile. |
| `detached HEAD` | Belirli bir eski sürüme bakıyorsun, bir dalda değilsin. | Zarar yok; bir dala dönmek için `git switch main`. Burada değişiklik yaptıysan önce yazılımcıya sor. |

## Excel / Google Sheets

| Hata | Ne demek | İlk adım |
|---|---|---|
| `#BAŞV!` / `#REF!` | Formülün baktığı hücre silinmiş. | Formülün işaret ettiği hücreleri düzelt. |
| `#DEĞER!` / `#VALUE!` | Sayı beklenen yerde yazı ya da boşluk var. | İlgili hücrede sayı yerine yazı (ya da görünmez boşluk) var mı bak. |
| `#YOK` / `#N/A` | DÜŞEYARA/XLOOKUP aranan değeri bulamadı. | Aranan değer listede gerçekten var mı, yazımı ve boşlukları aynı mı bak. |
| `#AD?` / `#NAME?` | Formül adı tanınmadı. | Yazım hatası ya da Türkçe/İngilizce formül adı karışmış (EĞER / IF). |
| `#SAYI/0!` / `#DIV/0!` | Sıfıra bölme. | Bölen hücre boş ya da 0. |
| `####` | Hata değil; sütun dar, sayı sığmıyor. | Sütunu genişlet. |
| `Döngüsel başvuru` / `Circular reference` | Formül kendi hücresine bakıyor. | Formülün kendi hücresini içermediğinden emin ol. |
