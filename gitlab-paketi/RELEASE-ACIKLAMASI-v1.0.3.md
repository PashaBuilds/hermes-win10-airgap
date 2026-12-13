# Hermes Agent v1.0.3

## Bu sürümde öne çıkanlar

- **Masaüstü uygulaması daha akıcı çalışır.**.
- **Kod blokları daha hızlı renklendirilir.** Masaüstü, kod renklendirmesi için Shiki yerine küçük bir WebAssembly lexer kullanır.
- **Sohbet sıkıştırma özeti önceden hazırlanır.**.
- **Bekleyen hedefler kendiliğinden devam eder.**.
- **Güncellenen eklentiler çalışırken yeniden yüklenir.** Bir eklenti güncellenince platform adaptörü ve dashboard API'si Hermes çalışırken yeniden yüklenir (hot-reload).
- **Model seçim ekranında arama kutusu var.** Masaüstündeki model seçim ekranına bir arama kutusu eklendi. Listede olmayan bir metin özel model adı olarak okunur, model adı olamayacak metinler atlanır.
- **Paket içeriği değişmedi.**.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.3_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.3_Win10_Desktop.zip` | `bc0170272d81b634abd700e0fae69b53e9a73c04446d6764f488da41db7a55b0` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.3_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
