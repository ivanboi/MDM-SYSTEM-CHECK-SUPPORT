# CI cost optimization

Use ubuntu-slim for SOC evidence; retain full runner for Python catalogue cryptography dependency setup, cancel stale catalog PR checks; preserve daily public release manifest reconciliation, publication behavior, required security checks and scans. Public standard runners already free, so gains are mainly resource efficiency.

## Validation and release guard
This change is prepared without triggering paid CI. The draft must not be merged until a new commit without the skip marker triggers all applicable checks, results on the exact head are successful, and base synchronization/protections are verified. No build or publish workflow has been dispatched. Keep cache storage at included limits; do not cache signing keys, secrets or production artifacts. Do not treat skipped checks as passed. Existing scheduled workflows are unaffected. No budget or VPS changes.
