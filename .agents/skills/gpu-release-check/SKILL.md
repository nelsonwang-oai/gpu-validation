---
name: gpu-release-check
description: Investigate a GPU validation discrepancy, reproduce a false release decision, add a failing regression, verify a narrow patch and prepare evidence for human review. Use for required skips, missing results, duplicate test IDs and disagreements between a driver badge and its lab record.
---

# GPU release check

**Input** — a GitHub issue, an assigned checkout and the relevant validation profile.  
**Output** — a verified code change, a before-and-after comparison and the remaining lab action.

## Select the workspace

- **With the local workbench** — use the `lab.py` commands below. They bind evidence to one branch and refuse archived runs.
- **Standalone repository** — skip all `lab.py` calls. Capture `git rev-parse HEAD` and the SHA-256 printed by `python3 verify.py`. Reproduce with `python3 release_gate.py`. Run the unit suite before and after the gate edit, capture the failure first and rerun the policy controls. Review `git diff` before committing. Use the review template directly. Keep publication subject to the same authorization and scope.

## 1. Bind the investigation to one run

Read `AGENTS.md` first. In the assigned working directory, capture the following.

```sh
python3 lab.py status
git status --short --branch
git diff --stat
```

Read [GitHub issue #1](https://github.com/nelsonwang-oai/gpu-validation/issues/1) through the GitHub plugin when working live. Check that the open issue is BUG-1042, the product is Arc Graphics and the record is build 8421, run VAL-8421-07, test PM-010. Quote the observed decision and summarize the acceptance criteria. Only then run `python3 lab.py pickup 1`. Stop on a different record, an archived checkout, conflicting edits or inaccessible ticket. The saved ticket supports local practice and does not establish a live pickup.

Read [GPU-REL-10](https://docs.google.com/document/d/1msS6-B5nnzV-M7agcd6PU8NrSAxaWHbzsgyWmPR4LwA/edit) in the connected policy source if available. The repository copy lives in `docs/GPU-REL-10.md`. Record which revision you used. Stop and ask the policy owner to resolve conflicting rules.

## 2. Reconstruct the release decision

```sh
python3 lab.py reproduce
python3 -B release_gate.py
python3 -B -m unittest -v
python3 -B verify.py
```

Trace one test from `load_run()` through `ready_to_release()` to the displayed decision. Compare the required list and the results by ID. Distinguish a missing row, an absent status and an explicit skip.

| Signal | What to inspect | What to preserve |
| --- | --- | --- |
| All unit tests pass and policy fails | Coverage gap in the unit suite | Both outputs and exit codes |
| PM-010 has zero runtime | Lab note and bench availability | Original skip and owner |
| PM-009 passed | Different power state and test ID | Its independent pass |
| Required ID repeats | Both raw rows and run identity | Neither row overrides the other |
| Required list is empty | Profile selection | Original policy file |
| Optional result skipped | Membership in the required set | Complete run remains eligible |

A skip does not establish a wake failure. If a historical run shows a blank display, identify that separate build before describing its symptom. Never transplant an observation between reports.

## 3. Prove the bug before editing the gate

1. Add one regression in `test_release_gate.py`. Feed the complete saved report and required set to the public gate. Assert that the candidate stays blocked.
2. Keep `release_gate.py` at its original revision. Run `python3 lab.py verify`. A nonzero exit is expected at this point. Record the new assertion failure and the passing original tests.
3. If the failure is an import error, a changed fixture or an unrelated assertion, resolve that problem first. If the regression already passes, inspect the base and the test inputs. Do not weaken the assertion.
4. Check that the new test actually called the gate with the recorded rows. The verifier compares the full results on the base and the candidate.

## 4. Change the smallest decision boundary

Inspect the status predicate and required-ID cardinality checks. Change only the release rule needed to implement the policy. Preserve the Boolean interface, missing-result behavior and optional-test handling. A build-specific exception is unacceptable.

Run `python3 lab.py verify` again. This uses a private working copy for checks and records a local commit on success. Then rerun unit tests and `python3 verify.py`. Compare the fixture SHA-256, the two decisions and the policy totals.

| Test condition | Review requirement |
| --- | --- |
| Recorded report unchanged | Block and identify PM-010 |
| Complete required run | Ready |
| Any required skip, failure or unknown value | Block |
| Missing status or absent required row | Block |
| Duplicate required row | Block |
| Complete required set with optional skip | Ready |

For a detailed checklist see [review criteria](references/review.md). If a separate analytics task is running, let it use the immutable decision history. Do not modify its input or fold generated reports into the patch.

## 5. Hand off for human review

Inspect `git diff main...HEAD -- release_gate.py test_release_gate.py`. Compare the full list of changed paths with the allowed pair. Use [the review template](references/pull-request.md) to explain the symptom, root cause, regression, unchanged evidence and open lab action.

When explicitly asked to prepare a live PR, run `python3 lab.py packet`. Check the run branch against `lab.py status` immediately before writing. Verify the remote main versions and the destination. Publish only the two verified files if authorized, using remote main as the parent. Never upload the local history, lab records or workbench.

- If the branch already has an open PR, compare its two files and reuse it only on an exact match. After any timeout, check before retrying.
- Use `Refs #1` and leave review open. Verify the returned URL, base, head and file list before `python3 lab.py link PR_URL BRANCH`. Report remote checks as passed, failed, pending or unavailable based on evidence.
- If publication is unavailable, return the local commit, patch location and next owner. Never present an older PR as the current result.

## 6. Keep the two decisions separate

| Owner | Decision | Evidence needed |
| --- | --- | --- |
| Reviewer | Is the dashboard correction acceptable? | Regression, controls, two-file diff |
| GPU Lab 04 | Did the device wake successfully? | A new run on the same build |
| Release engineer | Is the driver eligible? | All required IDs passed exactly once in the new report |

Stop at the handoff. Never merge, approve, close the issue, write lab evidence or release the driver.
