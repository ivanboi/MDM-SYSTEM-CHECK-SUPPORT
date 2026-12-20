# CI maintenance bounds

The prune and release manifest refresh jobs have 10-minute limits. Historical successful job durations sampled 2026-12-20: prune 14 seconds (1 sample), refresh maximum 11 seconds (8 samples). Limits do not alter manual approvals, publication paths, permissions, schedules or required security checks. Validate YAML locally; do not dispatch release maintenance for a timing test. Release artifacts and security evidence retention stay unchanged.
