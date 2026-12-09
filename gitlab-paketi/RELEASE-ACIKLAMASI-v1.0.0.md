# Hermes Agent v1.0.0

## Bu sürümde öne çıkanlar

- **Masaüstü ve web uygulamasının düzeni yenilendi.**.
- **Bu pakette Chromium hazır gelir.**.
- **Hermes açık kalacak şekilde davranır.**.
- **Önbellek kendi süresini yönetir.**.
- **Alt ajanlar çökmeden sonra sürdürülebilir.**.
- **MCP tek ekrandan yönetilir.** `/mcp` komutu veya `hermes mcp` her sunucuyu, araç anahtarını, yeniden bağlamayı ve oturum açmayı gösterir. Kopan sunucu kendiliğinden yeniden bağlanır. Hiç başlamayan sunucu giderek daha seyrek dener.
- **Grup sohbetleri ve gelen kutusu genişledi.**.
- **Kurulum tek soru sorar.** `hermes setup` beş ekran yerine modelin nasıl çalışacağını sorar. İstenmeyen bir arka plan servisi kurulmaz.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.0_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.0_Win10_Desktop.zip` | `9f6d0b1ac4c7ec9cc88d7ce978d8f7213fb0c1cd0b494f94b77a204626f27fe1` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.0_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
