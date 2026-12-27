# Testler

| Dosya | Ne yapar | Nasıl |
|---|---|---|
| `parse.ps1` | Script'leri PowerShell parser'ıyla parse eder; Windows PowerShell 5.1'de çalışmayacak PS 7 sözdizimini (`??`, `?.`, `&&`, `\|\|`, ternary) yakalar | `pwsh -File tests/parse.ps1 <dosya.ps1>...` (Windows'ta: `factory\...\ValidateFactoryScripts.bat`) |
| `check_worker.py` | Factory worker'ını bir Hermes checkout'una karşı çalıştırır; win32-x64 araç seçimini ve bağımlılık zincirini gösterir, upstream hook'ları kaymışsa uyarır | `python3 -I tests/check_worker.py <hermes-src>` |
| `check_markitdown_versions.py` | Factory'nin markitdown sürüm seçimini gerçek payload ile dener: yeni sürüm geçince alınır, geçmeyince son denenmiş sürüm konur | `python tests/check_markitdown_versions.py <agent-payload kopyası>` (Windows) |
| `compare_bundles.py` | Yeniden paketlenen pakette markitdown dışında değişen dosya olmadığını gösterir | `python3 tests/compare_bundles.py <eski> <yeni>` |
| `windows/Test-Markitdown.ps1` | Gerçek paketle Windows testi: güncelleme, skill dağıtımı, ağ kapalıyken çeviri, rollback | `.github/workflows/markitdown-skill.yml`, `airgap-repackage.yml` |
| `sim/run-sim.sh` | Linux + PowerShell 7 + stub exe'lerle uçtan uca simülasyon: factory `-PackageOnly`, installer'ın 10 senaryosu, CLI pilot v1.2, masaüstü delta kiti | `PWSH=/path/to/pwsh tests/sim/run-sim.sh` (zip, unzip, git gerekli) |
| `sim/stubs/` | `robocopy.exe`, `tar.exe`, `hermes.exe` ve `Hermes Agent.exe` yerine geçen bash script'leri | — |

Son çalıştırma (11.12.2026): `run-sim.sh` **27/27 PASS**. `check_worker.py`, Hermes v1.0.1 kaynağında **OK** verdi. Seçim python, uv, node, npm, ffmpeg, ripgrep, git ve chromium. İlk kullanım kümesi Chromium ile beş llama.cpp motorudur. llama.cpp adları `REVIEWED_OMIT` içindedir ve seçime girmez. Kümede sınıflandırılmamış bir ad olursa kontrol **REVIEW NEEDED** verir. `pnpm` kilitte yeni bir `build_only` pakettir ve seçimin dışındadır.

**Sınır:** Simülasyon Windows PowerShell 5.1 ve .NET Framework'e özgü davranışları kanıtlayamaz. Ayrıntılar `docs/05-test-ve-dogrulama.md` içinde.
