# Agent instructions
- Read only the relevant section of docs/REPOSITORY_MAP.md, docs/CI-OPTIMIZATION.md or SECURITY.md. Start with changed paths and targeted diffs (`git diff --name-status origin/main...HEAD` or GitHub compare API); avoid full histories, generated files and lockfiles unless needed.
- Read current revision and check/job metadata once; use failed job/step IDs first. Retrieve only relevant log lines, review and redact before sharing; do not poll or rerun solely for status.
- Preserve required main checks (gitleaks, trivy), scanners, release safeguards and protected branches. No bypass, budget change, VPS deployment or store publication.
- Before a private CI-triggering operation, verify included compute, unbilled queued/running jobs account-wide, worst-case new jobs/retries and included storage. Unknown or exhausted: do not trigger CI. Prepare non-triggering branch changes only.
- Run relevant local tests first; report exact evidence and blockers. Keep the map current, not a duplicate status log.
