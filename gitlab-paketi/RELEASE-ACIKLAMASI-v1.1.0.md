# Hermes Agent v1.1.0: The Marquee Release

## Bu sürümde öne çıkanlar

- **Zamanlanmış görev önerileri (yeni, varsayılan olarak açık).** Hermes, konuşmada geçen zamana bağlı işler için görev önermektedir. Öneri bir onay kartında gösterilmekte, onaysız kaydedilmemektedir. Kapatmak için `hermes config set cron.proactive false` yazabilirsiniz.
- **Araç bazında izin kuralları.** `config.yaml` içindeki `approvals.tools` ile her araca `allow`, `ask` ya da `deny` verilebilmektedir. Birden çok kural eşleşirse en katısı uygulanmaktadır. Varsayılan olarak tanımlı kural yoktur.
- **Bozuk araç çağrıları turu kilitlemiyor.** Model art arda bozuk parametre gönderirse tur, sınırlı sayıda denemeden sonra açık bir hatayla sonlanmaktadır. Önceden aynı istek yüzlerce kez yinelenebiliyordu.
- **Kopan yanıtlar düzgün birleşiyor.** Bağlantı koptuğunda yanıtın birleşme yerinde kelimeler ve kod satırları artık bölünmemektedir.
- **Sıkıştırma mesaj kaybettirmiyor.** Hermes sohbeti sıkıştırırken kapansa bile az önce yazdığınız mesaj kayıtlı kalmaktadır.
- **Uzun içerik sessizce kesilmiyor.** `read_file`, Excel sayfalarının bütün satırlarını okumaktadır. Önceden 5.000 satırda ve 256 sütunda haber vermeden duruyordu.
- **Masaüstü daha derli toplu.** Her görevin durumu ayrı satırda görünmekte, araç adımları altında katlanmaktadır. Görünüm ayarları tek sayfada toplandı. Binlerce oturumu olan kurulumlarda açılıştan sonra yaşanan donma giderildi.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri v1.0.8 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 bu zip'i de açmaktadır, yeni bir asistan gerekmemektedir.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılmaktadır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.1.0_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçmektedir.

Asistan sırasıyla paketi kontrol etmekte, şirket sertifikasını işlemekte, kurulumu çalıştırmakta ve isteğe bağlı model bağlantısını sormaktadır. Ayrıntılı adımlar `README.md` dosyasında yer almaktadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar aşağıda verilmiştir.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.1.0_Win10_Desktop.zip` | `36a80f80c6336f40a7d34a9cbd607310ab18f10168061ec901679bf9082b0856` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayabilirsiniz.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.1.0_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` dosyasına ve `release-notes/` klasörüne bakabilirsiniz.
