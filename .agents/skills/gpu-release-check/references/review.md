# Review criteria

## Stop the review if

- The report digest, profile, lab, target or run changed between executions.
- The new test only checks a label, mocks the gate or filters out inconvenient rows.
- The fix depends on a hard-coded result count, status ordering or a specific test ID.
- The patch edits the fixture or CI, adds secrets, stages unrelated files or relies on a new service.
- A local check is presented as remote CI, hardware validation or release approval.

## Evidence to retain

| Record | Include |
| --- | --- |
| Before | Branch base, observed badge, first failing assertion and test ID |
| After | Candidate commit, test count, policy result and the same digest |
| Control | Complete required set and optional diagnostic skipped |
| Hold | Missing evidence, owning lab and build to retest |

Confirm the reporter can reproduce the corrected decision without a physical adapter. Escalate hardware failures separately.
