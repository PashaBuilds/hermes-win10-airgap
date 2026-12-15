# Hermes Agent v1.0.4

## Bu sürümde öne çıkanlar

- **Model listeleri artık arka planda zamanlayıcıyla indirilmez.**.
- **`/goal` hedefleri daha uzun sürer.**.
- **Takılı kalmış hedefler tek tıkla kapatılır.** Bitmiş ya da oturum boştayken 6 saattir tur almamış bir hedefin kartında "Dismiss goal" düğmesi çıkar.
- **Yazma alanı eski istemleri tamamlar.** Masaüstünde daha önce gönderilmiş bir istemin başı yazılınca devamı soluk metin olarak görünür. Sağ ok ya da End tuşu onu alır. Öneriler bu sohbetten ve profilin komut satırıyla ortak istem geçmişinden (`.hermes_history`) gelir.
- **Eklenti otomatik güncellemesi varsayılan olarak açık.**.
- **Paket içeriği değişmedi.**.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.4_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.4_Win10_Desktop.zip` | `56166a04633f1b81ca176a35d6e75e1f7eb1742af70e431ff49829a35679e7a3` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.4_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
