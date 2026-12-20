# Hermes Agent v1.0.8

## Bu sürümde öne çıkanlar

- **Dil sunucuları artık varsayılan olarak kapalı (ayar şeması 60).** Hermes'in kod düzenlerken arkada çalıştırdığı dil sunucuları (LSP) yeni kurulumlarda kapalı gelir.
- **Hedefler masaüstünde yerinde düzenlenir.** `/goal` ile verilen bir hedef masaüstünde yeni bir tur başlatmadan düzenlenebilir. Hedef düğmeleri hedef kartının üzerine taşındı ve hedef metni birden çok satırla yazılabilir.
- **Eski bir mesaja alıntıyla yanıt.** Masaüstünde sohbetteki eski bir mesajın üzerine gelip ona yanıt verilebilir. Mesajdan seçilen bir parça alıntı olarak eklenir. Bekleyen yanıt yazma kutusunun üstünde görünür ve Esc ile vazgeçilir.
- **Sıkıştırma için isteğe bağlı kesin süre sınırı.** Yerel bir model sunucusu uzun bir sohbeti okurken ilerleme bildirdikçe sıkıştırmanın süresi uzayabiliyordu.
- **Zamanlanmış görevler, webhook'lar ve kabuk kancaları.** Zamanlanmış bir göreve `hermes cron create` ya da `hermes cron edit` komutunda `--jitter-seconds N` verilirse her çalıştırma 0 ile N saniye arasında rastgele bir süre bekleyip başlar (en fazla 3600).
- **Paket içeriği.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.7 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.8_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.8_Win10_Desktop.zip` | `43495f60c8ae12ff6eeb6b166cbdc2c503310c5ae464f02cc59ff3782a8c6095` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.8_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
