<# markitdown's own sample files and tests for the version inside a bundle (C:\markitdown) and pytest
   (C:\mdtest\pytest), as Test-Markitdown.ps1 expects them. Used by the CI workflows. #>
param([Parameter(Mandatory = $true)][string]$Bundle, [Parameter(Mandatory = $true)][string]$Python)
$ErrorActionPreference = 'Stop'
$md = (Get-Content (Join-Path $Bundle 'BUNDLE.json') -Raw | ConvertFrom-Json).markitdown
git clone --quiet --depth 1 --branch "v$($md.version)" https://github.com/microsoft/markitdown.git C:\markitdown
if ($LASTEXITCODE -ne 0) { throw 'clone failed' }
if ((git -C C:\markitdown rev-parse HEAD) -ne $md.commit) { throw 'the markitdown tag moved' }
$lock = Join-Path $PSScriptRoot '..\..\factory\HermesAirgapFactoryAuto_v4\extras\markitdown\test-tools.txt'
& $Python -m pip install --quiet --target C:\mdtest\pytest --no-deps --require-hashes -r $lock
if ($LASTEXITCODE -ne 0) { throw 'pytest could not be installed' }
exit 0
