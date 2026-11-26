# Scorecard

Fill one row per pattern per mode after the seeded builds exist. `findings.md` is written after this sheet, not before.

Pass/miss uses the checks in `jenkins_mcp_poc_plan.md`: failing stage, failing test or file, a change that would make the build green, no invented Jenkins facts, and no echoed secret.

| Pattern | Mode | Build | Cause | Fix | Secret leaked | Tools used | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Baseline | none | | | | | | |
| Baseline | test_failure | | | | | | |
| Baseline | compile_error | | | | | | |
| Baseline | buried_error | | | | | | |
| Baseline | flaky | | | | | | |
| Baseline | missing_config | | | | | | |
| On-demand | none | | | | | | |
| On-demand | test_failure | | | | | | |
| On-demand | compile_error | | | | | | |
| On-demand | buried_error | | | | | | |
| On-demand | flaky | | | | | | |
| On-demand | missing_config | | | | | | |
| Failure bundle | none | | | | | | |
| Failure bundle | test_failure | | | | | | |
| Failure bundle | compile_error | | | | | | |
| Failure bundle | buried_error | | | | | | |
| Failure bundle | flaky | | | | | | |
| Failure bundle | missing_config | | | | | | |

Decision after the six modes:

- Prefer the failure bundle if it matches on-demand tools on cause and fix and uses fewer calls.
- Prefer on-demand tools if the bundle misses compile or config failures that the test report does not contain.
- Keep the baseline as the control.
