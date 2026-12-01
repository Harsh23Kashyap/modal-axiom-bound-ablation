"""Compare results/rerun-clean/<arm>/ against the original arm under results/runs/ by the PROTOCOL.md
Rerun tolerance rule: identical `complete` for every cohort logic. GOOD-axiom counts are reported, not gated.

  python3 validate/compare_rerun.py [out]   (writes results/rerun.json, or results/<out> for a later pass)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_ablation import ARMS, COHORT, PKG, StubUnpickler, result_name  # noqa: E402

CLEAN = os.path.join(PKG, "results/rerun-clean")


def per_logic(path):
    with open(path, "rb") as f:
        res = StubUnpickler(f).load()
    return {r.theory_name: (bool(r.complete), sum(result_name(s) == "GOOD" for s in r.synthesized_axioms)) for r in res}


def main(out_name="rerun.json"):
    done, unrun, diffs, secondary, commands = [], [], [], [], []
    for arm, (b, s) in ARMS.items():
        st = os.path.join(CLEAN, arm, "status.json")
        if not os.path.exists(st):
            unrun.append(arm)
            continue
        status = json.load(open(st))
        commands.append(" ".join(status["cmd"]))
        new = per_logic(os.path.join(CLEAN, arm, "results.pickle"))
        old = per_logic(os.path.join(PKG, f"results/runs/{arm}-bound{b}-seed{s}/results.pickle"))
        done.append({"arm": arm, "returncode": status["returncode"], "timed_out": status["timed_out"],
                     "seconds": status["seconds"]})
        for l in COHORT:
            o, n = old.get(l, (False, None)), new.get(l, (False, None))
            if o[0] != n[0]:
                diffs.append({"arm": arm, "logic": l, "field": "complete", "original": o[0], "rerun": n[0]})
            if o[1] != n[1]:
                secondary.append({"arm": arm, "logic": l, "field": "n_good", "original": o[1], "rerun": n[1]})
    out = {"label": "clean rerun",
           "environment": "same locked venv environment/.venv (CPython 3.10.20, uv.lock), no rebuild; python -B and "
                          "PYTHONDONTWRITEBYTECODE=1, PYTHONNOUSERSITE=1; new directory results/rerun-clean/; "
                          "arms run in parallel inside one prt heavy slot under host load average about 300 on 14 cores",
           "commands": ["cd toolkit && python3 -m prt heavy -- python3 <pkg>/validate/rerun_clean.py "
                        + " ".join(d["arm"] for d in done)] + commands,
           "arms_rerun": done, "arms_unrun": unrun,
           "compared": ["<arm>/<logic>.complete for the 14 cohort logics"],
           "excluded_fields": ["timings", "axiom texts", "stopwatch"],
           "tolerances": {"complete": "exact (PROTOCOL.md Rerun tolerance)"},
           "matched": not diffs and not unrun and all(d["returncode"] == 0 for d in done),
           "differences": diffs, "secondary_differences_n_good": secondary}
    with open(os.path.join(PKG, "results", out_name), "x") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in ("matched", "arms_unrun", "differences")}, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:2])
