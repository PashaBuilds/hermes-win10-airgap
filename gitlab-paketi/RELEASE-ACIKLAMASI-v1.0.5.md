# Hermes Agent v1.0.5

## Bu sürümde öne çıkanlar

- **Uzun sohbet en yeni yanıtı ekranda tutar.** Önceden uzun bir sohbette bir tur bitince görünüm yukarıda kalabiliyor, en yeni yanıt ekranın yüzlerce piksel altına kayıyordu. Artık sohbet en alttaki yanıtı izlemeye devam eder.
- **Yeni bir rutin duraklatılmış olarak kaydedilebilir.** Masaüstündeki rutin penceresinde rutini duraklatılmış kaydetme seçeneği var. Rutin sayfası açılır, rutin ancak Resume ile çalışmaya başlar. Böylece zamanı yakın bir rutin, siz bakmadan çalışmaz.
- **Markdown önizlemesinde Export menüsü.** Masaüstünde açılan bir `.md` önizlemesi Markdown, Word ve PDF olarak dışa aktarılabilir. Menü önce Hermes'in çalıştığı bilgisayarın hangi biçimleri yazabildiğini sorar.
- **Uzak makinede kapatma ve yeniden başlatma onay ister.** `ssh` ile uzak bir makineye gönderilen kapatma ya da yeniden başlatma komutu (ör. `ssh pc 'sudo systemctl poweroff'`) önceden onay sorulmadan çalışıyordu. Artık yerel kapatma kurallarıyla aynı şekilde onay ister.
- **Kayıtlı SSH makineleri.** Yeni `hermes machines` komutu SSH makinelerini ekler, listeler ve dener. Masaüstünde Settings → Machines altında da görünürler. Ajana erişim izni verilen makinede ajan araç çalıştırabilir.
- **Paket içeriği değişmedi.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.4 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.5_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.5_Win10_Desktop.zip` | `6de0898c4ee82f1377d7964e2b248cd9a664d5d32e5c422246d2341db0119220` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.5_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
