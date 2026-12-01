"""Development-slice baseline: run the released modal synthesizer on 3 logics at the paper's defaults.

Usage (through the heavy lock):
  cd toolkit && python3 -m prt heavy -- python3 <pkg>/scripts/run_baseline.py
"""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(PKG))
sys.path.insert(0, os.path.join(ROOT, "toolkit"))
from prt import integrity  # noqa: E402

SRC = os.path.join(ROOT, "cache/datasets/axiom-synthesis-zenodo-7072506/src/opt/synthesis")
PY = os.path.join(PKG, "environment/.venv/bin/python")
DEV_SLICE = ("REFLEXIVE", "SERIAL", "TRANSITIVE")
OUT = os.path.join(PKG, "results/baseline")


def main():
    pickle_path = os.path.join(OUT, "dev-slice-bound4-seed0.pickle")
    if os.path.exists(pickle_path):
        sys.exit(f"refusing to overwrite {pickle_path}")
    cmd = [PY, "-m", "evaluations.modal", "synthesize", *DEV_SLICE,
           "--save", pickle_path, "-j", "3", "--model-size-bound", "4",
           "--completeness-timeout", "300000", "--seed", "0"]
    rec = integrity.run_with_receipt(cmd, os.path.join(OUT, "dev-slice-bound4-seed0.receipt.json.gz"),
                                     cwd=SRC, timeout=1800)
    show = integrity.run_with_receipt([PY, "-m", "evaluations.modal", "show", pickle_path],
                                      os.path.join(OUT, "dev-slice-bound4-seed0.show.receipt.json.gz"),
                                      cwd=SRC, timeout=300)
    print(json.dumps({"synthesize_rc": rec["returncode"], "seconds": rec["seconds"],
                      "show_rc": show["returncode"]}))
    print(rec["stdout"][-3000:])
    print(show["stdout"][-4000:])


if __name__ == "__main__":
    main()
