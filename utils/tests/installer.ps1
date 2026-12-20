# Optional offline smoke tests. Run as a script in a fresh PowerShell process without loading a profile.
# Steam, GitHub and process discovery are all replaced by local fixtures.
$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath $PSScriptRoot).Parent.Parent.FullName
$sandbox = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$registryPath = Join-Path $sandbox 'Steam [test]'
$library = Join-Path $sandbox 'Library [1]'
$relative = 'steamapps/common/Deadlock/game/citadel'
$game = Join-Path $library $relative
$installed = Join-Path $game 'gameinfo.gi'
$standalone = Join-Path $sandbox 'DeadlockConfig-Update.ps1'
$version = 'a' * 40
$fixture = 'normal'

function Get-ItemProperty { @{ SteamPath = $registryPath } }
function Get-Process {}
function Invoke-RestMethod { @{ sha = $version } }
function Invoke-WebRequest {
    param($Uri, $OutFile, [switch]$UseBasicParsing)
    $revision = if ($version) { $version } else { 'main' }
    $base = "https://raw.githubusercontent.com/ghempy53/deadlock-config/$revision/"
    if (-not $Uri.StartsWith($base)) { throw "Unexpected URL $Uri" }
    $source = Join-Path $root $Uri.Substring($base.Length)
    [IO.File]::Copy($source, $OutFile, $true)
    if ($fixture -eq 'corrupt' -and $Uri.EndsWith('.gi')) { [IO.File]::AppendAllText($OutFile, ' ') }
    if ($fixture -eq 'malformed' -and $Uri.EndsWith('.ps1')) { [IO.File]::AppendAllText($OutFile, 'extra') }
}

function Assert-Installed($variantName) {
    $source = Join-Path $root "$variantName-config/gameinfo.gi"
    if ((Get-FileHash -LiteralPath $installed).Hash -ne (Get-FileHash -LiteralPath $source).Hash) {
        throw "Expected exact $variantName bytes."
    }
}

function Assert-Rejected([scriptblock]$operation, $reason) {
    try { & $operation } catch {
        if ($_.Exception.Message -like "*$reason*") { return }
        throw
    }
    throw "Expected rejection: $reason"
}

try {
    [void][IO.Directory]::CreateDirectory($game)
    [void][IO.Directory]::CreateDirectory((Join-Path $registryPath 'steamapps'))
    $vdf = Join-Path $registryPath 'steamapps/libraryfolders.vdf'
    [IO.File]::WriteAllLines($vdf, [string[]]@(1, 2 | ForEach-Object { '"path" "' + $library.Replace('\', '\\') + '"' }))
    [IO.File]::Copy((Join-Path $root 'scripts/DeadlockConfig-Update.ps1'), $standalone)
    . $standalone
    DeadlockConfig-Update
    Assert-Installed stable
    DeadlockConfig-Update -Ex
    Assert-Installed experimental
    DeadlockConfig-Update -SelfUpdate:$false
    Assert-Installed experimental
    $version = $null
    DeadlockConfig-Update -Ex
    Assert-Installed experimental
    $version = 'a' * 40
    $fixture = 'corrupt'
    Assert-Rejected { DeadlockConfig-Update } 'SHA-256 does not match'
    Assert-Installed experimental
    [void][IO.Directory]::CreateDirectory((Join-Path $registryPath $relative))
    Assert-Rejected { DeadlockConfig-Update } 'Multiple Deadlock folders'
    $fixture = 'malformed'
    Assert-Rejected { DeadlockConfig-Update -SelfUpdate } 'not a valid'
    $fixture = 'normal'
    DeadlockConfig-Update -SelfUpdate
    Assert-Installed experimental
    Write-Output 'Installer mock tests passed.'
} finally {
    if (Test-Path -LiteralPath $sandbox) { Remove-Item -LiteralPath $sandbox -Recurse -Force }
}
