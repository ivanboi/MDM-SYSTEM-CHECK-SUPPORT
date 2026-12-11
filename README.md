# MDM SystemCheck — downloads and user support

MDM SystemCheck checks network connectivity from the device running the app. It supports Android, Windows, macOS and Linux. Results do not prove MDM enrollment, server authentication, push delivery, firmware availability or remote device compliance.

## Current stable downloads — 11 December 2026

| Platform | Version | Download |
| --- | --- | --- |
| Android | 1.1.14+52 | [Signed APK release](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/v1.1.14) |
| Windows | 1.1.16+54 | [Portable x64 ZIP](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.16) |
| macOS | 1.1.16+54 | [Portable app ZIP](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/macos-v1.1.16) |
| Linux | 1.1.16+54 | [AppImage, DEB and TAR.GZ](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/linux-v1.1.16) |

Use the [release manifest](releases.json) for the current asset URLs and checksums. The production Android AAB is a separate Google Play upload; the maintainer reports that 1.1.17+55 (versionCode 55) was uploaded to Play Console. Processing, acceptance and rollout are unconfirmed. A GitHub APK release does not indicate Play Store status.

## Installation guides

- [Windows download and installation](docs/WINDOWS_DOWNLOAD.md)
- [macOS download and installation](docs/MACOS_DOWNLOAD.md)
- [Windows signing and checksum limits](docs/WINDOWS_SIGNING.md)
- [Current platform and catalogue status](docs/PLATFORM_AND_CATALOG_STATUS.md)
- [Privacy policy](PRIVACY.md)
- [Security policy](SECURITY.md)

Windows is distributed as an unsigned portable ZIP; MSIX and Microsoft Store are discontinued. macOS ZIPs are not Developer ID signed or notarized. Linux has AppImage, DEB and TAR.GZ packages with a detached OpenPGP signature for the checksum manifest.

## Network catalogue

The active signed network catalogue is v11 (520 flows across 17 categories). Catalogue versions are independent of app versions. Its source CSV, manifest, format and maintenance guidance are in [data/network](data/network).

Profiles test device-originated paths. Select common Android checks separately when using Motorola or Crosscall server profiles. Fairphone has no dedicated server profile; use Android. Wildcards and server-to-server destinations are reference material only.

## Privacy and support

Diagnostic history remains on the device unless the user exports or shares it. VirusTotal receives a file only after explicit user selection and confirmation in the app. Do not submit passwords, authentication tokens, serial numbers, IMEI, personal data or confidential network details in public issues. Report vulnerabilities according to [SECURITY.md](SECURITY.md).

Historical changes are recorded in [CHANGELOG.md](CHANGELOG.md). The current status and remaining validation items are maintained in [PLATFORM_AND_CATALOG_STATUS.md](docs/PLATFORM_AND_CATALOG_STATUS.md).
