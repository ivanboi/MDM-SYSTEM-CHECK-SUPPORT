# Agent instructions
- Start with docs/REPOSITORY_MAP.md and docs/CI-OPTIMIZATION.md only when relevant; SECURITY.md for security changes.
- Read changed paths and targeted diffs before source. Use `git diff --name-status origin/main...HEAD` or the GitHub compare API. Do not load generated files, binaries, lockfiles, or full histories unless specifically needed.
- Read job/check metadata before logs; retrieve only failed steps and redact secrets. Do not poll, rerun repeatedly, or trigger CI solely for status.
- Preserve required main checks (gitleaks, trivy), security scanners and release safeguards. Never bypass branch protection.
- Verify included credit before triggering private CI, including PR creation, pushes and reruns. If unknown or exhausted, prepare changes without opening a PR. No paid budget changes, deployment or store publication.
- Run relevant local tests first. Report files changed, test evidence, unverified items and next steps. Update the map only when its facts change.
