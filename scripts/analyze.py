"""Summarize sealed runs and apply the preregistered decision rule. Run with the package environment:

  environment/.venv/bin/python scripts/analyze.py
"""
import json
import os
import pickle
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cohort  # noqa: E402


def load_arm(arm):
    sys.path.insert(0, cohort.SRC)
    from synthesis import modal  # noqa: F401  (needed to unpickle results)
    with open(os.path.join(cohort.run_dir(arm), "results.pickle"), "rb") as f:
        results = pickle.load(f)
    summary = {}
    for r in results:
        n_good = sum(1 for a in r.synthesized_axioms if a.result.name == "GOOD")
        summary[r.theory_name] = (bool(r.complete), n_good)
    return summary


def main():
    out = os.path.join(cohort.PKG, "results/analysis.json")
    if os.path.exists(out):
        sys.exit(f"refusing to overwrite {out}")
    arms = {a: load_arm(a) for a in cohort.ARMS if os.path.exists(os.path.join(cohort.run_dir(a), "results.pickle"))}
    report = {"arms": arms}
    if "control" in arms and "treatment" in arms:
        report["primary"] = cohort.decide(arms["control"], arms["treatment"])
    for a, b in (("control", "rerun-control"), ("treatment", "rerun-treatment")):
        if a in arms and b in arms:
            report[f"rerun_{a}_differs"] = [l for l in cohort.COHORT if arms[a][l][0] != arms[b][l][0]]
    with open(out, "x") as f:
        json.dump(report, f, indent=1)
    print(json.dumps(report.get("primary", {}), indent=1))


if __name__ == "__main__":
    main()
