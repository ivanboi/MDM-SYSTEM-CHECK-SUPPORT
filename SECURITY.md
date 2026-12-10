# Security Policy — MDM SystemCheck

## Security status — 10 December 2026

Android 1.1.14+52 is the latest stable signed APK; the signed AAB is available privately for manual Google Play submission. Both release workflows passed Flutter static analysis, unit/widget tests, signature verification, SHA-256 checksum generation and MobSF static analysis. The APK also passed the compiled backup-policy check. Both binaries contain 1,043,764 bytes (1.04 MB) of uncompressed DEX and private R8 mapping artifacts were retained. This is below the 10 MB DEX threshold discussed for Google Play's upcoming optimization requirements; Android vitals memory metrics and Play rollout remain unverified. Scan completion is not proof of absence of vulnerabilities; detailed MobSF findings comparison, Android 17 runtime acceptance and comprehensive desktop security reviews remain pending. Android 12 minimum; narrowly scoped captive-portal HTTP exceptions remain intentional. No active OVH API penetration testing is asserted. See the [current release manifest](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/blob/main/releases.json).

## Supported versions

Security fixes target the [latest stable Android release](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/v1.1.14). Fixes for older versions are not guaranteed.

## macOS desktop security

The macOS ZIP is **not** Apple Developer ID signed or notarized. Gatekeeper, XProtect and managed-device policies should remain enabled. The build sandbox requests only network-client/server functions for diagnostics and read/write access to files explicitly selected through the native picker. There is no Apple Store publication. See [macOS installation and security guidance](docs/MACOS_DOWNLOAD.md). The public macOS 1.1.13 ZIP and checksum have been verified in GitHub Releases.

## Windows portable ZIP distribution security

Windows 1.1.13 is **unsigned**. See [Windows signing and verification](docs/WINDOWS_SIGNING.md) for trusted signing options and current limitations.

The official Windows x64 release uses a portable ZIP available from this public repository's [Windows GitHub Releases](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.13). It is **not code signed** and has not passed Microsoft Store certification. Download only from this repository, validate the accompanying SHA-256 checksum and keep Windows SmartScreen, antivirus and enterprise protections enabled. SHA-256 is an integrity check, not proof of publisher identity. Windows may warn or block unsigned apps; enterprise-managed devices may prohibit running them entirely.

## Retired Windows MSIX packages

Microsoft Store/MSIX distribution is **discontinued**, and no new MSIX files are generated or published. Older unsigned MSIX files from historical private releases are **unsupported archives**; they are not trusted installers and should not be sideloaded. Download the Windows portable ZIP only from verified [public GitHub Releases](https://github.com/ivanboi/MDM-SYSTEM-CHECK-SUPPORT/releases/tag/windows-v1.1.13). SHA-256 is an integrity check, not publisher authentication. Keep SmartScreen and enterprise protections enabled.

## Network reference catalogue and offline local import

The [public CSV catalogue](data/network/network-flows.csv) contains vendor-referenced network destinations, **not** a fully verified firewall allowlist. GitHub Actions validates its CSV schema, not the trustworthiness of every destination. Version 1.1.5 authenticates and can automatically synchronize the signed v9 CSV catalogue from public GitHub on launch (at most once every 24 hours) or explicit refresh, and retains the last verified copy on failure. Manual CSV import remains user-approved and unsigned.

[Merged source PR #25](https://github.com/ivanboi/MDM-SYSTEM-CHECK/pull/25) implements user-selected CSV files originally in the Android 1.1.0 (build 35) APK and explicit confirmation before locally overriding selected device/MDM categories. A locally imported file is **not signed/authenticated**: importing untrusted destinations could trigger probes to an attacker-controlled host. Do not import CSVs from unknown sources. The released synchronizer verifies the manifest's Ed25519 signature, CSV SHA-256 and schema, and retains offline rollback. Clients 1.1.3–1.1.4 cannot parse the categories introduced in v7 and retained in v9; version 1.1.5 is required for the active catalogue.

OVH is reserved for the optional Android Play Integrity verifier. Diagnostic history and manually chosen network catalogues remain on the device; users should review destination and metadata disclosures before sharing exports.

## Reporting a vulnerability privately

**Never disclose a vulnerability, exploit, secret, or confidential configuration in a public issue.**

Use **Security → Report a vulnerability** in this repository **if private vulnerability reporting is enabled**. Otherwise, contact the maintainer through an established private channel. If no confidential channel is available, do not publish technical details in public issues.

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

## Catalogue v9 operational status

Catalogue v9 (24 November 2026): 522 records in 18 categories, automatically signed and published using the existing Ed25519 key. Retrieval confirmed by the maintainer on Android APK and Windows Win32. Native macOS retrieval is maintainer-confirmed; post-update APNs/enrollment connectivity tests remain pending. Six legacy APNs gateway records are documentation-only and 15 records were added, including fallback, provider-only references and macOS enrollment paths. The v9 Motorola and Crosscall additions remain available. Network reachability does not prove enrollment, OTA availability or push delivery. Source version 1.1.6+42 includes cache bypass, one checksum-mismatch retry and detailed sync errors; public 1.1.6 binaries are verified; Google Play publication is maintainer-confirmed.


## Catalogue v9 publication record

Catalogue v9 (24 November 2026): 522 records in 18 categories, automatically signed and published using the existing Ed25519 key. Retrieval confirmed by the maintainer on Android APK and Windows Win32. Native macOS retrieval is maintainer-confirmed; post-update APNs/enrollment connectivity tests remain pending. Six legacy APNs gateway records are documentation-only and 15 records were added, including fallback, provider-only references and macOS enrollment paths. The v8 Motorola and Crosscall additions remain available. Network reachability does not prove enrollment, OTA availability or push delivery. Source version 1.1.6+42 includes cache bypass, one checksum-mismatch retry and detailed sync errors; public 1.1.6 binaries are verified; Google Play publication is maintainer-confirmed.

## Linux OpenPGP release signing

The dedicated Ed25519 public release key and its primary fingerprint (`22DDA2AC2133E3A88761A375F4A9039C27F8CCEA`) are available in [security/](security/README.md). The Linux signing pipeline has passed private validation. The original public Linux 1.1.6 packages remain byte-for-byte unchanged. The detached checksum signature and public key are published and verified. See the [verification instructions](security/README.md).

## Android 1.1.7 static security assessment — 25 November 2026

The signed Android 1.1.7 (43) candidate scored 71/100 (grade A, low risk) in MobSF 4.6.9. The report confirms minSdk 31, targetSdk 36, no maximum SDK, and default cleartext denial with four intentional captive-portal exceptions. HTTP probe responses are unauthenticated and must not be treated as trusted data or used to transmit credentials. This is an accepted diagnostic limitation, not a false positive.

The remaining static findings require contextual review: AndroidX ProfileInstallReceiver is guarded by the platform DUMP permission; ordinary third-party applications cannot normally obtain it. The application-owned Play Integrity request identifier uses SecureRandom. CSV sharing uses app-owned temporary directories with cleanup of old shares; explicit exports use the system document picker. The source now additionally validates native CSV filenames and MIME types and returns a generic verification failure message; these changes are included in the signed 1.1.8 APK. Clipboard, dependency logging, obfuscated RNG and storage call sites, and native library hardening remain under review. The four reported numeric secret candidates match public Ed25519 constants, not private credentials; binary provenance remains to be verified. Static behavior matches for SMS and contacts do not establish actual access; the candidate declares no corresponding permissions.

This assessment is not a penetration-test certification or proof of absence of vulnerabilities. Android 17 and Linux functional acceptance remain pending. The Android 1.1.7 candidate is not confirmed as published to Google Play. No active OVH API testing was performed.
