"""Release decision for a GPU driver validation run."""

import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def load_run():
    build = json.loads((DATA / "build-8421.json").read_text())
    policy = json.loads((DATA / "policy.json").read_text())
    return build, policy


def ready_to_release(results, required):
    """Evaluate required tests only. Missing or duplicate results block release."""
    if not required:
        return False
    for test_id in required:
        matches = [row for row in results if row.get("id") == test_id]
        if len(matches) != 1:
            return False
        status = matches[0].get("status")
        passed = status == "PASS"
        if not passed:
            return False
    return True


if __name__ == "__main__":
    build, policy = load_run()
    rows = build["results"]
    decision = ready_to_release(rows, policy["required"])
    print("Driver build", build["build"])
    for row in rows:
        print(f"{row['id']}  {row['status']:4s}  {row['name']}")
    print("Ready to release" if decision else "Release blocked")
