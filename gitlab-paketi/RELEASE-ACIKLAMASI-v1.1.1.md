# Hermes Agent v1.1.1

## Bu sürümde öne çıkanlar

- **Mobil uygulamalarla giriş düzeltildi.** v1.1.0 gateway'i giriş yanıtına mobil uygulamaların okuyamadığı bir alan eklemişti. Bu yüzden Android uygulaması giriş yapamıyor, iOS uygulaması da ilk erişim anahtarının süresi dolunca takılıyordu.
- **Sohbet özetleri daha kısa ve hızlı.** Sohbet sıkıştırılırken yazılan özetin üst sınırı yaklaşık 10.000 token'dan 4.000 token'a indirildi. `config.yaml` içinde sıkıştırma için ayrı bir düşünme düzeyi tanımlanmadıysa özet düşük düzeyde istenmektedir.
- **Alt ajanlar sırayla çalıştırılabiliyor.** Tek çağrıda istenen alt ajanlar aynı anda çalışabilecek sayıyı aşarsa kalanlar sıraya alınabilmektedir. `config.yaml` içindeki `delegation.max_tasks_per_call` bu sırayı açmaktadır. Varsayılan değer 0'dır ve eski sınır geçerlidir.
- **Video ve ses dosyaları sonraki mesajlarda da görünüyor.** Sohbete eklenen bir video ya da ses dosyası, sonraki mesajlarda modele yeniden gönderilmektedir. Önceden ikinci mesajdan itibaren modelin önüne yalnızca bir yer tutucu çıkıyordu.
- **Önbellek kaçırmalarının nedeni gösteriliyor.** Model sunucusunun istem önbelleğini kullanmadığı durumlarda Hermes bunun olası nedenini yerel olarak açıklamaktadır. Masaüstünde önbellek göstergesine tıklayınca ayrıntılar açılmaktadır.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri ve Python bağımlılıkları v1.1.0 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 bu zip'i de açmaktadır, yeni bir asistan gerekmemektedir.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılmaktadır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.1.1_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçmektedir.

Asistan sırasıyla paketi kontrol etmekte, şirket sertifikasını işlemekte, kurulumu çalıştırmakta ve isteğe bağlı model bağlantısını sormaktadır. Ayrıntılı adımlar `README.md` dosyasında yer almaktadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar aşağıda verilmiştir.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.1.1_Win10_Desktop.zip` | `41ef68766c8cb0f482dca95db05cf3a9ab80e53da76a8fc55d5a5982cbf699df` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayabilirsiniz.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.1.1_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` dosyasına ve `release-notes/` klasörüne bakabilirsiniz.
