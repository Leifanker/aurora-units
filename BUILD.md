# Aurora Units build & packaging guide

This document captures the exact steps for producing the signed executable and Windows installer that you can ship to colleagues.

## 1. Prerequisites

| Tool | Purpose | Install hint |
| --- | --- | --- |
| Python 3.10 (x64) + venv | Matches development env | Already in repo (`.venv`). |
| PyInstaller 6+ | Creates the standalone EXE | `pip install pyinstaller` |
| Inno Setup 6+ | Wraps the EXE in an installer | Download from <https://jrsoftware.org/isdl.php> |
| Windows SDK signtool *(optional)* | Code signing | Part of Visual Studio Build Tools |

Ensure dependencies are installed in the virtual environment:

```powershell
cd "c:\Users\leieke\Unit converter"
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pyinstaller
```

## 2. Build the standalone EXE with PyInstaller

The repository now includes `aurora.spec`, which bundles resources, embeds the `.ico`, and emits a GUI-only executable named `AuroraUnits.exe`.

```powershell
cd "c:\Users\leieke\Unit converter"
.venv\Scripts\Activate.ps1
pyinstaller aurora.spec
```

Key outputs:

- `dist/AuroraUnits/AuroraUnits.exe` – portable build
- `build/` – PyInstaller cache (can be deleted after release)

> **Tip:** Run the EXE once to ensure Qt assets load correctly before building the installer.

## 3. Create the Windows installer with Inno Setup

The script `installer/aurora.iss` expects the PyInstaller output in `dist/AuroraUnits`.

```powershell
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer\aurora.iss
```

This produces `dist/installer/Aurora UnitsSetup.exe`, which:

- Installs under `C:\Program Files\Aurora Units` by default
- Creates Start-menu (and optional desktop) shortcuts
- Reuses `resources/icons/app.ico`

### Optional steps
- **Code signing:** `signtool sign /tr http://timestamp.digicert.com /fd SHA256 /a dist/AuroraUnits/AuroraUnits.exe`
- **Smoke test:** Run the installer on a clean VM to verify UAC prompts, uninstall, etc.

## 4. Publishing to GitHub

1. Commit the build artifacts spec + scripts (already versioned) – **do not** commit `dist/` or `build/`.
2. Run tests/QA, then create a tag, e.g. `git tag v1.0.0` and `git push origin --tags`.
3. Open a GitHub Release for `v1.0.0` and upload:
   - `dist/AuroraUnits/AuroraUnits.exe` (portable)
   - `dist/installer/Aurora UnitsSetup.exe` (recommended installer)
4. Add release notes with changelog, build hash, and the PowerShell install snippet below.

## 5. Simple install command for colleagues

Ask colleagues to run the following in an elevated PowerShell prompt (adjust owner/repo + version):

```powershell
$version = "v1.0.0"
$repo = "<github-user>/<repo-name>"
$asset = "Aurora%20UnitsSetup.exe"
$uri = "https://github.com/$repo/releases/download/$version/$asset"
$down = Join-Path $env:TEMP "AuroraUnitsSetup.exe"
Invoke-WebRequest -Uri $uri -OutFile $down
Start-Process $down -Wait
Remove-Item $down
```

They can also download the portable EXE if installer rights are restricted.

## 6. Maintenance checklist

- Update `#define MyAppVersion` in `installer/aurora.iss` and tag names together.
- Keep `requirements.txt` aligned with the packaged environment.
- Whenever resources change, rerun `pyinstaller aurora.spec` to pull them in.
- Document hash sums (SHA256) for each published binary for integrity checks.

With these steps you can reproduce the installer anytime and share it via GitHub Releases + a single PowerShell command.
