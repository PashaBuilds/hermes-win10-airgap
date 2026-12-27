# Hermes Airgap Paketi

Bu proje, interneti olmayan bir Windows bilgisayara Hermes Agent kurmak için gereken dosyaları tutar. Kurulum **Hermes Kurulum Asistanı** ile yapılır. Asistanın dosya adı `HermesKurulumAsistani.exe` şeklindedir. Komut satırı kullanmanıza gerek kalmaz.

## Bu paket nedir?

Hermes airgap paketi, masaüstü uygulamasını ve gerekli çalışma ortamını içeren tek bir zip dosyasıdır. Paket internet bağlantısı istemez. Modeller şirket içindeki sunuculardan gelir. Resmî kurulum paketi Windows 10'a kurulamaz çünkü daha yeni bir sistem ister. Bu paket ise Windows 10 üzerinde, MSIX kullanmadan çalışır.

Paketlere Microsoft'un açık kaynak markitdown aracını biz ekliyoruz. Hermes'in kendi paketinde bu araç yoktur. v1.1.1 + markitdown paketinden itibaren her pakette yer alır ve Word, Excel, PowerPoint, PDF, HTML ve Outlook `.msg` dosyalarını internetsiz Markdown'a çevirir.

Güncel paket sürümü **v1.1.1** değerini taşır. Kurulum Asistanı sürümü **v1.0.4** değerini taşır.

## Hangi dosyaları indiririm?

Bu projenin Releases sayfasından `hermes-v1.1.1` sürümünü açın ve şu dosyaları indirin.

- `HermesAirgapBundle_v1.1.1_Win10_Desktop.zip` dosyası asıl kurulum paketidir.
- `HermesKurulumAsistani.exe` dosyası pencereli kurulum sihirbazıdır.
- `SHA256SUMS.txt` dosyası bütünlük özetini tutar.
- `SURUM-NOTLARI-v1.1.1.md` dosyası birikimli sürüm notlarını içerir.

Büyük dosyaları git geçmişine koymayın. Zip ve exe yalnızca Releases sayfasında durur. Bu repodaki metin dosyaları kurulumu ve geçmişi anlatır.

## Dosyayı nasıl doğrularım?

İndirdiğiniz zip ve exe dosyasını `SHA256SUMS.txt` içindeki değerlerle karşılaştırın. PowerShell'de şu komutları çalıştırın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.1.1_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Beklenen değerler şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.1.1_Win10_Desktop.zip` | `41ef68766c8cb0f482dca95db05cf3a9ab80e53da76a8fc55d5a5982cbf699df` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

Hash değeri `SHA256SUMS.txt` satırıyla birebir örtüşmelidir. Örtüşmezse dosyayı yeniden kopyalayın ve kuruluma geçmeyin. SHA256 değeri yalnızca aktarımın bozulmadığını kanıtlar. Paketin içindeki exe dosyaları yukarı akış imzası olmadan gelir.

## Sistem gereksinimleri

Windows 10 sürüm 1903 veya üzeri gerekir. LTSC 2021 ve derleme 19044 bu kapsamdadır. Windows 11 de desteklenir. v1.0.7 paketi Windows 11'de denendi ve sorun çıkmadı. Bu sürümlerde .NET Framework 4.8 hazır gelir. Ayrı bir çerçeve kurulumu gerekmez. Windows PowerShell 5.1 Windows ile gelir. Asistan, paketin kurulum betiğini yalnızca o işlem için `ExecutionPolicy Bypass` ile çalıştırır. Yönetici yetkisi gerekmez.

Exe imzasızdır. Windows SmartScreen "Windows bilgisayarınızı korudu" derse Ek bilgi düğmesine basın. Ardından Yine de çalıştır seçeneğini seçin. Dilerseniz dosyaya sağ tıklayıp Özellikler penceresini açın ve Engellemeyi kaldır kutusunu işaretleyin.

## Kurulum adımları

`HermesKurulumAsistani.exe` dosyasını zip dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki `HermesAirgapBundle_*_Win10_Desktop.zip` dosyasını kendiliğinden seçer.

### İlk kurulum

1. Paket adımında zip dosyasını kontrol edin. Asistan `BUNDLE.json` dosyasını okur ve paket sürümünü gösterir. Yanında `.sha256` dosyası varsa onu da karşılaştırır. Açılacak klasör varsayılan olarak `C:\Tools\HermesAirgapBundle` yoludur. Asistan yol uzunluğunu ve boş disk alanını kontrol eder.
2. Şirket sertifikası adımında elinizdeki kök sertifika dosyasını seçin. `.crt`, `.cer` veya `.pem` uzantısı kabul edilir. Asistan geçerlilik tarihlerini, konu ve veren bilgisini ve parmak izini gösterir. Özel anahtar içeren dosyaları ve süresi dolmuş sertifikaları reddeder. Sertifika daha önce kurulmuşsa yeşil onay görünür ve adım atlanır.
3. Kurulum adımında asistan sırasıyla bütünlüğü doğrular, zip dosyasını açar, paketin kendi kurulum betiğini `Auto CleanVenv` kipinde çalıştırır, sertifikayı kurar ve `hermes --version` çıktısını alır. Ekranda ilerleme çubuğu ve canlı kayıt görünür.
4. Model bağlantısı isteğe bağlıdır. Şirket içi model sunucusunun adresini, API anahtarını ve model adını girebilirsiniz. Model zaten ayarlıysa mevcut ayar korunur.
5. Özet sayfasında kurulu sürümü, modeli ve sertifika durumunu görün. Buradan panoyu, sohbeti veya masaüstü uygulamasını açabilirsiniz.

Kurulum betiği yedek alır, dosyaları doğrular ve hata olursa önceki kurulumu geri yükler.

### Güncelleme

Yeni sürümün zip dosyasını ve güncel asistan exe dosyasını bu projenin Releases sayfasından indirin. Doğrulamayı tekrarlayın. Exe dosyasını zip dosyasının yanına koyup çalıştırın. Asistan kurulu sürümü ve paket sürümünü yan yana gösterir. Kurulum betiği `%LOCALAPPDATA%\hermes` klasörünü yerinde bırakır. `config.yaml` dosyasının, oturumların, becerilerin, belleklerin ve sertifika dosyalarının yedeği alınır. Sorun olursa özet sayfasındaki Son güncellemeyi geri al düğmesini kullanın.

Atla kutusuna dikkat edin. Ekrandaki "Kurulum / güncellemeyi atla" kutusu işaretliyken Hermes güncellenmez. Paket daha yeniyse asistan önce onay sorar. Özet sayfasında turuncu "Güncelleme atlandı" yazısı ve Geri dön ve güncellemeyi yap düğmesi görünür.

Yalnızca sertifikayı yenilemek veya modeli değiştirmek istiyorsanız aynı kutuyu işaretleyip paketi seçmeden de asistanı kullanabilirsiniz.

### Hermes açıkken çıkan uyarı

Kuruluma geçmeden önce asistan, `%LOCALAPPDATA%\hermes` altından çalışan süreçleri tespit ederse **Hermes şu an açık** başlıklı bir pencere açar. Pencerede açık süreçler listelenir. Altında bu süreçleri kapatan, kopyalanabilir bir PowerShell komutu durur. Komut salt okunur ve Consolas yazı tipli bir metin kutusunda görünür.

**Komutu kopyala** düğmesi komutu panoya alır ve kısa süre **Kopyalandı** yazısını gösterir. Komutu PowerShell penceresine yapıştırıp kendiniz çalıştırırsınız. Asistan süreçleri kendi başına kapatmaz.

Komut yalnızca listedeki işlem numaralarını ve asistanın gördüğü süreç adlarını hedefler. Örnek biçim şöyledir.

```powershell
Get-Process -Id 15480,8220,23660 -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -in 'python','bash' } | Stop-Process -Force
```

Süreçleri kapattıktan sonra **Tamam** düğmesine basın. Tamam süreçleri yeniden kontrol eder. Hâlâ açık süreç varsa uyarı tekrarlanır. **İptal** düğmesi kurulumu durdurur. Aynı komut kurulum kaydına da yazılır.

## Kayıt dosyaları

Asistanın kaydı `%LOCALAPPDATA%\HermesKurulumAsistani\logs\kurulum_<tarih>.log` yoluna yazılır. API anahtarı ne ekrana ne de bu dosyaya yazılır.

Hermes ev klasörü `%LOCALAPPDATA%\hermes` yolundadır. Kurulum yedeği `%LOCALAPPDATA%\hermes_backup_before_airgap_<tarih>` altına alınır.

## Sorun giderme

- **Exe açılmıyor.** SmartScreen uyarısında Ek bilgi ve Yine de çalıştır adımlarını uygulayın. Özellikler penceresinde Engellemeyi kaldır kutusunu işaretleyin.
- **Hash uyuşmuyor.** Dosyayı bu projenin Releases sayfasından yeniden kopyalayın. Kısmi kopyalanmış bir zip ile kuruluma başlamayın.
- **Hermes şu an açık uyarısı kapanmıyor.** Verilen PowerShell komutunu çalıştırın. Tamam düğmesine basınca asistan yeniden bakar. İptal kurulumu durdurur.
- **Sertifika adımı uyarı veriyor.** Asistan süresi dolmuş dosyayı kabul etmez. 30 gün içinde dolacak sertifika için uyarı gösterir. Windows onay penceresi açılırsa Evet demeniz gerekir. Bu adım başarısız olsa bile dosya ve ortam değişkenleri yeterli olabilir.
- **Model listesi alınamıyor.** Anahtarın yanlış olması, sertifikaya güvenilmemesi, zaman aşımı veya adresin eksik olması bu duruma yol açar. Asistan nedeni Türkçe açıklar.
- **Kurulum yarıda kaldı.** Betik önceki kurulumu kendiliğinden geri yüklemeyi dener. Olmazsa asistan özetindeki Son güncellemeyi geri al düğmesini kullanın. Ayrıntı için kayıt dosyasına bakın.
- **`hermes` komutu bulunamıyor.** Yeni bir terminal açın çünkü yol değişikliği yalnızca yeni pencerelerde geçerli olur. Yine bulunamazsa `%LOCALAPPDATA%\hermes\hermes.cmd --version` komutunu deneyin.

## Bu repodaki dosyalar

- `README.md` bu kılavuzu tutar.
- `CHANGELOG.md` birikimli sürüm geçmişini tutar.
- `release-notes/` klasörü her sürümün Türkçe notunu tutar.
- `RELEASE-ACIKLAMASI-v1.1.1.md` dosyası Releases sayfasına yapıştırılacak kısa açıklamayı tutar. Yalnızca bu sürümün öne çıkanları, kurulum özeti ve SHA256 değerleri yer alır.
- `SHA256SUMS.txt` zip ve exe bütünlük özetini tutar.
- `.gitignore` zip ve exe dosyalarının yanlışlıkla commit edilmesini önler.

Zip ve exe dosyalarını bu klasöre koymayın. Onları yalnızca Releases sayfasına ekleyin.
