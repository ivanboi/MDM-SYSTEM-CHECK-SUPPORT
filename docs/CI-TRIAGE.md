# Lightweight CI triage
1. Inspect the exact commit and job/check metadata, e.g. `gh run view RUN_ID --json jobs`. Identify failed job IDs and step numbers; do not repeatedly poll.
2. Read only the failed step or a bounded local excerpt; redact secrets, URLs containing credentials and personal information before sharing.
3. Preserve existing required Gitleaks/Trivy checks, evidence artifacts and publication safeguards. Do not repeat checks solely for a status report.
4. Validate changes locally and record the actual check result. Never treat missing/incomplete metadata as success. Do not open branches or PRs that could consume paid runners without checking credit.
