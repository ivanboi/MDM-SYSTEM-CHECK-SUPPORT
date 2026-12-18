# Public GitHub release retention

## Current verified public downloads (18 December 2026)

| Platform | Stable tag | Package policy |
| --- | --- | --- |
| Android APK | `v1.1.18` | Signed public APK; Google Play 1.1.19+57 is published (maintainer-confirmed); the signed AAB is kept privately. |
| Windows | `windows-v1.1.19` | Portable x64 ZIP and SHA-256 manifest. |
| macOS | `macos-v1.1.19` | App ZIP and SHA-256 manifest; not notarized. |
| Linux | `linux-v1.1.19` | AppImage, DEB, TAR.GZ, SHA-256 manifest, OpenPGP signature and public key. |

Use [`../releases.json`](../releases.json) for current live public assets and hashes. Never delete an asset referenced by the manifest. Retain the newest **complete** public release per platform, including all verification files, and preserve historical changelogs and Git commit history. Keep private recovery AABs according to their own retention policy.

The manual [prune workflow](../.github/workflows/prune-obsolete-releases.yml) is **allowlisted**, defaults to dry-run and may reference an older set of tags; inspect its exact allowlist and current `releases.json` before any execution. Do not assume it prunes newly superseded releases or automatically removes older tags. Protected `main` and required checks must not be bypassed.
