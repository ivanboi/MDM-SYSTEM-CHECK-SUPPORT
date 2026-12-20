# Repository map
Public release support and network catalogue: data/, scripts/, releases.json, security/. Read docs/PLATFORM_AND_CATALOG_STATUS.md or docs/RELEASE_RETENTION.md for relevant changes. Never edit generated release manifests by hand without understanding the refresh process.

## CI and context
- Workflow definitions: `.github/workflows/` (4 at audit on 2026-12-20).
- Required checks: gitleaks, trivy (verified 2026-12-20; recheck current protection before workflow changes).
- Existing optimization decisions: [CI-OPTIMIZATION.md](CI-OPTIMIZATION.md).
- Current status: use GitHub PR/check metadata for the exact revision; no duplicated live status file. Read only the relevant README section, docs and changed code.
- CI diagnostic: read job names, conclusions and failed steps first. `gh run view RUN_ID --json jobs` is read-only. Do not retrieve full logs unless focused evidence is insufficient.
