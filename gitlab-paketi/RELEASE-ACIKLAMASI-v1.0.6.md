# Hermes Agent v1.0.6

## Bu sürümde öne çıkanlar

- **Dosya düzenlemeleri satır sonlarını korur.** Ajanın yama ile yaptığı bir düzenleme, dokunmadığı satırların satır sonlarını da değiştirebiliyordu. Örneğin ilk 4 KB'ında tek bir CRLF bulunan LF dosyası baştan sona CRLF oluyordu.
- **Büyük görselli istek sohbeti sıfırlamaz.** Model sunucusu isteği boyut sınırı yüzünden (HTTP 413) reddettiğinde Hermes görselleri küçültmeden sohbeti sıkıştırmayı deniyor, sonunda sağlam bir sohbeti boş bir oturuma sıfırlayabiliyordu.
- **Çökmeden sonra bir kez uyarı.** Masaüstü penceresi çöktüğünde ya da önceki çalışma normal kapanmadan bittiğinde masaüstü bunu bir sonraki açılışta bir kez bildirir. Uyarı ne olduğunu söyler, kesin bilmediği bir nedeni yazmaz ve kayıtları açma seçeneği sunar.
- **Gateway yanıt vermediğinde düz bir cümle.** Masaüstü, TUI, web yan paneli ve `hermes` komut satırı önceden `request timed out after 30s: session.resume` gibi teknik metinler gösteriyordu. Artık ne olduğunu tek bir düz cümleyle söyler.
- **Disk dolduğunda masaüstü yanıt vermeye devam eder.** Disk dolunca masaüstü istekleri sonsuza dek beklemez, başarısız istekleri durmadan yeniden denemez. Aynı disk için birden çok sohbet hata verse de tek bir uyarı görünür.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.5 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.6_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.6_Win10_Desktop.zip` | `bbff72396b04fba78bcb60cec26ea37609890787853f5bf4542ba8af84b06e5a` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.6_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
