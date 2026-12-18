# MDM SystemCheck — downloads and user support

MDM SystemCheck checks network connectivity from the device running the app. It supports Android, Windows, macOS and Linux. Results do not prove MDM enrollment, server authentication, push delivery, firmware availability or remote device compliance.

## Current stable downloads — 18 December 2026

| Platform | Version | Download |
| --- | --- | --- |
| Android (GitHub APK) | 1.1.18+56 | [Signed APK release](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/v1.1.18) |
| Android (Google Play) | 1.1.19+57 | [Google Play](https://play.google.com/store/apps/details?id=com.ivanboi.mdmsystemcheck) |
| Windows | 1.1.19+57 | [Portable x64 ZIP](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.19) |
| macOS | 1.1.19+57 | [Portable app ZIP](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/macos-v1.1.19) |
| Linux | 1.1.19+57 | [AppImage, DEB and TAR.GZ](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/linux-v1.1.19) |

Use the [verified release manifest](releases.json) as the authoritative source for current public asset URLs, version/build numbers and checksums. Android GitHub APK remains **1.1.18+56**; Google Play **1.1.19+57** was published (maintainer-confirmed, 18 December 2026). Google Play availability depends on your account and release track.

In **About**, Android users can open Google Play. On Windows, macOS and Linux, select **Check for updates** to find a newer stable package. Verify the download, close the app and install it manually.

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

[Report an issue (GitHub account required)](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/issues/new/choose). A GitHub account is required to submit an issue or feature request. Issues are public; do not include personal data, credentials or confidential network information. Report vulnerabilities privately as described in the security policy.

Diagnostic history remains on the device unless the user exports or shares it. VirusTotal receives a file only after explicit user selection and confirmation in the app. Do not submit passwords, authentication tokens, serial numbers, IMEI, personal data or confidential network details in public issues. Report vulnerabilities privately according to [SECURITY.md](SECURITY.md). The catalogue validation and release-manifest checks have passed recently; they are not a full security audit.

Historical changes are recorded in [CHANGELOG.md](CHANGELOG.md). The current status and remaining validation items are maintained in [PLATFORM_AND_CATALOG_STATUS.md](docs/PLATFORM_AND_CATALOG_STATUS.md).

## Security automation

See [SECURITY.md](SECURITY.md) for the CI baseline, branch governance status, reporting procedure and release limitations. Review security check results before merging or publishing; automated checks are not a certification.
