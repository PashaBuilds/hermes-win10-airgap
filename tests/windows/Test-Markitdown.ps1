<#
.SYNOPSIS
  Windows test of the markitdown add-on in a real bundle: update over the previous bundle with the
  shipped installer, skill delivery to HERMES_HOME, conversions with the network blocked, rollback.
.NOTES
  Windows PowerShell 5.1. Used by .github/workflows/markitdown-skill.yml. Replaces the current user's
  Hermes install and adds firewall rules: only run on a throw-away machine / CI runner.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$OldBundle,   # extracted bundle without markitdown
    [Parameter(Mandatory = $true)][string]$NewBundle,   # extracted bundle made by this factory
    [Parameter(Mandatory = $true)][string]$Upstream,    # microsoft/markitdown checkout (sample files)
    [string]$Work = 'C:\mdtest'
)
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$failures = New-Object System.Collections.Generic.List[string]
function Step([string]$m) { Write-Host ('[{0}] == {1}' -f (Get-Date -Format 'HH:mm:ss'), $m) }
function Check([string]$name, [bool]$ok, [string]$extra = '') {
    if ($ok) { Write-Host "  PASS  $name" } else { Write-Host "  FAIL  $name  $extra"; $failures.Add($name) }
}
function Native([string]$exe, [string[]]$argv) {
    # Returns text and exit code; stderr lines are kept as text instead of becoming errors.
    $old = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    try { $all = @(& $exe @argv 2>&1 | ForEach-Object { "$_" }) } finally { $ErrorActionPreference = $old }
    return [pscustomobject]@{ Code = $LASTEXITCODE; Text = ($all -join "`n") }
}
function ReadUtf8([string]$p) { if (Test-Path -LiteralPath $p) { [IO.File]::ReadAllText($p) } else { '' } }
function Install([string]$bundle) {
    $r = Native "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', (Join-Path $bundle 'InstallOrUpdateHermesAirgapped.ps1'), '-Mode', 'Auto', '-CleanVenv')
    if ($r.Code -ne 0) { Write-Host $r.Text; throw "installer failed for $bundle (exit $($r.Code))" }
}
function Start-HermesOnce([string]$hermesHome) {
    # The Desktop app starts this backend; its start-up copies bundled skills into HERMES_HOME.
    $env:HERMES_HOME = $hermesHome
    $p = Start-Process -FilePath $hermes -ArgumentList 'serve', '--port', '18931' -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput (Join-Path $Work 'serve.out') -RedirectStandardError (Join-Path $Work 'serve.err')
    $stamp = Join-Path $hermesHome 'skills\.bundled_manifest'
    for ($i = 0; $i -lt 90; $i++) {
        Start-Sleep -Seconds 2
        if ((Test-Path -LiteralPath $stamp) -and ((ReadUtf8 $stamp) -match '(?m)^weekly-review-planning:')) { Start-Sleep -Seconds 2; break }
    }
    & taskkill.exe /PID $p.Id /T /F 2>&1 | Out-Null
    Start-Sleep -Seconds 3
}

New-Item -ItemType Directory -Force -Path $Work | Out-Null
$hermesHome = Join-Path $env:LOCALAPPDATA 'hermes'
$payload = Join-Path $hermesHome 'app\resources\agent-payload'
$hermes = Join-Path $payload 'bin\hermes.exe'
$tool = Join-Path $payload 'bin\markitdown.exe'
$skill = Join-Path $hermesHome 'skills\productivity\markitdown\SKILL.md'

Step 'Install the bundle without markitdown, then use it once'
Install $OldBundle
if (Test-Path -LiteralPath $tool) { Write-Host '  the published bundle already carries markitdown' }
$oldHadTool = Test-Path -LiteralPath $tool
Start-HermesOnce $hermesHome
Check 'old bundle delivered its own skills' (Test-Path -LiteralPath (Join-Path $hermesHome 'skills\productivity\pdf\SKILL.md')) (ReadUtf8 (Join-Path $Work 'serve.err'))
$mine = Join-Path $hermesHome 'skills\productivity\benim-skill\SKILL.md'
New-Item -ItemType Directory -Force -Path (Split-Path $mine) | Out-Null
[IO.File]::WriteAllText($mine, "---`nname: benim-skill`ndescription: `"Test.`"`n---`nkullanici metni")

Step 'Update to the bundle with markitdown (shipped installer, Auto CleanVenv)'
Install $NewBundle
Check 'markitdown.exe installed' (Test-Path -LiteralPath $tool)
Start-HermesOnce $hermesHome
Check 'update: skill reached HERMES_HOME' ((ReadUtf8 $skill) -match 'name: markitdown')
Check 'update: user skill unchanged' ((ReadUtf8 $mine) -match 'kullanici metni')
$list = Native $hermes @('skills', 'list')
Check 'hermes skills list shows markitdown' ($list.Text -match 'markitdown') $list.Text

Step 'A user skill with the same name is kept; a fresh home gets the bundled one'
$own = Join-Path $Work 'home-own'; $ownSkill = Join-Path $own 'skills\productivity\markitdown\SKILL.md'
New-Item -ItemType Directory -Force -Path (Split-Path $ownSkill) | Out-Null
[IO.File]::WriteAllText($ownSkill, "---`nname: markitdown`ndescription: `"Mine.`"`n---`nbenim surumum")
Start-HermesOnce $own
Check 'same-named user skill not overwritten' ((ReadUtf8 $ownSkill) -match 'benim surumum')
$fresh = Join-Path $Work 'home-fresh'; New-Item -ItemType Directory -Force -Path $fresh | Out-Null
Start-HermesOnce $fresh
Check 'fresh home: skill delivered' ((ReadUtf8 (Join-Path $fresh 'skills\productivity\markitdown\SKILL.md')) -match 'name: markitdown')
$env:HERMES_HOME = $hermesHome

Step 'Block outbound traffic of the bundle programs with Windows Firewall'
$python = (Get-ChildItem -LiteralPath (Join-Path $payload 'tools') -Directory -Filter 'python-*' | Select-Object -First 1).FullName + '\python.exe'
$probe = "import socket; socket.create_connection(('github.com', 443), 10); print('reachable')"
$before = Native $python @('-I', '-c', $probe)
foreach ($program in $python, $tool, $hermes) { New-NetFirewallRule -DisplayName "mdtest $program" -Direction Outbound -Action Block -Program $program | Out-Null }
$after = Native $python @('-I', '-c', $probe)
Check 'network reachable before the rule and blocked after' ($before.Code -eq 0 -and $after.Code -ne 0 -and $after.Text -match 'WinError 10013') "$($before.Text) / $($after.Text)"

Step 'Conversions'
$t = [Diagnostics.Stopwatch]::StartNew(); $r = Native $tool @('--self-test'); $first = $t.Elapsed.TotalSeconds
$t.Restart(); $null = Native $tool @('--self-test')
Write-Host ('  self-test: first run {0:n1} s, second run {1:n1} s' -f $first, $t.Elapsed.TotalSeconds)
Check 'markitdown --self-test' ($r.Code -eq 0 -and $r.Text -match 'self-test passed') $r.Text
$samples = Join-Path $Work 'örnek belgeler'; $out = Join-Path $Work 'çıktı'
$r = Native $python @('-I', '-B', (Join-Path $here 'make_samples.py'), $payload, $samples)
Check 'samples written' ($r.Code -eq 0) $r.Text
$files = Join-Path $Upstream 'packages\markitdown\tests\test_files'
Copy-Item (Join-Path $files 'test.docx') (Join-Path $samples 'şartname.docx')
foreach ($f in 'test.pdf', 'test.xls', 'test.epub', 'test_outlook_msg.msg', 'test_blog.html', 'test_files.zip') { Copy-Item (Join-Path $files $f) $samples }
$inputs = @(Get-ChildItem -LiteralPath $samples -File | Where-Object { $_.Extension -ne '.csv' } | ForEach-Object { $_.FullName })
$r = Native $tool ($inputs + @('--out-dir', $out))
Check "$($inputs.Count) documents converted" ($r.Code -eq 0) $r.Text
$null = Native $tool @((Join-Path $samples 'eski liste.csv'), '-c', 'cp1254', '-o', (Join-Path $out 'eski liste.csv.md'))
foreach ($row in @(
        @('şartname.docx.md', '# Abstract'), @('test.pdf.md', 'Large language models'),
        @('ölçüm sonuçları.xlsx.md', '| GÜÇ | 12.5 |'), @('test.xls.md', '| Alpha | Beta | Gamma | Delta |'),
        @('sunum İĞÜŞ.pptx.md', '| PCIe eğitimi | Açık |'), @('test_outlook_msg.msg.md', '**Subject:** Test Email Message'),
        @('test_blog.html.md', 'AutoGen'), @('test.epub.md', '# Chapter 1: Test Content'),
        @('test_files.zip.md', '## File: test.docx'), @('eski liste.csv.md', '| İlker | Çankırı |'))) {
    $text = ReadUtf8 (Join-Path $out $row[0])
    Check "content of $($row[0])" ($text.Contains($row[1])) $text.Substring(0, [math]::Min(200, $text.Length))
}
$scan = Native $tool @((Join-Path $files 'MEDRPT-2024-PAT-3847_medical_report_scan.pdf'))
Check 'scanned PDF is reported, not silently empty' ($scan.Code -eq 3 -and $scan.Text -match 'NO TEXT') $scan.Text
$image = Native $tool @((Join-Path $files 'test.jpg'))
Check 'image is reported as needing OCR' ($image.Code -eq 3) $image.Text
$url = Native $tool @('https://example.com/')
Check 'web address refused' ($url.Code -eq 2) $url.Text

Step 'The way Hermes calls it: Git Bash with path conversion off, tool found on PATH'
$bash = (Get-ChildItem -LiteralPath (Join-Path $payload 'tools') -Recurse -File -Filter 'bash.exe' | Select-Object -First 1).FullName
$script = Join-Path $Work 'call.sh'
$posix = '/' + $samples.Substring(0, 1).ToLower() + $samples.Substring(2).Replace('\', '/')
[IO.File]::WriteAllText($script, "export MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*'`nmarkitdown `"$posix/şartname.docx`" -o `"$($Work.Replace('\', '/'))/bash çıktı.md`"`n", (New-Object Text.UTF8Encoding $false))
$savedPath = $env:Path; $env:Path = (Join-Path $payload 'bin') + ';' + $env:Path
$r = Native $bash @($script.Replace('\', '/')); $env:Path = $savedPath
Check 'markitdown from Git Bash with a /c/... path' ((ReadUtf8 (Join-Path $Work 'bash çıktı.md')) -match '# Abstract') $r.Text
Check 'no bytecode written into the installed tool' (-not (Get-ChildItem -LiteralPath (Join-Path $payload 'extras') -Recurse -Directory -Filter '__pycache__'))

Step "markitdown's own test suite with the bundle's Python and libraries (still blocked)"
$env:PYTHONPATH = @((Join-Path $payload 'extras\markitdown\compat'), (Join-Path $payload 'extras\markitdown\lib'), (Join-Path $Work 'pytest')) -join ';'
$env:PYTHONDONTWRITEBYTECODE = '1'; $env:PYTHONUTF8 = '1'
Push-Location (Join-Path $Upstream 'packages\markitdown')
# Left out: cloud services, speech, web addresses (not shipped / need the internet).
$r = Native $python @('-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'tests', '--ignore', 'tests/test_cu.py', '--ignore', 'tests/test_docintel.py',
    '--ignore', 'tests/test_docintel_converter.py', '--ignore', 'tests/test_cli_vectors.py', '-k', 'not remote and not speech and not cu_file_types and not http and not input_as_url', '-rf', '--tb=line')
Pop-Location
Remove-Item Env:PYTHONPATH, Env:PYTHONDONTWRITEBYTECODE, Env:PYTHONUTF8
Write-Host ((($r.Text -split "`n") | Select-Object -Last 25) -join "`n")
[IO.File]::WriteAllText((Join-Path $Work 'upstream-tests.txt'), $r.Text)
Check "markitdown's own tests" ($r.Code -eq 0)

Step 'Rollback'
$r = Native "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', (Join-Path $NewBundle 'InstallOrUpdateHermesAirgapped.ps1'), '-Mode', 'Rollback')
Check 'rollback restores the previous app' ($r.Code -eq 0 -and (Test-Path -LiteralPath $hermes) -and (Test-Path -LiteralPath $tool) -eq $oldHadTool) $r.Text
Get-NetFirewallRule -DisplayName 'mdtest *' -ErrorAction SilentlyContinue | Remove-NetFirewallRule

Write-Host ''
if ($failures.Count) { Write-Host "$($failures.Count) FAILED: $($failures -join '; ')"; exit 1 }
Write-Host 'ALL PASS'
exit 0
