# macOS portable download and installation

MDM SystemCheck for macOS is distributed as a ZIP containing the complete `MDM SystemCheck.app` bundle. It is not available from the Mac App Store.

## Download

- [Current stable macOS release — 1.1.19+57](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/macos-v1.1.19)
- Assets: `MDM-SystemCheck-macOS.zip` and `SHA256SUMS-macos.txt`

## Install and run

1. Download the ZIP and checksum from the official GitHub release.
2. Unzip it and move the complete application bundle to a writable location.
3. Launch only if macOS security policy allows it. Administrator privileges are not required by the app.

## Apple security and integrity

This package is not Apple Developer ID signed or notarized. Gatekeeper or managed security policy may prevent launch. Do not disable Gatekeeper, SIP, XProtect or organizational protections. SHA-256 checks file integrity but does not authenticate the publisher.

From Terminal in the download folder, compare the computed hash with the release checksum:

```sh
shasum -a 256 MDM-SystemCheck-macOS.zip
cat SHA256SUMS-macos.txt
```

## Scope

Diagnostics run on this Mac and do not assess remote devices or MDM enrollment. Google Play Integrity and VirusTotal file selection are Android-only. **About → Check for updates** can find and open the latest package download; the app does not install updates automatically.

[Windows installation](WINDOWS_DOWNLOAD.md) · [Platform and catalogue status](PLATFORM_AND_CATALOG_STATUS.md)
