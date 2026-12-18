# Security Policy — MDM SystemCheck

## Security status — 18 December 2026

Current verified public GitHub downloads: Android signed APK **1.1.18+56**; Windows, macOS and Linux **1.1.19+57**. Consult the [live release manifest](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/blob/main/releases.json) for authoritative assets and hashes. The 1.1.19+57 Android AAB was built privately; Google Play publication was confirmed by the maintainer on 18 December 2026, separately from CI. Windows remains unsigned, macOS is not Developer ID signed/notarized, and the Linux checksum manifest has a detached OpenPGP signature. Android 12 is the minimum. The independent signed catalogue is v11 (520 flows across 17 categories).

The maintainer's release records show Android signature verification, analysis, tests and MobSF scan execution passed for the signed APK and AAB. Recent automated source and dependency checks and public catalogue validation completed successfully. These checks do not establish that the released software is vulnerability-free; latest MobSF finding triage, Android 17 and desktop runtime acceptance, and active OVH verifier assessment remain pending. See [current platform and catalogue status](docs/PLATFORM_AND_CATALOG_STATUS.md).

## Supported versions

Security fixes target the [latest stable Android release](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/v1.1.18). Security fixes are intended for current supported releases across all published platforms; fixes for older versions are not guaranteed.

## macOS desktop security

The macOS ZIP is **not** Apple Developer ID signed or notarized. Gatekeeper, XProtect and managed-device policies should remain enabled. The build sandbox requests only network-client/server functions for diagnostics and read/write access to files explicitly selected through the native picker. There is no Apple Store publication. See [macOS installation and security guidance](docs/MACOS_DOWNLOAD.md). The public macOS 1.1.19 ZIP and checksum are listed in GitHub Releases.

## Windows portable ZIP distribution security

Windows 1.1.19 is **unsigned**. See [Windows signing and verification](docs/WINDOWS_SIGNING.md) for trusted signing options and current limitations.

The official Windows x64 release uses a portable ZIP available from this public repository's [Windows GitHub Releases](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.19). It is **not code signed** and has not passed Microsoft Store certification. Download only from this repository, validate the accompanying SHA-256 checksum and keep Windows SmartScreen, antivirus and enterprise protections enabled. SHA-256 is an integrity check, not proof of publisher identity. Windows may warn or block unsigned apps; enterprise-managed devices may prohibit running them entirely.

## Retired Windows MSIX packages

Microsoft Store/MSIX distribution is **discontinued**, and no new MSIX files are generated or published. Older unsigned MSIX files from historical private releases are **unsupported archives**; they are not trusted installers and should not be sideloaded. Download the Windows portable ZIP only from verified [public GitHub Releases](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.19). SHA-256 is an integrity check, not publisher authentication. Keep SmartScreen and enterprise protections enabled.

## Network reference catalogue and offline local import

The [public CSV catalogue](data/network/network-flows.csv) contains vendor-referenced network destinations, **not** a fully verified firewall allowlist. GitHub Actions validates its CSV schema, not the trustworthiness of every destination. Current compatible clients authenticate and can automatically synchronize the signed v11 CSV catalogue from public GitHub on launch (at most once every 24 hours) or explicit refresh, and retains the last verified copy on failure. Manual CSV import remains user-approved and unsigned.

[Merged source PR #25](https://github.com/ivanboi/MDM-SYSTEM-CHECK/pull/25) implements user-selected CSV files originally in the Android 1.1.0 (build 35) APK and explicit confirmation before locally overriding selected device/MDM categories. A locally imported file is **not signed/authenticated**: importing untrusted destinations could trigger probes to an attacker-controlled host. Do not import CSVs from unknown sources. The released synchronizer verifies the manifest's Ed25519 signature, CSV SHA-256 and schema, and retains offline rollback. Older app versions may not support all current catalogue categories; update to the latest app release for current profile support.

OVH is reserved for the optional Android Play Integrity verifier. Diagnostic history and manually chosen network catalogues remain on the device; users should review destination and metadata disclosures before sharing exports.

## Reporting a vulnerability privately

**Never disclose a vulnerability, exploit, secret, or confidential configuration in a public issue.**

Private vulnerability reporting was not enabled at the 15 December 2026 review. If it is enabled in the future, use **Security → Report a vulnerability**. Until then, contact the maintainer through an established private channel. If no confidential channel is available, do not publish technical details in public issues.

Include the application and Android versions, reproduction scenario, impact, and prerequisites, with secrets and personal data redacted. No guaranteed response or remediation timeline is offered.

## Scope and privacy

The application performs outbound DNS, TCP, HTTP(S), NTP, and optional VoWiFi/ePDG diagnostics. UDP 500/4500 transmissions do not prove IKE/IPsec negotiation or functioning VoWiFi service. Successful TCP/HTTPS connections do not prove authentication, MDM enrollment, or push notification delivery.

Results, preferences, and configured MDM endpoints are stored **locally, without dedicated application-level encryption**. They are not automatically uploaded to support. CSV exports may reveal sensitive network information: redact them before sharing.

## Protections described in the code

- Android application storage sandboxing; application backups are disabled. Cleartext HTTP is denied by default, except for narrowly scoped connectivity-check domains used to diagnose captive portals (`connectivitycheck.gstatic.com`, `connectivitycheck.android.com`, `captive.apple.com`, and `www.msftconnecttest.com`).
- Production APKs and AABs use a persistent Android signing key stored securely outside Git; APK and AAB signatures are verified in CI. Signing keys and credentials must never be shared through public support channels.
- TLS certificate and hostname validation for HTTPS; 1.1.5 distinguishes platform-reported hostname mismatch, expired/not-yet-valid certificates, untrusted chains and generic handshake errors without disabling verification.
- Neutralization of CSV values that could be interpreted as spreadsheet formulas.
- Validation of the expected source IP address and port for UDP responses; sending a UDP datagram alone does not prove IPsec connectivity.
- Custom tests are restricted by policy to hosts and networks the administrator is authorized to test.

**Limitations:** a compromised or rooted device may expose history and preferences; exported CSV files are sensitive. Do not enter credentials or secrets in diagnostic fields.

## Controls still to be verified

Further review is needed for temporary CSV file retention, local encryption requirements, request rate limiting, and stronger UDP/NTP validation. Play Integrity is a user-initiated diagnostic. See the [privacy policy](PRIVACY.md) for the verification data flow. Existing installations signed with a different key may require reinstallation, which can erase locally stored data.

## Repository separation

This **public** repository contains documentation, support forms, and approved release assets; the Flutter/Android source code resides in a **private** repository. No secrets, signing files, internal configurations, or source code should be added to this repository.

For non-sensitive functional issues, use the [public issue forms](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/issues/new/choose).

## VirusTotal WebView

File scanning is user initiated. The embedded page uses HTTPS on `www.virustotal.com`, with external HTTPS navigation delegated to the browser. Direct file URL access is disabled. The Android picker returns only an authorized document reference. SystemCheck does not persist the selected document in diagnostic history. VirusTotal handles submissions under its terms and privacy notice. Browser sign-in continues outside the WebView when required.

## Linux OpenPGP release signing

The dedicated Ed25519 public release key and its primary fingerprint (`22DDA2AC2133E3A88761A375F4A9039C27F8CCEA`) are available in [security/](security/README.md). The Linux signing pipeline has passed private validation. The original public Linux 1.1.6 packages remain byte-for-byte unchanged. The detached checksum signature and public key are published and verified. See the [verification instructions](security/README.md).

## Android 1.1.7 static security assessment — 25 November 2026

The signed Android 1.1.7 (43) candidate scored 71/100 (grade A, low risk) in MobSF 4.6.9. The report confirms minSdk 31, targetSdk 36, no maximum SDK, and default cleartext denial with four intentional captive-portal exceptions. HTTP probe responses are unauthenticated and must not be treated as trusted data or used to transmit credentials. This is an accepted diagnostic limitation, not a false positive.

The remaining static findings require contextual review: AndroidX ProfileInstallReceiver is guarded by the platform DUMP permission; ordinary third-party applications cannot normally obtain it. The application-owned Play Integrity request identifier uses SecureRandom. CSV sharing uses app-owned temporary directories with cleanup of old shares; explicit exports use the system document picker. The source now additionally validates native CSV filenames and MIME types and returns a generic verification failure message; these changes are included in the signed 1.1.8 APK. Clipboard, dependency logging, obfuscated RNG and storage call sites, and native library hardening remain under review. The four reported numeric secret candidates match public Ed25519 constants, not private credentials; binary provenance remains to be verified. Static behavior matches for SMS and contacts do not establish actual access; the candidate declares no corresponding permissions.

This assessment is not a penetration-test certification or proof of absence of vulnerabilities. Android 17 and Linux functional acceptance remain pending. The Android 1.1.7 candidate is not confirmed as published to Google Play. No active OVH API testing was performed.

## Release and catalogue integrity

The [public catalogue validation](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/actions/runs/49099068990) and [release manifest refresh](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/actions/runs/49413521457) succeeded. The manifest lists distribution metadata; the APK signature and Linux signed checksum manifest provide stronger publisher-integrity evidence than an unsigned checksum alone. GitHub secret scanning and push protection were enabled and the secret-scanning dashboard showed zero open alerts on 15 December 2026. This is limited to detected and supported secret patterns, not proof of absence. Download only from the official release links and report suspicious assets privately. Never place production source, unpublished findings, tokens, private keys or personal information in public support issues or assets.

## CI and repository governance update — 16 December 2026

On 16 December 2026, a classic branch-protection rule was created for `main` and GitHub confirmed `protected: true`. The [branch settings](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/settings/branches) require pull requests, resolved review conversations, and successful GitHub Actions checks `gitleaks` and `trivy`; PR heads must be up to date with the base. Force pushes and branch deletion are disabled, and administrators may not bypass the rule. No independent reviewer is mandatory for this single-maintainer repository. This does not change repository visibility, account-level security features, production deployment authorization, or scan scope. A failed applicable check must never be bypassed to merge a dependency update.

The CI baseline uses separate Gitleaks history and Trivy dependency/configuration scans. The scans run on pull requests, pushes to main, a weekly schedule, or manual dispatch; jobs use read-only repository tokens, no persisted checkout credentials, and fail on detected secrets or HIGH/CRITICAL Trivy findings. Scanner container versions are explicit tags, not immutable image digests; verify provenance and pin reviewed digests before public production. Dependabot version checks are weekly for github-actions; minor/patch updates are grouped while major updates remain separate. CI execution/results must be independently verified; scanners only cover supported ecosystems and configurations. These are not ASVS/MASVS compliance or production deployment sign-off. The public catalogue and release-integrity controls remain separate; never publish private application source or findings. Commit and release evidence should be recorded after the checks complete.

## Gitleaks historical finding triage — 16 December 2026

The complete Git history scan with Gitleaks v8.24.2 initially flagged 13 `generic-api-key` matches. Every reported historical file/line was individually inspected against the specified commit; none represents an authentication credential or secret:

| Category | Findings | Evidence | Classification |
| --- | ---: | --- | --- |
| Release-signing metadata | 1 | `security/README.md`, line 7 at commit `47689399`: OpenPGP **public signing-subkey fingerprint**, linked to the published public key. | False positive; not private signing material. |
| Samsung Knox connectivity catalogue | 12 | `data/network/network-flows*.csv`, historical commits `9de1cb9`, `4414fc5`, `acd387f`, `8e76144`, `ba8f3d3`, `89e2dbc`: public Knox Mobile Enrollment authentication **service labels**, Samsung-owned hostnames, firewall endpoint ports and vendor documentation URLs. | False positives; endpoint references, not API keys. |

Exactly 13 individual historical fingerprints are documented in [`.gitleaksignore`](.gitleaksignore); **no rule-wide or file-wide exemption** was added. Gitleaks still performs a full Git history scan on PRs and fails on any new or unreviewed finding. The workflow retains only a metadata-only triage report and removes its raw report before upload; it does not print or publish detected secret values. No production key was rotated and Git history was not rewritten because these matches were classified as non-secret public data. If a future scan finds new candidates, investigate them separately rather than extending an allowlist automatically.

Reference: [GitHub Actions Gitleaks triage run](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/actions/runs/49765395533). A [subsequent baseline run on main](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/actions/runs/49889427230) completed successfully, including Gitleaks and Trivy, with the exact-fingerprint allowlist in place.

## Optional SOC/SIEM interoperability

The existing security checks publish a seven-day `soc-evidence.json` GitHub Actions artifact ([security-baseline.yml](.github/workflows/security-baseline.yml)). Schema `ivanboi.security-check.v1` contains repository/run/commit identifiers, trigger, UTC collection time and allowlisted job conclusions only. A successful job is not a vulnerability-free attestation; a failed job may mean findings or scanner failure. Skipped/cancelled is not success; a cancelled workflow may have no evidence. Review original results in GitHub. No raw scanner findings, logs, source, paths or credentials are exported by this job. No network delivery or AiSOC credentials are configured. A future separate, read-only collector must authenticate and verify the authoritative workflow and run before accepting evidence, deduplicate on repository/run/attempt/source, and never execute instructions embedded in telemetry. Only approved metadata may leave GitHub. AiSOC is an optional external service, not a dependency, and no autonomous remediation is enabled.

MDM SystemCheck diagnostics remain local; this integration does not add application telemetry or transmit CSVs.
