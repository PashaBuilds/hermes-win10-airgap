# Hermes Agent v0.23.6

## Bu sürümde öne çıkanlar

- **Feishu, Lark, QQ Bot, DingTalk ve Weixin çekirdekten çıkıp eklenti oldu.** Bu dört kanal artık çekirdekte değil, eklenti olarak çalışıyor. Bunları kullanan mevcut kurulumlar eklentiyi otomatik alıyor. Feishu varsayılan olarak kuruluyor ve yapılandırılana kadar boşta bekliyor.
- **ByteRover ve RetainDB bellek sağlayıcıları kaldırıldı.** Bu iki bellek sağlayıcısı artık yok.
- **Zamanlanmış işler için cron Inbox geldi.** Desktop ve Web'de zamanlanmış iş sonuçları için bir cron Inbox var. Bu sonuçlara yerinde devam edilebiliyor.
- **`/loop` komutu `--forever` ve `--later` seçeneklerini kazandı.** Upstream bu seçenekleri v0.23.5 sonrası pencerede sayıyor; ayrıntıyı v0.24.0 notlarına bırakıyor.
- **Sohbet bazlı `/mute` geldi.** `/mute` artık sohbet bazlı bir anahtar olarak çalışıyor.
- **`/usage` ve durum çubukları önbellek durumunu gösteriyor.** Bu yüzeyler, prompt önbelleğinin canlı mı yoksa soğuk mu olduğunu ve kalan süreyi gösteriyor.
- **Nous Portal oturumu dolmadan uyarı geliyor.** Ana kanal, Nous Portal oturumunun süresinin dolmasına yaklaştığında uyarı veriyor.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v0.23.6_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v0.23.6_Win10_Desktop.zip` | `853f0ad94409e0a12c5a0715540a00dd564d6f2fe540f4588211ea6e3fa233f7` |
| `HermesKurulumAsistani.exe` | `b1e71585577eada5315550899677f2b7492eb1a04f805b9a4115bcf1dc45a6d6` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v0.23.6_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
