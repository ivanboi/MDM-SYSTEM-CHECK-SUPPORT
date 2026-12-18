# Platform and signed catalogue status

_Last reviewed: 18 December 2026. Public release metadata: [releases.json](../releases.json)._

## Current stable releases

| Platform | Version | Package |
| --- | --- | --- |
| Android | [1.1.18+56](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/v1.1.18) | Signed APK |
| Android (Google Play) | [1.1.19+57](https://play.google.com/store/apps/details?id=com.ivanboi.mdmsystemcheck) | Published (maintainer-confirmed) |
| Windows | [1.1.19+57](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.19) | Portable x64 ZIP; unsigned |
| macOS | [1.1.19+57](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/macos-v1.1.19) | ZIP; not notarized or Developer ID signed |
| Linux | [1.1.19+57](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/linux-v1.1.19) | AppImage, DEB, TAR.GZ; signed checksum manifest |

Release Manager [#18](https://github.com/ivanboi/MDM-SYSTEM-CHECK/actions/runs/50302847480) built Android 1.1.19+57 private APK/AAB artifacts and published the three desktop channels. The public Android GitHub APK remains 1.1.18+56. Google Play publication of 1.1.19+57 was confirmed by the maintainer on 18 December 2026; track and rollout coverage were not independently checked.

Desktop 1.1.19+57 releases are published. Linux Mint testing was performed on an earlier build; acceptance of the latest desktop packages remains pending. Android 17 runtime acceptance and detailed review of the latest MobSF findings remain pending.

## Active signed network catalogue

Catalogue v11 contains 520 flows across 17 categories. It is separate from application versions and is published as the canonical [CSV](../data/network/network-flows.csv) with an [Ed25519 manifest](../data/network/network-flows.manifest.json). The manifest is the source of truth for the current catalogue version. The historical v1–v10 catalogue revisions remain available through Git history, not as alternate production filenames.

Flow checks run on the device running SystemCheck. Wildcards, server-to-server destinations, and rows marked non-testable are reference data, not active probes. Motorola and Crosscall profiles cover manufacturer-specific paths; select Android separately for shared Google/Android Enterprise services. Fairphone confirmed there are no dedicated server destinations; use Android. Samsung Knox Manage is a distinct MDM profile, not a Samsung device requirement.

## Security, privacy and limitations

Connectivity does not prove service authentication, MDM enrollment, push delivery, firmware availability or compliance of another device. No manufacturer update payload or device identifier is sent by the Motorola connectivity probe. Diagnostic history is local unless the user exports or shares it. VirusTotal upload requires an explicit user action.

Windows MSIX and Microsoft Store distribution are discontinued. macOS packages are not Developer ID signed or notarized. Use only the package and checksum assets attached to the current release.

See the [security policy](../SECURITY.md) for confidential reporting, release authenticity and assessment limitations. The latest public catalogue validation on 13 December and manifest refresh on 18 December completed successfully; neither establishes vulnerability-free binaries.
