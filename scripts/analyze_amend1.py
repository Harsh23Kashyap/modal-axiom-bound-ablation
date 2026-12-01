"""AMENDMENT-1 analysis. Same summary and decision rule as the sealed scripts/analyze.py, with one change:
the released synthesizer runs as `python -m evaluations.modal`, so its pickles place the result classes in the module
`__main__` or `__mp_main__` (worker processes). This loader resolves both to `evaluations.modal`.
Writes results/analysis-amend1.json and refuses to overwrite it.

  environment/.venv/bin/python scripts/analyze_amend1.py
"""
import json
import os
import pickle
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cohort  # noqa: E402


class _Unpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module in ("__main__", "__mp_main__"):
            from evaluations import modal as eval_modal
            return getattr(eval_modal, name)
        return super().find_class(module, name)


def load_arm(arm):
    if cohort.SRC not in sys.path:
        sys.path.insert(0, cohort.SRC)
    with open(os.path.join(cohort.run_dir(arm), "results.pickle"), "rb") as f:
        results = _Unpickler(f).load()
    summary, detail = {}, {}
    for r in results:
        names = [a.result.name for a in r.synthesized_axioms]
        summary[r.theory_name] = (bool(r.complete), names.count("GOOD"))
        detail[r.theory_name] = {
            "complete": bool(r.complete),
            "good_axioms": [str(a.formula) for a in r.synthesized_axioms if a.result.name == "GOOD"],
            "result_counts": {n: names.count(n) for n in sorted(set(names))},
        }
    return summary, detail


def main():
    out = os.path.join(cohort.PKG, "results/analysis-amend1.json")
    if os.path.exists(out):
        sys.exit(f"refusing to overwrite {out}")
    arms, details = {}, {}
    for a in cohort.ARMS:
        if os.path.exists(os.path.join(cohort.run_dir(a), "results.pickle")):
            arms[a], details[a] = load_arm(a)
    missing = {a: [l for l in cohort.COHORT if l not in arms[a]] for a in arms}
    report = {"arms": arms, "missing_logics": missing, "detail": details}
    if "control" in arms and "treatment" in arms and not missing["control"] and not missing["treatment"]:
        report["primary"] = cohort.decide(arms["control"], arms["treatment"])
    if "secondary-bound3" in arms:
        report["complete_bound3"] = sum(v[0] for v in arms["secondary-bound3"].values())
    for a, b in (("control", "rerun-control"), ("treatment", "rerun-treatment")):
        if a in arms and b in arms:
            report[f"rerun_{a}_differs"] = [l for l in cohort.COHORT
                                           if arms[a].get(l, (None,))[0] != arms[b].get(l, (None,))[0]]
    with open(out, "x") as f:
        json.dump(report, f, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k not in ("arms", "detail")}, indent=1))


if __name__ == "__main__":
    main()
