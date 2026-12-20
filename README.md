# Deadlock configuration

Two Deadlock `gameinfo.gi` files tuned for the owner's preferences. [Current evidence and limits](docs/CONFIGS.md)
cover the unmeasured performance impact and outstanding compatibility checks.

## 1. Set up the command (once)

In Windows PowerShell 5.1 or PowerShell 7, download and review the script. It will load from your
[current host profile](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_profiles).

```powershell
$dir = Split-Path $PROFILE
New-Item -ItemType Directory -Force $dir -ErrorAction Stop | Out-Null
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
# Resolve one revision before downloading.
$sha = (Invoke-RestMethod https://api.github.com/repos/ghempy53/deadlock-config/commits/main -UseBasicParsing -ErrorAction Stop).sha
if ($sha -isnot [string] -or $sha -notmatch '^[0-9a-f]{40}\z') { throw 'Could not resolve main to a commit.' }
$download = [IO.Path]::GetTempFileName()
Invoke-WebRequest https://raw.githubusercontent.com/ghempy53/deadlock-config/$sha/scripts/DeadlockConfig-Update.ps1 `
    -OutFile $download -UseBasicParsing -ErrorAction Stop
Get-Content -LiteralPath $download
```

If you trust the [source](scripts/DeadlockConfig-Update.ps1) and reviewed download, run this in the same window.
It replaces the helper beside your profile. Repeat for each host you use.

```powershell
$helper = Join-Path $dir 'DeadlockConfig-Update.ps1'
Copy-Item -LiteralPath $download -Destination $helper -Force -ErrorAction Stop
Unblock-File -LiteralPath $helper -ErrorAction Stop
$load = '. "$PSScriptRoot\DeadlockConfig-Update.ps1"'
if (-not (Test-Path -LiteralPath $PROFILE) -or
    -not (Select-String -LiteralPath $PROFILE -Pattern ('^\s*' + [regex]::Escape($load) + '\s*$') -Quiet)) {
    Add-Content -LiteralPath $PROFILE -Value ("`r`n" + $load) -ErrorAction Stop
}
. $helper
Remove-Item -LiteralPath $download
```

If scripts are disabled, check `Get-ExecutionPolicy -List` and [Microsoft's policy guidance](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies).
Use [manual installation](docs/INSTALL.md) if the profile cannot run.

## 2. Install the config

Close Deadlock. Back up `game\citadel\gameinfo.gi` outside the game folder, then run

```powershell
DeadlockConfig-Update
```

It looks for one Deadlock folder in the Steam libraries it can read, checks the download against
`coverage.json` from the same Git ref, replaces `game\citadel\gameinfo.gi` and prints a green *Installed* line.
`DeadlockConfig-Update -Ex` installs the experimental file instead; [CONFIGS.md](docs/CONFIGS.md) records how the two
differ. It keeps **no backup**. For rollback, restore a known stock copy from the same build or use
[Steam verification](https://help.steampowered.com/en/faqs/view/0C48-FCBD-DA71-93EB) and check the result.

## 3. Update later

- **New config:** close Deadlock and run `DeadlockConfig-Update` again. It targets the latest `main` commit.
  If revision lookup fails, it warns and uses branch URLs of unknown cache age. The hashes must still agree.
  After a Deadlock patch, Steam may replace `gameinfo.gi`; run it again once this repository has been updated for
  that patch.
- **New version of the command:** run `DeadlockConfig-Update -SelfUpdate`, then open a new terminal.

Error messages: [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md#update-command-errors). Manual install:
[INSTALL.md](docs/INSTALL.md).
