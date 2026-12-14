# Kod Açıkla

Claude'un kodu, hata mesajlarını ve terminal komutlarını yazılımcı olmayan birine jargonsuz Türkçeyle, adım adım anlatması için bir skill. / A Claude skill that explains code, error messages and terminal commands to non-programmers in plain Turkish.

[Türkçe](#türkçe) · [English](#english)

---

## Türkçe

Kod Açıkla, Claude'a bir kod parçası, hata mesajı, terminal komutu, log, `.env` ya da ayar dosyası, Excel formülü veya yazılımcının teknik bir mesajı getirildiğinde devreye girer. Amacı, okurun üç soruya cevap verebilmesidir: **Bu ne yapıyor? Bana bir zararı olur mu? Şimdi ne yapmalıyım?**

Cevap sabit bir sırayla gelir: tek cümlelik özet, varsa risk (hep ikinci cümlede), iş adımlarıyla ne olduğu ve okurun yapacağı somut adımlar. Silen, üzerine yazan, yönetici yetkisi isteyen ya da internetten bir şey indirip çalıştıran komutlarda uyarı başa gelir; "robot olmadığını doğrula" gibi yapıştır-çalıştır dolandırıcılıklarını tanır. Kodun adına değil gerçekte yaptığına bakar, görmediği dosyanın içini tahmin etmez, bir hatanın olası sebebini kesin gibi yazmaz. Mesajda açık duran şifre ya da anahtarı fark eder, cevapta tekrar etmez ve yenilenmesini önerir.

40'tan fazla sık hata türünün (izin, dosya, paket, web 4xx/5xx, SSL, git, Excel) ne demek olduğunu ve ilk adımı, komutlar için beş risk sınıfını ve en sık tehlikeli kalıpları, 70 teknik terimin gündelik karşılığını içerir. Bir komut ya da betikteki riskli satırları (silme, gizli pencerede indirip çalıştırma, WHERE'siz SQL, `--force`, şifre ve anahtar) listeleyen küçük bir betik de var.

[Sade Anlat](https://github.com/grafideir/sade-anlat), [Doğru Bilgi](https://github.com/grafideir/dogru-bilgi), [Net Cevap](https://github.com/grafideir/net-cevap), [Doğal Yaz](https://github.com/grafideir/dogal-yaz) ve [Türkçe İmla](https://github.com/grafideir/turkce-imla) ile birlikte kullanmak için tasarlandı: Kod Açıkla teknik içeriği anlatır, diğerleri sade dile, emin olunmayanı söylemeye, cevabın biçimine, üsluba ve yazıma bakar.

### İçerik

```
kod-acikla/
├── SKILL.md                 iş akışı, cevabın düzeni, anlatım ve güvenlik kuralları, türe göre, son kontrol
├── references/
│   ├── hatalar.md           sık hata mesajları: ne demek, olası sebep, ilk adım
│   ├── komutlar.md          risk sınıfları, komut parçalarının anlamı, tehlikeli kalıplar, güvenli yollar
│   └── sozluk.md            teknik terimlerin gündelik karşılıkları
└── scripts/
    └── risk_tara.py         komut ve betiklerde riskli satırları listeler
tests/                       skill'li ve skill'siz karşılaştırma (bkz. tests/SONUC.md)
```

### claude.ai'ye kurulum
1. [Son sürüm sayfasından](https://github.com/grafideir/kod-acikla/releases/latest) `kod-acikla.zip` dosyasını indir. Açmana gerek yok.
2. claude.ai'de **Ayarlar → Yetenekler (Capabilities) → Skills** bölümünü aç.
3. **Skill yükle** ile zip dosyasını seç.

Sürüm sayfasında zip yoksa: repoyu indir, içindeki `kod-acikla` klasörünü zip'le ve onu yükle.

### Claude Code'a kurulum
Tüm projelerde kullanmak için:
```bash
git clone https://github.com/grafideir/kod-acikla.git
mkdir -p ~/.claude/skills
cp -r kod-acikla/kod-acikla ~/.claude/skills/
```
Sadece bir projede kullanmak için `kod-acikla` klasörünü o projedeki `.claude/skills/` içine kopyala.

Betiği tek başına da kullanabilirsin:
```bash
python3 kod-acikla/scripts/risk_tara.py kur.sh
echo 'sudo rm -rf ./eski' | python3 kod-acikla/scripts/risk_tara.py -
```

### Test
Yedi açıklama isteği (sahte "robot doğrulama" komutu, Python hatası, gece çalışan yedekleme kodu, yazılımcının mesajı, şifre içeren bir `.env` dosyası, WHERE'siz bir indirim komutu, npm sürüm çakışması) skill'li ve skill'siz yapıldı. Skill'siz cevaplarda 10 hata sayıldı, skill'lilerde 0. Skill'siz model dolandırıcılığı ve eksik WHERE'yi doğru tanıdı; hataları sırada ve okura etkisini söylemedeydi: müşterilerin ödeme yapamayabileceğini söylemeyip "endişelenecek bir durum yok" dedi, canlı ödeme anahtarını cevapta aynen tekrar etti, olası bir sebebi kesin gibi yazdı, hata mesajının "bozuk olabilir" dediği bir bayrağı çözüm olarak önerdi. Skill'li cevaplar %117 daha uzun; fark çoğunlukla somut "ne yapmalısın" adımlarından geliyor. İki cevap seti aynı model tarafından yazıldığı için test kör değil. Ayrıntı: [tests/SONUC.md](tests/SONUC.md).

### Lisans
MIT, bkz. [LICENSE](LICENSE).

---

## English

Kod Açıkla ("explain the code") loads whenever Claude is handed a code snippet, an error message, a terminal command, a log, a `.env` or config file, a spreadsheet formula, or a developer's technical message, and the reader isn't a programmer. The goal is that the reader can answer three questions: **What does this do? Can it hurt me? What should I do now?**

Answers follow a fixed order: a one-sentence summary, the risk if there is one (always second), what happens in plain steps, and concrete next steps for the reader. For commands that delete, overwrite, ask for admin rights or download and run something, the warning comes first; it recognizes paste-and-run scams such as fake "verify you're not a robot" prompts. It explains what the code actually does rather than what its name says, doesn't guess the contents of files it can't see, and doesn't present a likely cause as a certain one. It notices passwords and API keys pasted in plain sight, doesn't repeat them, and suggests rotating them.

It includes what 40+ common kinds of error mean (permissions, files, packages, HTTP 4xx/5xx, SSL, git, Excel) and the first thing to try, five risk classes for commands with the most common dangerous patterns, and plain-Turkish equivalents for 70 technical terms. A small script lists risky lines in a command or script (deletion, hidden download-and-run, SQL without WHERE, `--force`, secrets). The skill's instructions are in Turkish.

It's designed to work alongside [Sade Anlat](https://github.com/grafideir/sade-anlat), [Doğru Bilgi](https://github.com/grafideir/dogru-bilgi), [Net Cevap](https://github.com/grafideir/net-cevap), [Doğal Yaz](https://github.com/grafideir/dogal-yaz) and [Türkçe İmla](https://github.com/grafideir/turkce-imla): Kod Açıkla handles technical content; the others handle plain language, uncertainty, answer shape, style and spelling.

### Install on claude.ai
1. Download `kod-acikla.zip` from the [latest release](https://github.com/grafideir/kod-acikla/releases/latest). No need to unzip it.
2. On claude.ai, open **Settings → Capabilities → Skills**.
3. Choose **Upload skill** and pick the zip.

If the release has no zip, download the repo, zip the inner `kod-acikla` folder and upload that.

### Install in Claude Code
```bash
git clone https://github.com/grafideir/kod-acikla.git
mkdir -p ~/.claude/skills
cp -r kod-acikla/kod-acikla ~/.claude/skills/
```

The script also works on its own:
```bash
python3 kod-acikla/scripts/risk_tara.py install.sh
```

### Test
Seven requests (a fake "robot verification" command, a Python error, a nightly backup function, a developer's message, a `.env` file with secrets, a discount query missing WHERE, an npm version conflict) were run with and without the skill. We counted 10 errors without the skill and 0 with it. Without the skill the model correctly spotted the scam and the missing WHERE; its errors were about order and impact: it never said customers might be unable to pay and added "nothing to worry about", repeated a live payment key verbatim, stated one likely cause as certain, and offered a flag the error message itself calls potentially broken as the fix. Answers with the skill were 117% longer, mostly from concrete next steps. Both sets were written by the same model, so the test isn't blind. Details: [tests/SONUC.md](tests/SONUC.md).

### License
MIT, see [LICENSE](LICENSE).
