# GPU validation

A release dashboard can show green even when a required GPU test never ran. [BUG-1042](https://github.com/nelsonwang-oai/gpu-validation/issues/1) tracks the decision for driver build 8421.

| Recorded results | Decision required by GPU-REL-10 |
| --- | --- |
| 9 passed, 0 failed, 1 skipped | Release blocked until Sleep and resume passes |

## Replay the lab report

Run these commands from the repository root with Python 3.9 or later. The sample run requires no physical GPU or additional packages.

```sh
python3 release_gate.py
python3 -m unittest -v
python3 verify.py
```

The original branch reproduces the incorrect decision. Verification is expected to fail there. On the corrected branch, the dashboard checks should pass while the driver stays blocked.

## Engineering context

- [Repository instructions](AGENTS.md) identify the evidence to preserve and the decisions reserved for humans.
- [Release-check skill](.agents/skills/gpu-release-check/SKILL.md) describes the repeatable workflow from reproduction to review.
- [GPU-REL-10](docs/GPU-REL-10.md) defines the policy for required and optional tests. The engineering team maintains the source in Google Drive.
