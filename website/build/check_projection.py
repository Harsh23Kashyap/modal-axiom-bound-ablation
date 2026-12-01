"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import project_data  # noqa: E402

DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    shipped = json.load(open(DIST))
    fresh = project_data.build()
    problems = [f"field {k} differs from a fresh projection" for k in sorted(set(shipped) | set(fresh)) if shipped.get(k) != fresh.get(k)]
    claims = {c["id"]: c for c in json.load(open(os.path.join(project_data.PKG, "claims.json")))["claims"]}
    for c in shipped.get("claims", []):
        src = claims.get(c["id"])
        if not src or src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    primary = shipped["primary"]
    by_id = {r["id"]: r for r in shipped["runs"]}
    ctrl, trt = by_id["control"]["logics"], by_id["treatment"]["logics"]
    lost = sorted(k for k in ctrl if ctrl[k]["complete"] and not trt[k]["complete"])
    gained = sorted(k for k in ctrl if trt[k]["complete"] and not ctrl[k]["complete"])
    if lost != sorted(primary["lost"]) or gained != sorted(primary["gained"]):
        problems.append("per-logic runs do not reproduce the primary lost and gained lists")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
