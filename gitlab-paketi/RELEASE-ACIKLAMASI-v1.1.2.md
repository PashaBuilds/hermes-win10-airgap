# Hermes Agent v1.1.2

## Bu sürümde öne çıkanlar

- **Dosyaların sürüm geçmişi masaüstünde.** Dosya önizlemesinden bir dosyanın kayıtlı sürümleri açılabilmekte, diskteki dosyayla karşılaştırılabilmekte ve onayla geri yüklenebilmektedir. Bunun için kontrol noktalarının açılması gerekmektedir, varsayılan olarak kapalıdır.
- **Model sorunu anlatmakla kalmıyor, düzeltiyor.** "Bu neden bozuk?" diye sorulduğunda modelin nedeni bulup düzeltmesi, denemesi ve sonra anlatması istenmektedir. Yeni yönerge DeepSeek, Qwen, GLM, Kimi, Mistral, GPT ve Claude gibi modellerde varsayılan olarak açıktır.
- **Yazma onayında değişiklik görünüyor.** `AGENTS.md`, `SOUL.md`, SSH ayarı ve kabuk başlangıç dosyalarına yazma onayı istenirken yapılacak değişiklik artık kartın üzerinde gösterilmektedir.
- **Hafıza değişiklikleri izlenebiliyor.** Hafıza yazma onayı açıksa (`memory.write_approval`, varsayılan kapalı) bekleyen kayıtlar masaüstünde tek pencerede incelenebilmektedir. Hafıza başka bir sohbette değişirse açık sohbetler de bunu bir sonraki mesajda öğrenmektedir.
- **Masaüstü daha hızlı açılıyor.** Hermes arka planda başlarken uygulama açılmakta, son sohbet ve sohbet listesi hemen görünmektedir. Bir sohbette uzun süren komut, diğer sohbetlerde mesaj göndermeyi bekletmemektedir. Uzun sohbetlerin açılması da hızlandırıldı.
- **Dosya düzenleyici dosyayı bozmuyor.** Masaüstünde kaydedilen dosyalarda Windows satır sonları korunmaktadır. UTF-8 olmayan dosyalar (örneğin eski Windows kodlamaları) salt okunur açılmaktadır. Önceden kaydetmek, bu dosyalardaki ASCII dışı harfleri bozuyordu.
- **Paket yine internetsiz çalışıyor.** Araç sürümleri ve Python bağımlılıkları v1.1.1 ile aynıdır, Chromium da paketin içinde gelmektedir. Mevcut Kurulum Asistanı v1.0.4 kullanılmaktadır, yeni bir asistan çıkmadı.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılmaktadır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.1.2_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçmektedir.

Asistan sırasıyla paketi kontrol etmekte, şirket sertifikasını işlemekte, kurulumu çalıştırmakta ve isteğe bağlı model bağlantısını sormaktadır. Ayrıntılı adımlar `README.md` dosyasında yer almaktadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar aşağıda verilmiştir.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.1.2_Win10_Desktop.zip` | `34297c7add62d31209d1cabff8eb300ef2cacc7dfe6e81f36910b554ac5d5bea` |
| `HermesKurulumAsistani.exe` | `2fff199993ee316e8c46985ca6dcfcee6295a6887cbb004a1ca2c03c5a48f14f` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayabilirsiniz.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.1.2_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` dosyasına ve `release-notes/` klasörüne bakabilirsiniz.
