"""Independent validator for the frame-bound ablation. Reads the raw result pickles without importing the
synthesizer or any package script: every class in the pickle is decoded into a generic record.

Metric definitions (paper, Section 5.3 and the released evaluations/modal.py): a logic is "complete" when the
Result.complete flag is set; its final axioms are the synthesized formulas whose result type is GOOD.
Endpoint (PROTOCOL.md): lost = complete at bound 4 and not at bound 2 (seed 0), gained = the reverse;
exact two-sided sign test on lost vs gained; verdict rule as written in PROTOCOL.md Analysis plan.

  python3 validate/validate_ablation.py   (writes results/ablation-validation.json)
"""
import copy
import gzip
import hashlib
import json
import math
import os
import pickle
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(PKG, "results/runs")
CLAIMED = "results/analysis-amend1.json"
OUT = os.path.join(PKG, "results/ablation-validation.json")
# Copied from PROTOCOL.md, not imported.
DEV = {"REFLEXIVE", "SERIAL", "TRANSITIVE"}
COHORT = ["SYMMETRIC", "EUCLIDEAN", "FUNCTIONAL", "SHIFT-REFLEXIVE", "DENSE", "CONVERGENT",
          "K45", "KB5", "D4", "D5", "D45", "DB", "M4", "M5"]
ARMS = {"control": (4, 0), "treatment": (2, 0), "secondary-bound3": (3, 0),
        "rerun-control": (4, 1), "rerun-treatment": (2, 1)}
EXPECTED_MISSING = {"rerun-treatment": ["D4"]}  # AMENDMENT-1.md: arm hit the 3600 s cap during D4


class Rec:
    def __init__(self, *args, **kw):
        self._args = args

    def __setstate__(self, state):
        if isinstance(state, tuple) and len(state) == 2:
            state = {**(state[0] or {}), **(state[1] or {})}
        self.__dict__.update(state if isinstance(state, dict) else {"_state": state})


class StubUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module in ("builtins", "collections", "copyreg", "_codecs"):
            return super().find_class(module, name)
        return type(name, (Rec,), {"__module__": "stub." + module, "__new__": lambda cls, *a, **k: object.__new__(cls)})


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def result_name(sf):
    r = sf.__dict__.get("result")
    if hasattr(r, "_name_"):
        return r._name_
    names = {1: "GOOD", 2: "DEPENDENT", 3: "COUNTEREXAMPLE", 4: "UNSOUND", 5: "PRUNED"}
    return names[r._args[0]]


def load_arm(arm):
    bound, seed = ARMS[arm]
    d = os.path.join(RUNS, f"{arm}-bound{bound}-seed{seed}")
    with open(os.path.join(d, "results.pickle"), "rb") as f:
        results = StubUnpickler(f).load()
    receipt = json.loads(gzip.open(os.path.join(d, "synthesize.receipt.json.gz")).read())
    recs = []
    for r in results:
        counts = {}
        for sf in r.synthesized_axioms:
            n = result_name(sf)
            counts[n] = counts.get(n, 0) + 1
        recs.append({"logic": r.theory_name, "complete": bool(r.complete), "n_good": counts.get("GOOD", 0),
                     "counts": counts})
    return d, recs, receipt


def sign_test(a, b):
    n = a + b
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(a, b) + 1)) / 2 ** n)


def table(recs):
    return {r["logic"]: r for r in recs}


def endpoint(ctrl, trt):
    c, t = table(ctrl), table(trt)
    get = lambda m, l: m.get(l, {"complete": False, "n_good": 0})  # missing logic counts as not complete
    lost = [l for l in COHORT if get(c, l)["complete"] and not get(t, l)["complete"]]
    gained = [l for l in COHORT if get(t, l)["complete"] and not get(c, l)["complete"]]
    mech = all(get(t, l)["n_good"] < get(c, l)["n_good"] for l in lost)
    if len(gained) > len(lost):
        v = "contradicted"
    elif not lost and not gained:
        v = "tie"
    elif len(lost) >= 6 and not gained and mech:
        v = "supported"
    else:
        v = "inconclusive"
    return {"lost": sorted(lost), "gained": sorted(gained), "p_two_sided": sign_test(len(lost), len(gained)),
            "mechanism_check": mech, "verdict": v,
            "complete_control": sum(get(c, l)["complete"] for l in COHORT),
            "complete_treatment": sum(get(t, l)["complete"] for l in COHORT)}


def differs(a, b):
    ta, tb = table(a), table(b)
    return sorted(l for l in COHORT if ta.get(l, {}).get("complete", False) != tb.get(l, {}).get("complete", False))


def run_checks(raw, receipts, claimed):
    checks = []
    add = lambda name, ok, detail="": checks.append({"name": name, "ok": bool(ok), "detail": detail})
    add("cohort split: 14 cohort + 3 dev = 17 Table 2 logics, disjoint", len(set(COHORT)) == 14 and not DEV & set(COHORT))
    for arm, recs in raw.items():
        names = [r["logic"] for r in recs]
        missing = sorted(set(COHORT) - set(names))
        add(f"{arm}: no duplicate logics", len(names) == len(set(names)), str(len(names)))
        add(f"{arm}: logic set is the cohort", set(names) <= set(COHORT) and missing == EXPECTED_MISSING.get(arm, []),
            f"missing {missing}")
        cmd = receipts[arm]["cmd"]
        b, s = ARMS[arm]
        ok = (cmd[cmd.index("--model-size-bound") + 1] == str(b) and cmd[cmd.index("--seed") + 1] == str(s)
              and cmd[cmd.index("--completeness-timeout") + 1] == "300000" and cmd[4:4 + 14] == COHORT)
        add(f"{arm}: receipt bound/seed/timeout/logics match PROTOCOL", ok)
        for r in recs:
            if r["counts"].get("GOOD", 0) != r["n_good"] or sum(r["counts"].values()) < r["n_good"]:
                add(f"{arm}/{r['logic']}: count identity", False)
        cl = claimed["arms"].get(arm, {})
        mism = [l for l in COHORT if (l in table(recs)) != (l in cl) or
                (l in cl and [table(recs)[l]["complete"], table(recs)[l]["n_good"]] != list(cl[l]))]
        add(f"{arm}: per-logic (complete, n_good) equal to claimed", not mism, f"mismatch {mism}")
        det = claimed.get("detail", {}).get(arm, {})
        cm = [l for l in table(recs) if det.get(l, {}).get("result_counts") != table(recs)[l]["counts"]]
        add(f"{arm}: per-logic result-type counts equal to claimed", not cm, f"mismatch {cm}")
    ep = endpoint(raw["control"], raw["treatment"])
    cp = dict(claimed["primary"])
    same = all((sorted(cp[k]) if isinstance(cp[k], list) else cp[k]) == ep[k] for k in ep if k != "p_two_sided")
    same = same and abs(cp["p_two_sided"] - ep["p_two_sided"]) < 1e-12
    add("primary endpoint recomputed equals claimed", same, json.dumps(ep))
    b3 = sum(table(raw["secondary-bound3"]).get(l, {}).get("complete", False) for l in COHORT)
    add("bound 3 complete count equals claimed", b3 == claimed["complete_bound3"], str(b3))
    add("rerun-control differences equal claimed",
        differs(raw["control"], raw["rerun-control"]) == sorted(claimed["rerun_control_differs"]))
    add("rerun-treatment differences equal claimed",
        differs(raw["treatment"], raw["rerun-treatment"]) == sorted(claimed["rerun_treatment_differs"]))
    return checks, ep


def corruptions(raw, receipts, claimed):
    tests = []

    def attempt(name, mutate):
        r2, c2 = copy.deepcopy(raw), copy.deepcopy(claimed)
        mutate(r2, c2)
        checks, _ = run_checks(r2, receipts, c2)
        tests.append({"name": name, "rejected": not all(c["ok"] for c in checks),
                      "failed_checks": [c["name"] for c in checks if not c["ok"]]})

    def reorder(r, c):  # swap logic labels of two control records with different outcomes
        t = table(r["control"])
        t["K45"]["logic"], t["CONVERGENT"]["logic"] = "CONVERGENT", "K45"
    attempt("reorder: swap K45 and CONVERGENT labels in control raw records", reorder)

    def score(r, c):
        table(r["treatment"])["M4"]["n_good"] += 1
    attempt("score change: treatment M4 GOOD count +1 (raw)", score)

    def score_claim(r, c):
        c["primary"]["p_two_sided"] = 0.03125
    attempt("score change: claimed p value set to 0.03125", score_claim)

    def member(r, c):
        r["control"] = [x for x in r["control"] if x["logic"] != "SYMMETRIC"]
    attempt("membership change: drop SYMMETRIC from control", member)

    def member_claim(r, c):
        c["primary"]["gained"] = []
    attempt("membership change: empty claimed gained list", member_claim)

    def flip(r, c):
        table(r["treatment"])["D4"]["complete"] = False
    attempt("label flip: treatment D4 complete -> false", flip)
    return tests


def main():
    raw, receipts, inputs = {}, {}, {}
    for arm in ARMS:
        d, recs, rec = load_arm(arm)
        raw[arm], receipts[arm] = recs, rec
        inputs[os.path.relpath(os.path.join(d, "results.pickle"), PKG)] = sha256(os.path.join(d, "results.pickle"))
    inputs[CLAIMED] = sha256(os.path.join(PKG, CLAIMED))
    claimed = json.load(open(os.path.join(PKG, CLAIMED)))
    checks, ep = run_checks(raw, receipts, claimed)
    # hashes stable across the validation (inputs not changed while reading)
    rehash = all(sha256(os.path.join(PKG, p)) == h for p, h in inputs.items())
    checks.append({"name": "input sha256 unchanged during validation", "ok": rehash, "detail": ""})
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(PKG)), "toolkit"))
    from prt import integrity
    seal = integrity.check_seal(PKG)
    checks.append({"name": "protocol seal intact (results/freeze.json)", "ok": not seal, "detail": "; ".join(seal)})
    tests = corruptions(raw, receipts, claimed)
    out = {"validator": "validate/validate_ablation.py", "inputs": inputs,
           "passed": all(c["ok"] for c in checks) and all(t["rejected"] for t in tests),
           "checks": checks, "corruption_tests": tests,
           "recomputed": {"primary_endpoint": {"lost": len(ep["lost"]), "gained": len(ep["gained"])}, **ep}}
    with open(OUT, "x") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"passed": out["passed"], "failed": [c["name"] for c in checks if not c["ok"]],
                      "not_rejected": [t["name"] for t in tests if not t["rejected"]]}, indent=1))


if __name__ == "__main__":
    main()
