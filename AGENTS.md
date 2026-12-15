# GPU validation engineering

For a dashboard release decision, start with the linked GitHub issue and the [gpu-release-check skill](.agents/skills/gpu-release-check/SKILL.md).

## What counts as evidence

- Read GPU-REL-10 through Google Drive when available. Its [versioned copy](docs/GPU-REL-10.md) is available offline. Cite the version you used. Flag conflicting rules before changing the gate.
- Preserve the recorded lab output and required test list. Only the lab can supply a missing hardware result.
- Keep the patch scoped to dashboard code and tests. Give a reviewer the before and after decisions, the failing regression and passing checks.

## Handoff

Link the pull request to its issue. If the issue already has an open PR, compare with it and avoid duplicates. Leave approval, merge and driver release to their owners.
