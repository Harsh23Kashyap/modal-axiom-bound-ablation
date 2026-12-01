"""Clean rerun of protocol arms into results/rerun-clean/<arm>/, written independently of the producer scripts.

Same locked venv (environment/.venv), bytecode writing off (-B, PYTHONDONTWRITEBYTECODE=1), no new environment.
Arm parameters are copied from PROTOCOL.md (Methods, Arms). Arms given on the command line run in parallel.

  cd toolkit && python3 -m prt heavy -- python3 <pkg>/validate/rerun_clean.py control treatment
"""
import json
import os
import subprocess
import sys
import time

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(PKG))
SRC = os.path.join(ROOT, "cache/datasets/axiom-synthesis-zenodo-7072506/src/opt/synthesis")
PY = os.path.join(PKG, "environment/.venv/bin/python")
OUT = os.path.join(PKG, "results/rerun-clean")
LOGICS = ["SYMMETRIC", "EUCLIDEAN", "FUNCTIONAL", "SHIFT-REFLEXIVE", "DENSE", "CONVERGENT",
          "K45", "KB5", "D4", "D5", "D45", "DB", "M4", "M5"]
ARMS = {"control": (4, 0), "treatment": (2, 0), "secondary-bound3": (3, 0),
        "rerun-control": (4, 1), "rerun-treatment": (2, 1)}
CAP_S = 3600


def main(arms):
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1"}
    procs = {}
    for arm in arms:
        bound, seed = ARMS[arm]
        d = os.path.join(OUT, arm)
        os.makedirs(d)  # refuses to reuse a directory
        cmd = [PY, "-B", "-m", "evaluations.modal", "synthesize", *LOGICS, "--save", os.path.join(d, "results.pickle"),
               "-j", str(len(LOGICS)), "--model-size-bound", str(bound), "--completeness-timeout", "300000",
               "--seed", str(seed)]
        log = open(os.path.join(d, "run.log"), "x")
        procs[arm] = (subprocess.Popen(cmd, cwd=SRC, env=env, stdout=log, stderr=subprocess.STDOUT), time.time(), cmd)
    for arm, (p, t0, cmd) in procs.items():
        try:
            rc = p.wait(timeout=max(1, CAP_S - (time.time() - t0)))
            timed_out = False
        except subprocess.TimeoutExpired:
            p.kill()
            rc, timed_out = None, True
        rec = {"arm": arm, "cmd": cmd, "returncode": rc, "timed_out": timed_out, "seconds": round(time.time() - t0, 1)}
        with open(os.path.join(OUT, arm, "status.json"), "x") as f:
            json.dump(rec, f, indent=1)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
