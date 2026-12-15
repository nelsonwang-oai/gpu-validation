---
name: gpu-release-check
description: Reproduce a GPU dashboard release discrepancy, test the release rule against a saved lab run and prepare evidence for a pull request.
---

# Check a GPU release decision

Read the ticket and the current [engineering policy](https://docs.google.com/document/d/1msS6-B5nnzV-M7agcd6PU8NrSAxaWHbzsgyWmPR4LwA/edit) with Google Drive. If Drive is unavailable, use `docs/GPU-REL-10.md` and identify that copy in the review.

1. Match the skipped ID to `data/policy.json`. Distinguish required and optional results before proposing a change.
2. Replay `python3 release_gate.py` and record the observed decision and the policy requirement.
3. Add a test using the complete saved run. Run `python3 -m unittest -v` to show that the new test catches the original decision.
4. For a requested fix, change the gate, rerun the suite and run `python3 verify.py`. In a checkout with `lab.py`, use `python3 lab.py reproduce` before editing and `python3 lab.py verify` before and after the fix to update the dashboard.
5. Report the decision before and after, the input fingerprint, the test results and the lab follow-up. Link the issue. If an open PR already covers this fix, use it for the review handoff.

Keep the driver release decision separate from test success on the dashboard code.
