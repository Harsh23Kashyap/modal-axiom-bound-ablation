"""Fixed cohort, arms and decision rule for the frame-bound ablation (sealed with PROTOCOL.md)."""
import os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(PKG))
SRC = os.path.join(ROOT, "cache/datasets/axiom-synthesis-zenodo-7072506/src/opt/synthesis")
PY = os.path.join(PKG, "environment/.venv/bin/python")
RUNS = os.path.join(PKG, "results/runs")

DEV_SLICE = ("REFLEXIVE", "SERIAL", "TRANSITIVE")
COHORT = ("SYMMETRIC", "EUCLIDEAN", "FUNCTIONAL", "SHIFT-REFLEXIVE", "DENSE", "CONVERGENT",
          "K45", "KB5", "D4", "D5", "D45", "DB", "M4", "M5")
ARMS = {
    "control": (4, 0),
    "treatment": (2, 0),
    "secondary-bound3": (3, 0),
    "rerun-control": (4, 1),
    "rerun-treatment": (2, 1),
}
COMPLETENESS_TIMEOUT_MS = 300_000
SUPPORT_MIN_DISCORDANT = 6


def run_dir(arm):
    bound, seed = ARMS[arm]
    return os.path.join(RUNS, f"{arm}-bound{bound}-seed{seed}")


def sign_test_two_sided(n_pos, n_neg):
    """Exact two-sided sign test on discordant pairs."""
    from math import comb
    n = n_pos + n_neg
    if n == 0:
        return 1.0
    k = min(n_pos, n_neg)
    tail = sum(comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def decide(control, treatment):
    """control, treatment: {logic: (complete: bool, n_good: int)} over COHORT. Returns the preregistered verdict."""
    lost = [l for l in COHORT if control[l][0] and not treatment[l][0]]
    gained = [l for l in COHORT if treatment[l][0] and not control[l][0]]
    mechanism = all(treatment[l][1] < control[l][1] for l in lost)
    p = sign_test_two_sided(len(lost), len(gained))
    if len(gained) > len(lost):
        verdict = "contradicted"
    elif not lost and not gained:
        verdict = "tie"
    elif len(lost) >= SUPPORT_MIN_DISCORDANT and not gained and mechanism:
        verdict = "supported"
    else:
        verdict = "inconclusive"
    return {"lost": lost, "gained": gained, "p_two_sided": p, "mechanism_check": mechanism, "verdict": verdict,
            "complete_control": sum(control[l][0] for l in COHORT),
            "complete_treatment": sum(treatment[l][0] for l in COHORT)}
