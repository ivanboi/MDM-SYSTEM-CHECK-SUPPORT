# Windows portable download and installation

MDM SystemCheck for Windows is distributed as an x64 portable ZIP. MSIX and Microsoft Store distribution are discontinued.

## Download

- [Current stable Windows release — 1.1.19+57](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.19)
- Assets: `MDM-SystemCheck-Windows-x64.zip` and `SHA256SUMS-windows.txt`

## Install and run

1. Download the ZIP and checksum from the official GitHub release.
2. Extract all files to a folder. Keep the DLLs and `data` directory beside the executable.
3. Run `mdm_system_check.exe`; administrator privileges are not required.
4. To update, use **About → Check for updates** to find the newest published ZIP. Download it, verify the checksum and extract it into a new folder; installation remains manual.

## Export reports

Choose **Save to device** after a diagnostic. The native Save As dialog starts in Downloads; choose another folder if needed. Reports are saved only where you select.

## Integrity and security

The executable is not Authenticode-signed. The SHA-256 checksum detects accidental file changes; it does not authenticate the publisher. Do not disable SmartScreen, antivirus or organization security controls to run the application. See [Windows signing status](WINDOWS_SIGNING.md).

## Scope

Diagnostics run on this Windows computer. They do not verify a remote phone's connectivity, MDM enrollment, or operating-system compliance. Google Play Integrity and VirusTotal file selection are Android-only.

[macOS installation](MACOS_DOWNLOAD.md) · [Platform and catalogue status](PLATFORM_AND_CATALOG_STATUS.md)
