# DeadlockConfig-Update: install this repo's gameinfo.gi into Deadlock. Always overwrites the installed file.
# Dot-source this file from your PowerShell profile. Setup: README.md
#
#   DeadlockConfig-Update              stable-config (default)
#   DeadlockConfig-Update -Ex          experimental-config
#   DeadlockConfig-Update -SelfUpdate  replace this script with the latest one from main
#
# Targets Windows PowerShell 5.1 and PowerShell 7.

function DeadlockConfig-Update {
    [CmdletBinding(DefaultParameterSetName = 'Install')]
    param(
        [Parameter(ParameterSetName = 'Install')]
        [switch]$Ex,
        [Parameter(Mandatory = $true, ParameterSetName = 'SelfUpdate')]
        [switch]$SelfUpdate
    )
    if ($PSCmdlet.ParameterSetName -eq 'SelfUpdate' -and -not $SelfUpdate) { return }
    $repo = 'ghempy53/deadlock-config'
    $Branch = 'main'
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

    # Pin the branch tip once so the download has an identifiable revision. If the API is unreachable,
    # fall back to the branch URL, whose cache age is unknown.
    try {
        $ref = (Invoke-RestMethod "https://api.github.com/repos/$repo/commits/$Branch" -UseBasicParsing -ErrorAction Stop).sha
        if ($ref -isnot [string] -or $ref -notmatch '^[0-9a-f]{40}\z') { throw 'GitHub returned an invalid commit SHA.' }
        $label = "$Branch @ $($ref.Substring(0, 7))"
    } catch {
        Write-Warning "Could not resolve $Branch to a commit; using the branch URL, whose cache age is unknown."
        $ref = $Branch
        $label = $Branch
    }
    $raw = "https://raw.githubusercontent.com/$repo/$ref"

    if ($SelfUpdate) {
        $self = $MyInvocation.MyCommand.ScriptBlock.File
        if ([IO.Path]::GetFileName($self) -ne 'DeadlockConfig-Update.ps1') {
            throw 'Self-update requires the standalone DeadlockConfig-Update.ps1 file.'
        }
        $tmp = [IO.Path]::GetTempFileName()
        try {
            Invoke-WebRequest -Uri "$raw/scripts/DeadlockConfig-Update.ps1" -OutFile $tmp -UseBasicParsing -ErrorAction Stop
            $tokens = $null
            $parseErrors = $null
            $ast = [System.Management.Automation.Language.Parser]::ParseFile($tmp, [ref]$tokens, [ref]$parseErrors)
            $statements = $ast.EndBlock.Statements
            if ($parseErrors.Count -gt 0 -or $statements.Count -ne 1 -or
                $statements[0] -isnot [System.Management.Automation.Language.FunctionDefinitionAst] -or
                $statements[0].Name -ne 'DeadlockConfig-Update') {
                throw 'Download is not a valid DeadlockConfig-Update PowerShell script.'
            }
            Copy-Item -LiteralPath $tmp -Destination $self -Force -ErrorAction Stop
            if ((Get-FileHash -LiteralPath $tmp -ErrorAction Stop).Hash -ne (Get-FileHash -LiteralPath $self -ErrorAction Stop).Hash) {
                throw 'Script copy verification failed.'
            }
            Write-Host "Updated $self ($label). Open a new terminal to use it." -ForegroundColor Green
        } finally {
            Remove-Item -LiteralPath $tmp -ErrorAction SilentlyContinue
        }
        return
    }

    $variant = if ($Ex) { 'experimental' } else { 'stable' }
    $folder = "$variant-config"

    # Find Deadlock (Steam app 1422450) in any Steam library. Look for the game folder, not gameinfo.gi, so an install
    # still works after the file was deleted.
    $steam = (Get-ItemProperty 'HKCU:\Software\Valve\Steam' -ErrorAction Stop).SteamPath
    $vdf = Join-Path $steam 'steamapps\libraryfolders.vdf'
    $libs = @($steam)
    if (Test-Path -LiteralPath $vdf) {
        $libs += Select-String -LiteralPath $vdf -Pattern '"path"\s+"(.+?)"' -ErrorAction Stop |
            ForEach-Object { $_.Matches[0].Groups[1].Value -replace '\\\\', '\' }
    }
    $matchesFound = @($libs |
        ForEach-Object { Join-Path $_ 'steamapps\common\Deadlock\game\citadel' } |
        Where-Object { Test-Path -LiteralPath $_ -PathType Container } |
        ForEach-Object { [IO.Path]::GetFullPath($_) } | Sort-Object -Unique)
    if (-not $matchesFound.Count) { throw 'Deadlock (game\citadel folder) not found in any Steam library.' }
    if ($matchesFound.Count -gt 1) { throw 'Multiple Deadlock folders found. Use the manual install instructions.' }
    $target = Join-Path $matchesFound[0] 'gameinfo.gi'
    if (Test-Path -LiteralPath $target -PathType Container) { throw "Expected a file at $target." }

    $tmp = [IO.Path]::GetTempFileName()
    try {
        # Same-source consistency check. A branch fallback may race an update, so fail before copying.
        Invoke-WebRequest -Uri "$raw/docs/reference/coverage.json" -OutFile $tmp -UseBasicParsing -ErrorAction Stop
        $coverage = [IO.File]::ReadAllText($tmp) | ConvertFrom-Json -ErrorAction Stop
        $expected = $coverage.configs_sha256.$variant
        if ($expected -isnot [string] -or $expected -notmatch '^[0-9a-f]{64}\z') {
            throw "Missing or invalid $variant SHA-256 in coverage.json."
        }
        Invoke-WebRequest -Uri "$raw/$folder/gameinfo.gi" -OutFile $tmp -UseBasicParsing -ErrorAction Stop
        $download = [IO.File]::ReadAllText($tmp)
        if ($download -notmatch '(?s)^\s*(?://[^\r\n]*[\r\n]+\s*)*(?:"GameInfo"|GameInfo)\s*\{' -or
            $download -notmatch '(?m)^\s*(?:"ConVars"|ConVars)\s*\{' -or $download -notmatch '\}\s*$') {
            throw "Download is not a gameinfo.gi: $raw/$folder/gameinfo.gi"
        }
        if ((Get-FileHash -LiteralPath $tmp -Algorithm SHA256 -ErrorAction Stop).Hash -ne $expected) {
            throw "Downloaded $folder SHA-256 does not match coverage.json."
        }
        # Always replace the installed file, even when it matches the download.
        $same = (Test-Path -LiteralPath $target) -and (Get-FileHash -LiteralPath $target -ErrorAction Stop).Hash -eq $expected
        Copy-Item -LiteralPath $tmp -Destination $target -Force -ErrorAction Stop
        if ((Get-FileHash -LiteralPath $target -ErrorAction Stop).Hash -ne $expected) {
            throw 'Installed config copy verification failed.'
        }
        $note = if ($same) { ' (unchanged)' } else { '' }
        Write-Host "Installed $folder ($label) -> $target$note" -ForegroundColor Green
        if (Get-Process deadlock, project8, citadel -ErrorAction SilentlyContinue) {
            Write-Warning 'Deadlock is running. Restart it to load the new config.'
        }
    } finally {
        Remove-Item -LiteralPath $tmp -ErrorAction SilentlyContinue
    }
}
