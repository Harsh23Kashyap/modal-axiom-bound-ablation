"""Run one arm of the frame-bound ablation on the 14-logic cohort. Refuses to start without an intact seal
and refuses to overwrite an existing run directory.

  cd toolkit && python3 -m prt heavy -- python3 <pkg>/scripts/run_extension.py <arm>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cohort  # noqa: E402

sys.path.insert(0, os.path.join(cohort.ROOT, "toolkit"))
from prt import integrity  # noqa: E402


def preflight(arm, pkg=cohort.PKG):
    if arm not in cohort.ARMS:
        return [f"unknown arm {arm}; choose from {sorted(cohort.ARMS)}"]
    if not os.path.exists(os.path.join(pkg, "results/freeze.json")):
        return ["no seal: results/freeze.json is missing"]
    problems = integrity.check_seal(pkg)
    if os.path.exists(cohort.run_dir(arm)):
        problems.append(f"refusing to overwrite {cohort.run_dir(arm)}")
    return problems


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: run_extension.py <arm>")
    arm = argv[0]
    problems = preflight(arm)
    if problems:
        sys.exit("refusing to run: " + "; ".join(problems))
    bound, seed = cohort.ARMS[arm]
    out = cohort.run_dir(arm)
    os.makedirs(out)
    pickle_path = os.path.join(out, "results.pickle")
    progress = os.path.join(out, "progress.jsonl")
    integrity.append_progress(progress, {"event": "start", "arm": arm, "bound": bound, "seed": seed})
    cmd = [cohort.PY, "-m", "evaluations.modal", "synthesize", *cohort.COHORT, "--save", pickle_path,
           "-j", str(len(cohort.COHORT)), "--model-size-bound", str(bound),
           "--completeness-timeout", str(cohort.COMPLETENESS_TIMEOUT_MS), "--seed", str(seed)]
    rec = integrity.run_with_receipt(cmd, os.path.join(out, "synthesize.receipt.json.gz"), cwd=cohort.SRC,
                                     timeout=3600)
    integrity.append_progress(progress, {"event": "end", "returncode": rec["returncode"],
                                         "timed_out": rec["timed_out"], "seconds": rec["seconds"]})
    print(json.dumps({"arm": arm, "returncode": rec["returncode"], "seconds": rec["seconds"]}))


if __name__ == "__main__":
    main(sys.argv[1:])
