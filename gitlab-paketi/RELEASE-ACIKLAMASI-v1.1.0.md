# Hermes Agent v1.1.0

## Bu sürümde öne çıkanlar

- **Zamanlanmış görev önerileri (yeni, açık gelir).** Hermes konuşmada zamana bağlı bir iş görürse görev önerir. Öneriyi onay kartında gösterir, onaysız kaydetmez. Kapatmak için `hermes config set cron.proactive false` yazın, ayar sonraki oturumda geçerli olur.
- **Araç bazında izin kuralları.** `config.yaml` içindeki `approvals.tools` ile her araca `allow`, `ask` ya da `deny` verilebilir. Birden çok kural eşleşirse en katısı geçerlidir. Varsayılan olarak kural yoktur.
- **Bozuk araç çağrıları turu kilitlemez.** Model art arda bozuk parametre gönderirse tur sınırlı sayıda denemeden sonra açık bir hatayla biter. Önceden aynı istek yüzlerce kez yinelenebiliyordu.
- **Kopan yanıtlar düzgün birleşir.** Bağlantı koptuğunda yanıtın birleşme yerinde kelimeler ve kod satırları bölünmez.
- **Sıkıştırma mesaj kaybettirmez.** Hermes sohbeti sıkıştırırken kapansa bile az önce yazdığınız mesaj kayıtlı kalır.
- **Uzun içerik sessizce kesilmez.** `read_file` Excel sayfalarının bütün satırlarını okur. Önceden 5.000 satırda ve 256 sütunda haber vermeden duruyordu.
- **Masaüstü daha derli toplu.** Her görevin durumu ayrı satırda görünür, araç adımları altında katlanır. Görünüm ayarları tek sayfada toplandı. Binlerce oturumu olan kurulumlarda açılıştan sonraki donma giderildi.
- **Paket yine internetsiz çalışır.** Araç sürümleri v1.0.8 ile aynıdır ve Chromium paketin içindedir. Mevcut Kurulum Asistanı v1.0.4 bu zip'i de açar, yeni asistan gerekmez.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.1.0_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.1.0_Win10_Desktop.zip` | `36a80f80c6336f40a7d34a9cbd607310ab18f10168061ec901679bf9082b0856` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.1.0_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
