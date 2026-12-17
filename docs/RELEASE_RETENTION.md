# Public GitHub release retention

_Last reviewed: 17 December 2026._

Retain only the latest complete stable release per supported platform, currently Android `v1.1.18`, Windows `windows-v1.1.18`, macOS `macos-v1.1.18` and Linux `linux-v1.1.18` (build 56). Keep all associated packages, SHA-256 checksum manifests and the Linux detached signature/public key as a single unit. `releases.json` must continue to point to valid retained assets. Do not remove any current release or its tag.

The superseded public releases `v1.1.14`, `windows-v1.1.16`, `macos-v1.1.16` and `linux-v1.1.16` can be removed once the latest packages and manifest are verified. Preserve historical changelog entries and Git commit history even when downloads are retired. Google Play Android AAB distribution and review status are separate and must not be inferred from GitHub Releases. The private source repository retains its latest recovery AAB under its own policy.

The GitHub connector cannot delete Releases directly. After merging this PR, the manually dispatched [release cleanup workflow](../.github/workflows/prune-obsolete-releases.yml) uses an exact allowlist of the four obsolete tags, checks the active release assets and the public manifest, and defaults to dry-run. A second dispatch with `execute=true` removes only those old Releases and their tags. Do not select execute until the current packages have been verified. This is separate from repository source cleanup or workflow artifact retention.
