# Hermes Agent v1.1.0

## Bu sürümde öne çıkanlar

- **Hermes zamanlanmış görev önerebilir (yeni, varsayılan olarak açık).** Konuşmada zamana bağlı bir iş geçtiğinde Hermes kendiliğinden görev önerir. Önerileri yanıt bitince bir onay kartında listeler ve onay gelmeden kaydetmez.
- **Araç bazında izin kuralları.** `config.yaml` içinde `approvals.tools` altında her araca `allow`, `ask` ya da `deny` verilebilir. Kural aracın adıyla, joker karakterle ya da tek bir parametresiyle yazılabilir. Birden çok kural eşleşirse en katı olan geçerlidir.
- **Model sunucusu yanıtları daha sağlam işlenir.** Model art arda bozuk araç parametresi gönderirse Hermes turu sınırlı sayıda denemeden sonra açık bir hatayla bitirir, daha önce aynı istek yüzlerce kez yinelenebiliyordu.
- **Sohbet sıkıştırması mesaj kaybettirmez.** Hermes sıkıştırma sırasında kapanırsa az önce yazılan mesaj kayıtlı kalır. Başarısız ya da vazgeçilen bir sıkıştırma çalışan sistem istemini ve araç listesini değiştirmez.
- **Uzun metinler sessizce kesilmez.** `read_file` Excel sayfalarının bütün satırlarını okur, daha önce 5.000 satırda ve 256 sütunda haber vermeden duruyordu. Zamanlanmış bir görevin başka bir görevden aldığı çıktı 8.000 yerine 100.000 karaktere kadar isteme girer.
- **Masaüstü.** Sohbette her görevin durumu ayrı satırda görünür ve araç adımları o görevin altında katlanır. Görünüm ayarları tek sayfada toplandı, sık kullanılan ayarlar Gelişmiş bölümünden çıkarıldı.
- **Paket içeriği.** Upstream uyumluluk kontrolü bu sürümde de değişiklik gerektirmedi. Paketteki araçların sürümleri v1.0.8 ile aynıdır. Chromium yine paketin içinde gelir ve tarayıcı aracı ilk kullanımda indirme yapmaz. Yerel llama.cpp motorları yine pakette yoktur.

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
