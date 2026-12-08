# Hermes Agent v1.0.0

## Bu sürümde öne çıkanlar

- **Masaüstü ve web uygulamasının düzeni yenilendi.**.
- **Bu pakette Chromium hazır gelir.**.
- **Hermes açık kalacak şekilde davranır.**.
- **Önbellek kendi süresini yönetir.** Sohbetin önbelleği, yeniden göndermekten ucuz olduğu sürece sıcak tutulur. Boşta kalan sohbet, önbellek dolmadan sıkıştırılır. Durum çubuğu ve `/usage` kalan süreyi gösterir. Varsayılan ayar `prompt_caching.cache_ttl: auto` değeridir.
- **Alt ajanlar çökmeden sonra sürdürülebilir.**.
- **MCP tek ekrandan yönetilir.**.
- **Grup sohbetleri ve gelen kutusu genişledi.**.
- **Kurulum tek soru sorar.** `hermes setup` beş ekran yerine modelin nasıl çalışacağını sorar. Ücretsiz model seçilirse hesap ve anahtar istenmez. İstenmeyen bir arka plan servisi kurulmaz.

## Kurulum

Kurulum **Hermes Kurulum Asistanı** ile yapılır. `HermesKurulumAsistani.exe` dosyasını `HermesAirgapBundle_v1.0.0_Win10_Desktop.zip` dosyasının yanına koyun ve çalıştırın. Asistan aynı klasördeki zip paketini kendiliğinden seçer.

Asistan sırasıyla paketi kontrol eder, şirket sertifikasını işler, kurulumu çalıştırır ve isteğe bağlı model bağlantısını sorar. Ayrıntılı adımlar `README.md` dosyasındadır.

## Dosyalar ve SHA256

Bu sürümün Releases sayfasına eklenecek dosyalar şunlardır.

| Dosya | SHA256 |
|---|---|
| `HermesAirgapBundle_v1.0.0_Win10_Desktop.zip` | `9f6d0b1ac4c7ec9cc88d7ce978d8f7213fb0c1cd0b494f94b77a204626f27fe1` |
| `HermesKurulumAsistani.exe` | `b1e71585577eada5315550899677f2b7492eb1a04f805b9a4115bcf1dc45a6d6` |

İndirdiğiniz dosyayı PowerShell'de şu komutlarla doğrulayın.

```powershell
Get-FileHash .\HermesAirgapBundle_v1.0.0_Win10_Desktop.zip -Algorithm SHA256
Get-FileHash .\HermesKurulumAsistani.exe -Algorithm SHA256
```

Önceki sürümler ve tüm değişiklikler için `CHANGELOG.md` ve `release-notes/` klasörüne bakın.
