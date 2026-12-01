"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os
import re

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")

# Arm names in results/analysis-amend1.json, with the bound and seed each one ran at (PROTOCOL.md, receipts).
RUNS = [
    ("control", 4, 0),
    ("secondary-bound3", 3, 0),
    ("treatment", 2, 0),
    ("rerun-control", 4, 1),
    ("rerun-treatment", 2, 1),
]
COHORT = ["SYMMETRIC", "EUCLIDEAN", "FUNCTIONAL", "SHIFT-REFLEXIVE", "DENSE", "CONVERGENT",
          "K45", "KB5", "D4", "D5", "D45", "DB", "M4", "M5"]
SHORT = {"EUCLIDEAN": "5", "CONVERGENT": "C"}


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def paper_not_complete():
    """The three cohort logics the paper's Table 2 leaves without an automatic proof, read from PROTOCOL.md."""
    text = open(os.path.join(PKG, "PROTOCOL.md")).read()
    m = re.search(r"all cohort logics except \(([^)]+)\), \(([^)]+)\) and \(([^)]+)\)", text)
    assert m, "paper prediction sentence not found in PROTOCOL.md"
    by_short = {SHORT.get(name, name): name for name in COHORT}
    return sorted(by_short[s] for s in m.groups())


def build():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    analysis = json.load(open(os.path.join(PKG, "results", "analysis-amend1.json")))
    missing = analysis["missing_logics"]
    runs = []
    for arm, bound, seed in RUNS:
        logics = {}
        for logic in COHORT:
            rec = analysis["detail"][arm].get(logic)
            if rec is None:
                assert logic in missing[arm], f"{arm} lacks {logic} without a missing record"
                logics[logic] = {"complete": False, "good_axioms": [], "unfinished": True}
            else:
                logics[logic] = {"complete": rec["complete"], "good_axioms": rec["good_axioms"], "unfinished": False}
        runs.append({"id": arm, "bound": bound, "seed": seed, "logics": logics})
    not_complete = paper_not_complete()
    data = {
        "schema": 1,
        "package_version": "1.0.0",
        "claims": [{k: c[k] for k in ("id", "text", "label", "display_values")} for c in claims],
        "cohort": COHORT,
        "runs": runs,
        "paper_complete_bound4": {logic: logic not in not_complete for logic in COHORT},
        "primary": analysis["primary"],
    }
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    return data


def main():
    data = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
