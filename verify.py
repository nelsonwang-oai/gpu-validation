"""Exercise release policy GPU-REL-10 with the same saved build and in-memory controls."""
from hashlib import sha256
from release_gate import DATA, load_run, ready_to_release


def verify():
    build, policy = load_run()
    observed = build["results"]
    required = policy["required"]
    green = [dict(row, status="PASS") for row in observed]
    print("Build", build["build"], "·", policy["id"])
    print("SHA-256", sha256((DATA / "build-8421.json").read_bytes()).hexdigest())
    print("Recorded decision:", "Ready to release" if ready_to_release(observed, required) else "Release blocked")
    cases = [
        ("Recorded run stays blocked", observed, False),
        ("Complete run can ship", green, True),
        ("Optional skip does not block", green + [{"id": "OPT", "status": "SKIP"}], True),
        ("Missing test blocks", green[1:], False),
        ("Duplicate test blocks", green + green[:1], False),
    ]
    for status in ("UNKNOWN", "SKIP", "FAIL", None):
        for index, test in enumerate(green):
            sample = green.copy()
            sample[index] = dict(test, status=status)
            cases.append((f"{test['id']} with {status} blocks", sample, False))
    errors = [name for name, results, expected in cases if ready_to_release(results, required) is not expected]
    print(f"{len(cases) - len(errors)} of {len(cases)} policy cases passed")
    if errors:
        raise SystemExit("First discrepancy: " + errors[0])


if __name__ == "__main__":
    verify()
