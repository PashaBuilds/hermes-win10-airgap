# Hermes Agent v1.0.1

## Bu sürümde öne çıkanlar

- **Bu pakette Chromium hazır gelir.** Tarayıcı aracı ilk işte indirme yapmaz. `browser_exec` paketteki Chromium'u kullanır. Windows resmî paketinde Chromium imzalı kopya olarak da durur. Bu airgap paketi onu payload içinde tutar. `chrome.exe` yoksa derleme durur.
- **Yerel llama.cpp motorları bu pakette yer almaz.**.
- **MCP kurulumu tek durum ekranında toplanır.** Masaüstü, terminal arayüzü ve klasik komut satırı bir MCP kurulumunun durumunu aynı yerde gösterir. Kurulum kapatılabilir veya kaldırılabilir.
- **Modeller sayfası ve kenar çubuğu sadeleşti.** Ayarlar altındaki Modeller sayfası tek yerde toplanır. Sayfada bir ajan seçici vardır. Sohbet kenar çubuğunda ince görünüm ve satır görünümü vardır. İkisi de Görünüm ayarından seçilir.
- **Sohbet bekleme durumu o anki işi yazar.** Masaüstü sohbetindeki bekleme göstergesi, eski kare nabız yerine o anki durumu yazar.
- **Gateway dinleyici portu sabitlenebilir.** `gateway.api_port` yerel dinleyicinin portunu sabitler. Değer 0 ise port her açılışta seçilir.
- **Oturum listesi ve kaldığı yerden okuma hızlandı.** Terminal gateway'de oturum listesi ve devam okuması hızlandı.
- **Python bağımlılıkları paketin içinde kalır.** Masaüstü venv'i yine `web` ve `mcp` eklentileriyle kurulur. Kilit kapsamındaki tekerlek önbelleği payload'a girer. Bu kapsamdaki yeniden kurulum ağ istemez.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.1_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.1_Win10_Desktop.zip` | `c5797650853b91acceda54ac063002ce0ae627f7073dd8d28da081a9d91cced4` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.1_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
