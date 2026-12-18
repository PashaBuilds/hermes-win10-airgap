# Hermes Agent v0.23.0

## Bu sürümde öne çıkanlar

- **Masaüstü tarayıcı sekmesinde de açılıyor.** Gateway kendi web uygulamasını sunar. Aynı sohbetler, grup sohbetleri, eklentiler ve ayarlar yerel ağdaki bir tarayıcıda açılır. Bu yol varsayılan olarak kapalıdır.
- **Her konuşmanın sahibi tek gateway.** Komut satırı, terminal arayüzü, masaüstü, düzenleyiciler ve zamanlanmış işler aynı oturumu paylaşır. Çift yazma ve kayıp mesaj riski azalır.
- **Terminalde görüntü.** Yapıştırılan veya araçların aldığı ekran görüntüleri komut satırı ve terminal arayüzünde çizilir.
- **Konuşma geri sarılıyor.** Esc tuşuna iki kez basılır veya `/rewind` yazılır. Önceki mesaj düzenlenip yeniden gönderilir. İstenirse o noktadan yeni oturum çatallanır.
- **Birden fazla makine tek pencerede.** Yerel ve SSH ile bağlanan gateway'ler aynı anda bağlı kalır. Grup sohbeti farklı makinelerdeki botları bir araya getirir.
- **Grup sohbetleri kendi kendine yürüyor.** Lider yönlendirmesi, zamanlanmış işin odaya yazması, oda amacı ve ortak notlar vardır. Botların birbirini sonsuz döngüde çağırması engellenir.
- **Ücretli araçlarda fiyat ve harcama limiti.** Onay isteminde çağrı fiyatı ve sohbet toplamı görünür. Limit aşımında Hermes sorar.
- **Alt ajan seçimi eklentiyle yapılır.** Varsayılan temsil ya da `advanced-delegation` seçilir. Komut `/delegation` şeklindedir.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v0.23.0_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v0.23.0_Win10_Desktop.zip` | `196a598dcbe8f73781a9c9af971e01e092205760bf293ff243b5d4ae5881085c` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v0.23.0_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
