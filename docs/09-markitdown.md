# 9. markitdown (çevrimdışı doküman → Markdown)

Factory v4.9.0'dan itibaren pakette Microsoft'un [markitdown](https://github.com/microsoft/markitdown) aracı ve bunu kullanan bir Hermes skill'i var. İnternet gerekmez.

## Ne ekliyor?

Hermes'in kendi `read_file` aracı PDF, PowerPoint, `.xls`, `.doc`, OpenDocument, RTF ve EPUB dosyalarını zaten metne çeviriyor (`tools/builtin/files/extract.py`, `firecrawl-anydoc`). markitdown'ın getirdiği fark:

| Dosya | Hermes `read_file` (v1.1.1) | markitdown |
|---|---|---|
| `.docx` | Düz satırlar; tablo hücreleri alt alta | Başlık, tablo, liste, kalın yazı ve denklem korunuyor |
| `.xlsx` | Sekmeyle ayrılmış satırlar | Markdown tablosu |
| `.msg`, `.html`, `.zip` | Açamıyor | Çeviriyor |
| `.pdf`, `.pptx`, `.xls`, `.epub` | Markdown | Markdown (benzer; PDF'te hangisinin iyi olduğu dosyaya göre değişiyor) |
| Toplu çevirip `.md` olarak kaydetme | Yok | `--out-dir` |

## Çevrimdışı çalışmayanlar

- **OCR ve resim açıklama:** Resim ve taranmış PDF metin vermez. Araç bunu `NO TEXT` ya da `WARNING ... pages have no text layer` mesajıyla bildirir. markitdown bu durumda boş çıktıyla sessizce biter.
- **Ses dökümü:** markitdown Google'ın web servisini kullanır (`_transcribe_audio.py`). Pakete konmadı.
- **YouTube, web adresi, Azure Document Intelligence / Content Understanding:** İnternet ister. Pakete konmadı; araç `http(s)://` adresini reddeder ve kendi sürecinde ağ bağlantısını kapatır.
- **`.doc` ve `.ppt`:** markitdown desteklemiyor, `read_file` kullanılmalı.

## Hangi sürüm giriyor?

Factory v4.10.0'dan itibaren her pakette Microsoft'un deposundaki **en güncel kararlı** markitdown bulunur. Derleme sırasında `helpers/stage_markitdown.py` şunları yapar:

1. `microsoft/markitdown` deposunun `vX.Y.Z` etiketlerinden en yenisini bulur. `v0.1.8b1` gibi ön sürümler sayılmaz.
2. markitdown'ı PyPI'den değil, o etiketin kaynak kodundan derler. Bağımlılıkları hash'leriyle kilitler; eski kilitteki sürümler uyduğu sürece korunur.
3. Aracı paketin içine koyar ve orada dener: gereken bütün DLL'ler pakette mi, `markitdown --self-test` geçiyor mu, markitdown'ın kendi testleri paketteki Python ile geçiyor mu.
4. Üçü de geçerse sürüm pakette kalır. Yayın bittikten sonra `markitdown-version.json` ve kilit dosyası `main`e yazılır ve yeni yedek olur.
5. Biri geçmezse o sürüm çıkarılır, `markitdown-version.json` içindeki son denenmiş sürüm aynı testlerden geçirilip konur. Release açıklaması hangi sürümün neden kullanıldığını yazar, run'da uyarı görünür.
6. O da geçmezse derleme durur. Yani markitdown'sız paket yayınlanmaz.

Bu kararın nedeni: bozuk bir markitdown sürümü yeni Hermes paketini geciktirmesin, ama denenmemiş bir sürüm de şirkete gitmesin.

v1.1.1 markitdown eklenmeden önce paketlenmişti. Bu yüzden `hermes-v1.1.1-markitdown` adıyla ikinci bir release'i vardır (`.github/workflows/airgap-repackage.yml`); `hermes-v1.1.1` release'i değişmedi.

## Pakete nasıl giriyor?

`BuildHermesDesktopWin10.ps1` uygulamayı paket klasörüne kopyaladıktan sonra, manifest hash'lenmeden önce `helpers/stage_markitdown.py` çalışır:

| Yol (`app\resources\agent-payload\` altında) | İçerik |
|---|---|
| `extras\markitdown\lib\` | Kaynaktan derlenen markitdown ve hash'i sabitlenmiş Windows x64 / Python 3.14 tekerlekleri (`requirements-win32-x64.txt`) |
| `extras\markitdown\cli.py` | Çevrimdışı komut satırı |
| `extras\markitdown\THIRD-PARTY.txt` | Paket ve lisans listesi |
| `bin\markitdown.exe` | `hermes.exe` ile aynı yapıda başlatıcı; paketin kendi Python'unu kullanır |
| `hermes-agent\skills\productivity\markitdown\` | Skill |

- **Hermes'in Python ortamına dokunulmuyor.** Kütüphaneler ayrı klasörde; sürüm çakışması olmaz.
- **Kurulum, doğrulama ve rollback aynı.** Dosyalar `app-manifest.tsv` içinde; installer'da değişiklik yok.
- **Skill kullanıcıya nasıl ulaşıyor?** Hermes masaüstü arka ucu, sohbet ya da gateway başlarken paketteki skill'leri `HERMES_HOME\skills` altına eşitliyor (`tools/skills_sync.py`). Yeni skill hem ilk kurulumda hem güncellemede gelir. Kullanıcının aynı adlı ya da değiştirdiği skill'in üzerine yazılmaz.
- **Rollback'ten sonra** araç gider, skill dosyası kullanıcı klasöründe kalır. Skill bu durumda `read_file` kullanmasını söyler.
- **Bırakmak için:** `BuildHermesDesktopWin10.bat -NoMarkitdown`.

## markitdown'dan bilinçli fark: Magika ve onnxruntime yok

markitdown dosya türünü Google'ın Magika modeliyle tanır, o da onnxruntime ister. İkisi pakete konmadı, yerine `compat/magika.py` geldi (dosya imzası, ZIP/OLE içeriği ve metin kodlamasına bakar):

1. `onnxruntime.dll` `msvcp140.dll` ve `msvcp140_1.dll` ister ([resmî kurulum sayfası](https://onnxruntime.ai/docs/install/): "Windows builds require Visual C++ 2019 runtime"). Pakette bu DLL'ler yok. Visual C++ çalışma zamanı kurulu olmayan bir PC'de markitdown hiç açılmazdı.
2. onnxruntime'ın resmî Windows derlemelerinde telemetri varsayılan olarak açık ([Privacy.md](https://github.com/microsoft/onnxruntime/blob/main/docs/Privacy.md)).

## Lisans

markitdown MIT. Paketlerin kendi lisansları MIT, BSD, Apache-2.0, PSF, MPL-2.0 (certifi) ve benzeri izin verici lisanslar. Hazır tekerleklerin içine gömülü birkaç alt kütüphane farklıdır:

- `lxml` tekerleği iconv içerir: LGPL 2.1.
- `numpy` tekerleği GCC çalışma zamanı içerir: GPL-3.0, GCC Runtime Library Exception ile (bu istisna GPL dışı programlarda kullanıma izin verir).
- `Pillow` alt kütüphaneleri arasında LGPL lisanslı FriBiDi listelenir. Hermes paketi Pillow'u zaten taşıyor.

Kaynak: `lib\<paket>.dist-info` altındaki lisans ve SBOM dosyaları. Tam paket listesi `THIRD-PARTY.txt` içinde. Bu bir hukuk değerlendirmesi değildir.

## Test

- `helpers/check_markitdown.py`: tekerleklerin istediği her DLL pakette ya da Windows'ta var mı, hepsi x64 mü. Her derlemede çalışır.
- `tests/check_markitdown_versions.py`: yeni sürüm testleri geçince alınıyor mu, geçmeyince son denenmiş sürüme dönülüyor mu.
- `tests/compare_bundles.py`: yeniden paketlemede markitdown dışında değişen dosya var mı.
- `.github/workflows/markitdown-skill.yml` → `tests/windows/Test-Markitdown.ps1`: yayınlanmış son paketi kurar, markitdown'lı paketle günceller, Windows Güvenlik Duvarı ile ağı kapatıp doküman çevirir, markitdown'ın kendi testlerini çalıştırır, rollback yapar. Yayınlara dokunmaz.
- Kurulu makinede: `markitdown --self-test`.

**Sınır:** Bu testler GitHub'ın Windows Server makinesinde çalışır. Şirketteki Windows 10 LTSC PC'de henüz denenmedi. Dosya adları ve türleri sentetik ya da markitdown'ın örnekleridir.

## Sürüm yükseltme

- **markitdown:** Kendiliğinden yükselir (yukarıdaki bölüm). Derleme uyarısı yeni sürümün testi geçmediğini söylüyorsa nedenine bak; çoğu zaman `compat/magika.py` ya da `UPSTREAM_TESTS` listesi güncellenmelidir.
- **Hermes'in Python'u değişirse** (3.14 → 3.15): `stage_markitdown.py` derlemeyi durdurur; `python helpers/stage_markitdown.py --relock 3.15` komutunu çalıştır.
