# Hermes Agent v1.0.7

## Bu sürümde öne çıkanlar

- **Bir sonraki mesaj önerisi (yeni).** Masaüstü, TUI ve komut satırı oturumlarında Hermes her yanıttan sonra kullanıcının yazacağı bir sonraki mesajı tahmin eder ve boş giriş kutusunda soluk metin olarak gösterir.
- **Windows'ta bağlantı dosyaları yalnızca sahibine açık.** Masaüstünün gateway bağlantılarını ve bağlantı belirteçlerini sakladığı dosyalar Windows'ta yalnızca o kullanıcının erişebileceği dosya izinleriyle (DACL) yazılır.
- **413 hatasından sonra oturum korunur.** v1.0.6'daki düzeltmenin devamıdır. Model sunucusu isteği boyut sınırı yüzünden (HTTP 413) reddettiğinde sohbeti sıkıştırma adımı yarıda kalsa ya da zaman aşımına uğrasa da Hermes artık yeni bir oturum açmaz.
- **Yanıt sürerken sohbetten dal açılabilir.** Bir yanıt devam ederken sohbeti dallandırmak artık reddedilmez. Yeni dal, son tamamlanmış yanıta kadar olan geçmişi alır.
- **Masaüstü daha akıcı.** Pencere açılırken artık bir an beyaz ekran görünmez. Sohbet açarken ve oturumlar arasında geçerken arayüzün gereksiz yere yeniden yerleşim hesaplaması kaldırıldı.
- **Paket içeriği.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki Node.js 26.12.1'den 26.15.1'e yükseldi. Upstream bu yükseltmeyi Node.js'nin `JSON.parse` bellek bozulması güvenlik düzeltmesi için yaptı.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.7_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.7_Win10_Desktop.zip` | `061c1201963e012569044d11deb83d0b1d53e16a13863c3934369d2ec887d960` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.7_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
