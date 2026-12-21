# Actions storage retention

Preserve metadata-only Gitleaks and SOC evidence for seven days, all security checks, the signed network catalog, and published release assets and manifests. The support workflows produce no optional build artifacts requiring shorter retention. Future rebuildable intermediates should use one-day retention; do not add uploads solely for routine validation. No existing artifact or release deletion is introduced by this policy.

## Maintainer preflight (offline)
Use the reviewed shared Storage Guard from devops-toolkit (PR #7, revision `ec6d9168dca0e46885c34a186f47932f043e8478`) together with Cost Guard. In the authorized toolkit checkout, review `docs/STORAGE-GUARD.md`, inventory the complete billing scope and pending operations, and run:

```sh
python3 scripts/storage_guard.py snapshot.json --purpose essential
```

Use `--purpose optional` for rebuildable outputs. Both guards must approve before triggering paid-capable CI; missing, stale or incomplete evidence blocks the operation. Do not copy billing snapshots into this repository. No automatic deletion or extra workflow is introduced. Required security checks and branch protections remain unchanged.
