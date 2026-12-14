# Komutların riski

Bir komut ya da betik açıklanırken önce risk sınıfını belirle ve cevabın ilk iki cümlesinde söyle. Birden fazla sınıfa giren satır varsa en yükseği geçerlidir.

## Risk sınıfları

| Sınıf | Ne demek | Örnek | Okura nasıl söylenir |
|---|---|---|---|
| **Zararsız** | Yalnızca bakar, listeler, gösterir; hiçbir şeyi değiştirmez. | `ls`, `dir`, `pwd`, `cat`, `git status`, `git log`, `python --version`, `ping` | "Bu komut hiçbir şeyi değiştirmez, yalnızca … gösterir." |
| **Dikkat** | Bir şey ekler, kurar ya da değiştirir ama geri alınabilir. | `pip install`, `npm install`, `mkdir`, `cp`, `mv`, `git commit`, `git pull`, `brew install` | "Bu komut … kurar/değiştirir. Geri almak için … yeterli." |
| **Tehlikeli** | Ayar, yetki ya da sistem dosyası değiştirir; yanlış kullanılırsa sistemi bozar ya da güvenlik açığı yaratır. | `sudo …`, `chmod 777`, `chown -R`, kayıt defteri (`reg add`), `Set-ExecutionPolicy Unrestricted`, güvenlik duvarını kapatma | "Bu komut yönetici yetkisiyle … değiştirir. Ne yaptığından emin olmadan çalıştırma." |
| **Geri alınamaz** | Siler, üzerine yazar, biçimlendirir ya da bir şeyi geri dönüşü olmayacak şekilde gönderir. | `rm -rf`, `del /s /q`, `rmdir /s`, `Remove-Item -Recurse -Force`, `format`, `dd`, `mkfs`, `DROP TABLE`, `DELETE FROM` (WHERE'siz), `TRUNCATE`, `git push --force`, `git reset --hard`, `git clean -fd` | "Bu komut … kalıcı olarak siler. Çöp Kutusu'na gitmez, geri alınamaz." |
| **Bilinmeyen kod çalıştırır** | İnternetten bir şey indirip içine bakmadan çalıştırır. Ne yapacağı indirilen dosyaya bağlıdır. | `curl … \| bash`, `wget -O- … \| sh`, `iwr … \| iex`, `powershell -enc …`, `python -c "$(curl …)"`, `eval` | "Bu komut internetten bir dosya indirip hemen çalıştırıyor. Ne yapacağı o dosyaya bağlı; ben içini göremiyorum." |

## Parçaların anlamı

Bir komut açıklanırken parçalarını kısaca söyle. En sık görülenler:

| Parça | Anlamı |
|---|---|
| `sudo` (Mac/Linux), "Yönetici olarak çalıştır" (Windows) | Komutu yönetici yetkisiyle çalıştır. Bilgisayarın her yerine dokunabilir. |
| `-r`, `-R`, `/s`, `-Recurse` | Alt klasörlerle birlikte, içindeki her şeye. |
| `-f`, `--force`, `/q`, `-Force` | Sormadan, uyarıları yok sayarak. |
| `*` | "Hepsi" (o kalıba uyan tüm dosyalar). `*.tmp` = .tmp ile biten tüm dosyalar. |
| `~` | Kullanıcının ana klasörü. |
| `/` (tek başına, Mac/Linux) | Bilgisayarın en üst klasörü: her şey. |
| `.` | Şu an bulunulan klasör. `..` bir üst klasör. |
| `\|` (dik çizgi) | Soldaki komutun çıktısını sağdakine ver. |
| `>` | Çıktıyı dosyaya yaz; dosya varsa **üzerine yazar**. `>>` sonuna ekler. |
| `&&` | Önceki başarılı olursa sonrakini çalıştır. |
| `;` | Sırayla hepsini çalıştır (öncekinin başarısına bakmaz). |
| `$VAR`, `%VAR%`, `$env:VAR` | Ortam değişkeni: bilgisayarda kayıtlı bir değer (çoğu zaman bir klasör yolu ya da anahtar). |
| `2>/dev/null`, `> $null` | Hata mesajlarını gizle. |
| `&` (sonda), `nohup` | Arka planda çalıştır. |
| `chmod +x` | Dosyayı çalıştırılabilir yap. |
| `chmod 777` | Herkese her yetkiyi ver. Neredeyse hiçbir zaman doğru çözüm değildir. |

## En sık tehlikeli kalıplar

- **`rm -rf` + değişken ya da boşluk.** `rm -rf $KLASOR/` satırında değişken boşsa komut `rm -rf /` olur. `rm -rf ~ /yedek` (araya kaçan boşluk) ana klasörü siler. Silme komutlarında yolu harf harf oku.
- **`curl … | bash` ve benzerleri.** Tanınmış bir projenin resmî sitesindeki kurulum talimatında olabilir (Homebrew, rustup gibi) ve bu durumda yaygındır. Ama bir mesajdan, yorumdan, videodan ya da "destek ekibi" olduğunu söyleyen birinden geldiyse çalıştırma. Adresin gerçekten o projenin resmî adresi olduğunu kontrol et.
- **Bilinmeyen birinin "bunu yapıştır" dediği komutlar.** Sahte "doğrulama" sayfaları (CAPTCHA'yı geçmek için Win+R'ye yapıştır), sahte teknik destek, Discord/Telegram mesajları. Kodlanmış (`-enc`, `base64`) ya da okunmaz komutlar özellikle şüphelidir. Okura açıkça söyle: "Bu tür istekler dolandırıcılıkta sık kullanılır."
- **Tarayıcı konsoluna yapıştırılan kod** (F12 → Console). Hesap ele geçirmede kullanılır; sitelerin çoğu konsolda bunun için uyarı gösterir.
- **`sudo` ile `pip install` / `npm install -g`.** Sistem dosyalarını değiştirebilir; çoğu zaman gerekmez.
- **`chmod -R 777` ya da `icacls ... /grant Everyone:F`.** "İzin hatası" çözümü olarak önerilir; güvenlik açığı yaratır.
- **Güvenlik özelliğini kapatma.** `Set-MpPreference -DisableRealtimeMonitoring`, `Set-ExecutionPolicy Unrestricted`, `spctl --master-disable`, `setenforce 0`, `ufw disable`. Neden kapatıldığını sor.
- **Veritabanı.** `DROP`, `TRUNCATE`, `WHERE` olmayan `DELETE` ve `UPDATE` tüm tabloyu etkiler. Canlı (gerçek müşterilerin kullandığı) veritabanında çalıştırılmadan önce yedek alınmalı.
- **Git.** `push --force` uzaktaki geçmişi siler ve başkasının işini kaybettirebilir. `reset --hard` ve `clean -fd` kaydedilmemiş değişiklikleri kalıcı siler.
- **Zamanlanmış görev / başlangıç** (`crontab`, `schtasks`, `launchctl`, kayıt defterinde `Run`): bir şeyin her açılışta ya da düzenli çalışmasını sağlar. Kim, neden ekliyor, sor.
- **Gizli bilgiyi dışarı gönderme.** `curl -d @~/.ssh/id_rsa`, `.env` dosyasını bir adrese yükleme, `printenv | curl`. Şifre anahtarlarını dışarı sızdırır.

## Daha güvenli yollar

Tehlikeli bir komut açıklanırken, varsa daha güvenli yolu öner:

- Silmeden önce ne silineceğini gör: `rm -rf klasor/*.tmp` yerine önce `ls klasor/*.tmp`. Windows'ta `del` öncesi `dir`.
- Dosyayı silmek yerine Çöp Kutusu'na taşı (dosya yöneticisiyle).
- `curl … | bash` yerine önce dosyayı indir, aç, bak: `curl -o kur.sh <adres>` sonra içini oku ya da bana göster.
- Veritabanında önce aynı `WHERE` ile `SELECT` çalıştırıp kaç satırın etkileneceğini gör; önce yedek al.
- Git'te `--force` yerine `--force-with-lease`; `reset --hard` öncesi `git stash`.
- `chmod 777` yerine yalnızca gereken yetki (`chmod 644` dosya, `755` klasör/betik).
