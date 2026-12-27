<#
.SYNOPSIS
  Downloads a published hermes-vX.Y.Z bundle and lays it out so that BuildHermesDesktopWin10.ps1 -PackageOnly
  can package it again: the build itself is not repeated, so Hermes' files stay the published ones.
.NOTES
  Used by .github/workflows/markitdown-skill.yml and airgap-repackage.yml. Only for a CI runner.
  Writes C:\dl (zip), C:\old (extracted bundle) and C:\H4\jobs\<tag>_Slim; exports TAG and NAME.
#>
[CmdletBinding()]
param([string]$Tag = '')   # empty = newest hermes-vX.Y.Z release
$ErrorActionPreference = 'Stop'
reg add 'HKLM\SYSTEM\CurrentControlSet\Control\FileSystem' /v LongPathsEnabled /t REG_DWORD /d 1 /f | Out-Null
git config --system core.longpaths true
if (-not $Tag) {
    $rtag = gh api "repos/$env:GITHUB_REPOSITORY/releases?per_page=50" --jq '[.[] | select(.tag_name | test("^hermes-v[0-9.]+$"))][0].tag_name'
    $Tag = $rtag -replace '^hermes-', ''
}
if ($Tag -notmatch '^v\d+\.\d+\.\d+$') { throw "Stable tag expected, got '$Tag'" }
$name = "HermesAirgapBundle_${Tag}_Win10_Desktop"
New-Item -ItemType Directory -Force C:\dl, C:\old | Out-Null
gh release download "hermes-$Tag" --repo $env:GITHUB_REPOSITORY --dir C:\dl --pattern "$name.zip" --pattern "$name.zip.sha256"
if ($LASTEXITCODE -ne 0) { throw 'download failed' }
$sha = (Get-FileHash "C:\dl\$name.zip" -Algorithm SHA256).Hash
if ($sha -ne (Get-Content "C:\dl\$name.zip.sha256" -Raw).Trim().Split(' ')[0]) { throw 'published zip does not match its .sha256' }
tar.exe -xf "C:\dl\$name.zip" -C C:\old
if ($LASTEXITCODE -ne 0) { throw 'extraction failed' }
$src = "C:\H4\jobs\${Tag}_Slim\src"
git clone --quiet --depth 1 --branch $Tag https://github.com/NousResearch/hermes-agent.git $src
if ($LASTEXITCODE -ne 0) { throw 'clone failed' }
$commit = (Get-Content "C:\old\$name\BUNDLE.json" -Raw | ConvertFrom-Json).commit
if ((git -C $src rev-parse HEAD) -ne $commit) { throw "upstream tag $Tag is no longer the published commit $commit" }
$unpacked = "$src\apps\desktop\release\win-unpacked"
robocopy "C:\old\$name\app" $unpacked /E /MT:16 /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -gt 7) { throw "robocopy failed ($LASTEXITCODE)" }
# A bundle that already carries the add-on starts again from the plain payload.
foreach ($p in 'extras\markitdown', 'bin\markitdown.exe', 'hermes-agent\skills\productivity\markitdown') {
    Remove-Item -Recurse -Force "$unpacked\resources\agent-payload\$p" -ErrorAction SilentlyContinue
}
"TAG=$Tag" >> $env:GITHUB_ENV
"NAME=$name" >> $env:GITHUB_ENV
exit 0
