# Sürüm notları (Türkçe özet)

Her airgap release'inin açıklaması, o Hermes sürümünde bir önceki sürüme göre nelerin değiştiğini anlatan Türkçe bir özetle başlar. Aynı metnin altında **Önceki sürümler** bölümü yer alır; bu bölüm, bu repodaki daha eski bütün airgap paketlerinin notlarını yeniden eskiye listeler. Özet ayrıca `SURUM-NOTLARI-<sürüm>.md` olarak release'e eklenir; e-postaya doğrudan yapıştırılabilir. Bütün sürümlerin birleşik kopyası repo kökündeki `CHANGELOG.md` dosyasının airgap bölümündedir. Factory ve kurulum asistanı tarihi aynı dosyanın ikinci bölümünde durur.

Özeti `.github/scripts/release_notes.py` hazırlar. Kaynak sırası:

1. **Bu klasördeki `<sürüm>.md` dosyası** (ör. `v0.22.5.md`). Varsa olduğu gibi kullanılır. Elle ya da bir asistanla yazılmış, kontrol edilmiş metin buraya konur.
2. **Yapay zekâ ile otomatik özet (isteğe bağlı).** Repo secret'ı `NOTES_LLM_API_KEY` tanımlıysa, OpenAI uyumlu bir `/chat/completions` uç noktasına upstream sürüm notları ve commit başlıkları gönderilir. Uç nokta ve model repo değişkenleriyle seçilir: `NOTES_LLM_BASE_URL` (varsayılan `https://api.openai.com/v1`) ve `NOTES_LLM_MODEL` (varsayılan `gpt-4.1`).
3. **Yedek.** İkisi de yoksa ya da başarısız olursa release yine yayımlanır; özetin üretilemediği yazılır ve upstream'in İngilizce notları açılır bir bölümde eklenir.

Özet hiçbir durumda zip yayınını durdurmaz. "Önceki sürüm", bu repodaki bir önceki airgap paketidir; yoksa bir önceki stabil upstream sürümdür. Release body'si GitHub'ın yaklaşık 125.000 karakterlik sınırına yaklaşırsa script en eski notları body'den çıkarır ve `CHANGELOG.md` bağlantısı bırakır.

Notta `**Sürümün adı: …**` satırı varsa bu ad release başlığına da yazılır, ör. `Hermes v1.1.0: The Marquee Release - Windows 10 airgap paketi`. Notlar şirket içinde paylaşıldığı için bu reponun durduğu hesaba bağlantı içermez; script böyle bağlantıları çıkarır, CI da kontrol eder.

Dosya adında ek varsa (ör. `v1.1.1-markitdown.md`), aynı Hermes sürümünün bizim eklememizle hazırlanan ikinci paketidir. Release etiketi `hermes-v1.1.1-markitdown` olur ve `.github/workflows/airgap-repackage.yml` tarafından yayınlanır. Notlarda `v1.1.1 + markitdown` diye yazılır ve v1.1.1 ile v1.1.2 arasında sıralanır.

Var olan bir release'in yalnızca özetini yenilemek için **Actions → Release notes (Turkish summary only) → Run workflow** çalıştırılır ve sürüm girilir (ör. `v0.22.5`). Bu iş zip'e dokunmaz; yalnızca açıklamanın özet bölümünü (birikimli geçmiş dahil), `SURUM-NOTLARI` dosyasını ve repo içindeki `CHANGELOG.md` airgap bölümünü günceller. `dry_run` seçilirse sadece özeti gösterir.

> Not: GitHub Models 30 Temmuz 2026'da kapatıldığı için `GITHUB_TOKEN` ile ücretsiz model çağrısı artık mümkün değil; otomatik özet için ayrı bir API anahtarı gerekir.
