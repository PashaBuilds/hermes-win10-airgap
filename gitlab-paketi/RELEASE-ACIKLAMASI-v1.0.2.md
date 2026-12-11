# Hermes Agent v1.0.2

## Bu sürümde öne çıkanlar

- **Masaüstünde sohbetler arası geçiş temizlendi.**.
- **Komut satırı yanıtları kelimelerin arasından kaydırılır.**.
- **`hermes import` geri yüklemesi daha sıkı denetlenir.**.
- **Yeni makinede iki aşamalı içe aktarma netleşti.**.
- **Paket içeriği değişmedi.** Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur. Python bağımlılıkları yine `web` ve `mcp` eklentileriyle paketin içinde kalır.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.2_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.2_Win10_Desktop.zip` | `4c19d85ba0c1146e2a0ae97da4b2497f7aff5985ca2f73f3dd5a1d0fc93a8486` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.2_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
