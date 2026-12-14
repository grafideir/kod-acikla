#!/usr/bin/env python3
"""Bir komut, betik ya da kod parçasındaki riskli kalıpları listeler.

Kullanım:
    python3 risk_tara.py dosya.sh        # dosyadan
    python3 risk_tara.py -               # standart girdiden
    echo 'sudo rm -rf /tmp/x' | python3 risk_tara.py -

Her satırı bilinen kalıplarla karşılaştırır ve eşleşenleri risk sınıfıyla
yazar: GERI_ALINAMAZ, BILINMEYEN_KOD, TEHLIKELI, GIZLI_BILGI, DIKKAT.
Sınıflar references/komutlar.md ile aynıdır.

Bu bir yardımcıdır, güvenlik denetimi değildir. Listelemediği bir satır da
tehlikeli olabilir; listelediği her satır da tehlikeli olmayabilir (resmî
bir kurulum talimatındaki curl | sh gibi). Kararı Claude ve kullanıcı verir.

Çıkış kodu: hiç bulgu yoksa 0, yalnızca DIKKAT varsa 0, daha yüksek
bir sınıf varsa 1.
"""
import re
import sys

SIRA = ["GERI_ALINAMAZ", "BILINMEYEN_KOD", "TEHLIKELI", "GIZLI_BILGI", "DIKKAT"]

# (sınıf, düzenli ifade, açıklama). Küçük/büyük harf duyarsız.
KALIPLAR = [
    # Geri alınamaz: silme, biçimlendirme, üzerine yazma
    ("GERI_ALINAMAZ", r"\brm\s+(-[a-z]*[rf][a-z]*\s+)+", "dosya/klasör siliyor (alt klasörlerle ya da sormadan)"),
    ("GERI_ALINAMAZ", r"\brm\s+[^|;&]*\*", "joker karakterle (*) çok sayıda dosya siliyor"),
    ("GERI_ALINAMAZ", r"\b(del|erase)\s+.*(/s|/q)", "Windows'ta dosyaları sormadan / alt klasörlerle siliyor"),
    ("GERI_ALINAMAZ", r"\b(rmdir|rd)\s+.*/s", "Windows'ta klasörü içindekilerle siliyor"),
    ("GERI_ALINAMAZ", r"remove-item\b.*-recurse", "PowerShell'de klasörü içindekilerle siliyor"),
    ("GERI_ALINAMAZ", r"\bformat\s+[a-z]:", "diski biçimlendiriyor"),
    ("GERI_ALINAMAZ", r"\b(mkfs(\.\w+)?|diskpart|fdisk|wipefs)\b", "disk bölümlerini/biçimini değiştiriyor"),
    ("GERI_ALINAMAZ", r"\bdd\s+.*\bof=", "bir diske ya da dosyaya ham veri yazıyor"),
    ("GERI_ALINAMAZ", r"\bshred\b", "dosyayı geri getirilemeyecek şekilde siliyor"),
    ("GERI_ALINAMAZ", r"\bdrop\s+(table|database|schema)\b", "veritabanında tablo/veritabanı siliyor"),
    ("GERI_ALINAMAZ", r"\btruncate\s+(table\s+)?\w+", "tablodaki tüm satırları siliyor"),
    ("GERI_ALINAMAZ", r"\bdelete\s+from\s+\w+\s*(;|$)", "WHERE olmadan: tablodaki tüm satırları siliyor"),
    ("GERI_ALINAMAZ", r"\bupdate\s+\w+\s+set\b(?!.*\bwhere\b)", "WHERE olmadan: tablodaki tüm satırları değiştiriyor"),
    ("GERI_ALINAMAZ", r"\bgit\s+push\b.*(--force\b|\s-f\b)", "uzaktaki geçmişin üzerine yazıyor; başkasının işi kaybolabilir"),
    ("GERI_ALINAMAZ", r"\bgit\s+reset\s+--hard\b", "kaydedilmemiş değişiklikleri kalıcı siliyor"),
    ("GERI_ALINAMAZ", r"\bgit\s+clean\s+-[a-z]*f", "git'in takip etmediği dosyaları kalıcı siliyor"),
    ("GERI_ALINAMAZ", r"(^|[^>])>\s*/dev/sd[a-z]", "diske doğrudan yazıyor"),
    ("GERI_ALINAMAZ", r":\(\)\s*\{\s*:\|:&\s*\};:", "bilgisayarı kilitleyen 'fork bomb'"),

    # İnternetten bir şey indirip hemen çalıştırma, gizlenmiş kod
    ("BILINMEYEN_KOD", r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba|z|da)?sh\b", "internetten indirdiğini içine bakmadan çalıştırıyor"),
    ("BILINMEYEN_KOD", r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?python", "internetten indirdiğini Python ile çalıştırıyor"),
    ("BILINMEYEN_KOD", r"\b(iwr|invoke-webrequest|irm|invoke-restmethod)\b.*\|\s*iex\b", "PowerShell: internetten indirdiğini çalıştırıyor"),
    ("BILINMEYEN_KOD", r"\biex\s*\(", "PowerShell: metni kod olarak çalıştırıyor"),
    ("BILINMEYEN_KOD", r"\b(powershell|pwsh)(\.exe)?\b.*\s-(e|enc|encodedcommand)\s", "kodlanmış (okunmaz) PowerShell komutu"),
    ("BILINMEYEN_KOD", r"\b(powershell|pwsh)(\.exe)?\b.*\s-w(indowstyle)?\s+hidden", "PowerShell'i gizli pencerede çalıştırıyor; ne yaptığı ekranda görünmez"),
    ("BILINMEYEN_KOD", r"base64\s+(-d|--decode)", "kodlanmış bir metni çözüyor; ne olduğu görünmüyor"),
    ("BILINMEYEN_KOD", r"\b(eval|exec)\s*\(", "bir metni kod olarak çalıştırıyor"),
    ("BILINMEYEN_KOD", r"\bmshta\b|\brundll32\b|\bregsvr32\b.*/i:http", "Windows: uzak kod çalıştırma yolu"),
    ("BILINMEYEN_KOD", r"bash\s+-c\s+\"?\$\((curl|wget)", "internetten indirdiğini çalıştırıyor"),

    # Yetki, güvenlik ayarı, sistem
    ("TEHLIKELI", r"(^|[\s;&|])sudo\b", "yönetici (root) yetkisiyle çalışıyor"),
    ("TEHLIKELI", r"\bchmod\s+(-r\s+)?0?777\b", "herkese tüm yetkileri veriyor"),
    ("TEHLIKELI", r"\bchmod\s+-r\b|\bchown\s+-r\b", "bir klasörün tamamının yetkisini/sahibini değiştiriyor"),
    ("TEHLIKELI", r"icacls\b.*(everyone|herkes).*:\(?f", "Windows: herkese tam yetki veriyor"),
    ("TEHLIKELI", r"\breg\s+(add|delete)\b", "Windows kayıt defterini değiştiriyor"),
    ("TEHLIKELI", r"set-executionpolicy\s+(unrestricted|bypass)", "PowerShell betik güvenliğini kapatıyor"),
    ("TEHLIKELI", r"-executionpolicy\s+bypass", "PowerShell betik güvenliğini atlıyor"),
    ("TEHLIKELI", r"set-mppreference\b.*-disable", "Windows Defender korumasını kapatıyor"),
    ("TEHLIKELI", r"\bspctl\s+--master-disable|\bcsrutil\s+disable", "macOS güvenlik korumasını kapatıyor"),
    ("TEHLIKELI", r"\bsetenforce\s+0|\bufw\s+disable|netsh\s+advfirewall\s+set\s+.*state\s+off", "güvenlik duvarı / koruma kapatılıyor"),
    ("TEHLIKELI", r"\b(crontab|schtasks|launchctl)\b", "zamanlanmış ya da her açılışta çalışan görev ekliyor/değiştiriyor"),
    ("TEHLIKELI", r"(>>?)\s*(~/\.(bashrc|zshrc|profile|bash_profile)|/etc/)", "başlangıç ya da sistem ayar dosyasına yazıyor"),
    ("TEHLIKELI", r"\b(shutdown|reboot|halt)\b", "bilgisayarı kapatıyor / yeniden başlatıyor"),
    ("TEHLIKELI", r"\bkill(all)?\s+-9\b|\btaskkill\b.*/f", "programları zorla kapatıyor"),
    ("TEHLIKELI", r"--no-verify\b|--insecure\b|\bcurl\b.*\s-k\b|verify\s*=\s*false|ssl_verify\s*=\s*0", "güvenlik doğrulamasını atlıyor"),

    # Gizli bilgiye dokunma / dışarı gönderme
    ("GIZLI_BILGI", r"\.ssh/|id_rsa|id_ed25519", "SSH anahtarlarına dokunuyor"),
    ("GIZLI_BILGI", r"(^|[\s/])\.env\b", ".env dosyasını (şifreler, anahtarlar) kullanıyor"),
    ("GIZLI_BILGI", r"\b(printenv|env)\b\s*\|", "tüm ortam değişkenlerini (anahtarlar dahil) başka bir yere aktarıyor"),
    ("GIZLI_BILGI", r"\bcurl\b.*(-d|--data|-f|--form|-t|--upload-file)\s+@", "bir dosyayı internete gönderiyor"),
    ("GIZLI_BILGI", r"(sk-[a-z0-9_-]{16,}|[sr]k_(live|test)_[a-z0-9]{10,}|ghp_[a-z0-9]{20,}|akia[0-9a-z]{16}|xox[bp]-[a-z0-9-]{10,}|-----begin [a-z ]*private key)", "metinde gerçek bir anahtar/şifre olabilir; paylaşma"),
    ("GIZLI_BILGI", r"\w*(password|passwd|parola|şifre|sifre|api[_-]?key|secret|token)\w*\s*[:=]\s*['\"]?[^\s'\"]{6,}", "metinde açık yazılmış bir şifre/anahtar olabilir"),
    ("GIZLI_BILGI", r"cookies?\.sqlite|login data|keychain|credential", "tarayıcı/sistem şifre deposuna dokunuyor"),

    # Dikkat: değiştirir ama genelde geri alınabilir
    ("DIKKAT", r"\b(pip3?|npm|yarn|pnpm|brew|apt(-get)?|dnf|yum|choco|winget|gem|cargo)\s+(install|add|i)\b", "program/paket kuruyor"),
    ("DIKKAT", r"\b(pip3?|npm|brew|apt(-get)?|choco|winget)\s+(uninstall|remove|purge)\b", "program/paket kaldırıyor"),
    ("DIKKAT", r"\bnpm\s+(i|install)\s+-g\b|\bpip3?\s+install\b.*--user\b", "bilgisayarın geneline kuruyor"),
    ("DIKKAT", r"\b(mv|move|ren|rename)\s", "dosya taşıyor/yeniden adlandırıyor (aynı adlı dosyanın üzerine yazabilir)"),
    ("DIKKAT", r"\b(cp|copy|xcopy|robocopy)\s", "dosya kopyalıyor (aynı adlı dosyanın üzerine yazabilir)"),
    ("DIKKAT", r"\brobocopy\b.*/mir\b|\brsync\b.*--delete", "hedefte kaynakta olmayan dosyaları siliyor"),
    ("DIKKAT", r"[^>2&]>\s*[\w./~-]+", "çıktıyı dosyaya yazıyor; dosya varsa üzerine yazar"),
    ("DIKKAT", r"\bgit\s+(commit|merge|rebase|checkout|switch|pull|stash)\b", "git ile değişiklik kaydediyor ya da dal değiştiriyor"),
    ("DIKKAT", r"\b(insert\s+into|update\s+\w+\s+set|delete\s+from|alter\s+table)\b", "veritabanında veri değiştiriyor"),
    ("DIKKAT", r"\b(curl|wget|iwr|invoke-webrequest)\b", "internete bağlanıyor"),
]

GIZLI_DEGER = re.compile(
    r"(sk-|[sr]k_(?:live|test)_|ghp_|akia|xox[bp]-)[a-z0-9_-]{4,}"
    r"|(\w*(?:password|passwd|parola|şifre|sifre|api[_-]?key|secret|token)\w*\s*[:=]\s*['\"]?)[^\s'\"]{6,}",
    re.IGNORECASE,
)


def maskele(satir):
    """Çıktıda anahtar ve şifre değerlerini gizler; değer tekrar edilmesin."""
    def degistir(m):
        if m.group(2):
            return m.group(2) + "***"
        return m.group(1) + "***"
    return GIZLI_DEGER.sub(degistir, satir)


DERLENMIS = [(s, re.compile(k, re.IGNORECASE), a) for s, k, a in KALIPLAR]


def tara(metin):
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), 1):
        temiz = satir.strip()
        if not temiz or temiz.startswith(("#!", "//")):
            continue
        # Kabuk yorum satırını atla (ama içinde '#' geçen kodu atlama)
        if temiz.startswith("#") and not temiz.startswith("#!"):
            continue
        goruldu = set()
        for sinif, desen, aciklama in DERLENMIS:
            if desen.search(satir) and aciklama not in goruldu:
                goruldu.add(aciklama)
                bulgular.append((no, sinif, aciklama, maskele(temiz)))
    return bulgular


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    yol = sys.argv[1]
    if yol == "-":
        metin = sys.stdin.read()
    else:
        with open(yol, encoding="utf-8", errors="replace") as f:
            metin = f.read()

    bulgular = tara(metin)
    if not bulgular:
        print("Bilinen riskli bir kalıp bulunmadı. Bu, komutun güvenli olduğu anlamına gelmez.")
        return 0

    bulgular.sort(key=lambda b: (SIRA.index(b[1]), b[0]))
    en_yuksek = bulgular[0][1]
    print(f"En yüksek risk sınıfı: {en_yuksek}\n")
    for no, sinif, aciklama, satir in bulgular:
        kisa = satir if len(satir) <= 90 else satir[:87] + "..."
        print(f"[{sinif}] satır {no}: {aciklama}\n    {kisa}")
    print("\nBu liste bir yardımcıdır; listelenmeyen satırlar da riskli olabilir.")
    return 0 if en_yuksek == "DIKKAT" else 1


if __name__ == "__main__":
    sys.exit(main())
