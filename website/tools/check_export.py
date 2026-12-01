"""Check a comparison exported from the logic bench against the shipped data.json. Exit 0 only if every field matches.

Usage: python3 website/tools/check_export.py <export.json> [data.json]
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    export = json.load(open(sys.argv[1]))
    data_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "dist", "data.json")
    data = json.load(open(data_path))
    problems = []
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data.json does not match its own data_sha256")
    for key in ("schema", "package_version", "data_sha256"):
        if export.get(key) != data.get(key):
            problems.append(f"{key} does not match data.json")
    known = {c["id"] for c in data["claims"]}
    if not export.get("claim_ids") or not set(export["claim_ids"]) <= known:
        problems.append("claim_ids missing or not in data.json")
    logic = export.get("logic")
    if logic not in data["cohort"]:
        problems.append(f"logic {logic!r} is not a cohort logic")
    runs = {r["id"]: r for r in data["runs"]}
    sides = export.get("runs", [])
    if len(sides) != 2 or sides[0].get("id") == sides[1].get("id"):
        problems.append("export must compare two different runs")
    for side in sides:
        run = runs.get(side.get("id"))
        if run is None:
            problems.append(f"run {side.get('id')!r} not in data.json")
            continue
        rec = run["logics"].get(logic, {})
        for key, want in (("bound", run["bound"]), ("seed", run["seed"]), ("complete", rec.get("complete")),
                          ("good_axioms", rec.get("good_axioms")), ("unfinished", rec.get("unfinished"))):
            if side.get(key) != want:
                problems.append(f"{side.get('id')}: {key} differs from data.json")
    if not problems and logic in data["cohort"] and len(sides) == 2:
        a, b = sides[0]["complete"], sides[1]["complete"]
        want = "same" if a == b else ("lost" if a else "gained")
        if export.get("change") != want:
            problems.append(f"change is {export.get('change')!r}, data.json gives {want!r}")
    if export.get("paper_complete_bound4") != data["paper_complete_bound4"].get(logic):
        problems.append("paper_complete_bound4 differs from data.json")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
