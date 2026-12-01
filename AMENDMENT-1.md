# Amendment 1: analysis loader

Date: 2026-12-01, written after the control arm finished and before the sealed analysis was run on all arms.

## What failed

The sealed scripts/analyze.py imports `synthesis.modal` and then calls `pickle.load` on each arm's results.pickle. The released synthesizer runs as `python -m evaluations.modal`, so the `Result` and `SynthesizedFormula` dataclasses in its pickles are recorded under the module `__main__` (and `__mp_main__` for objects built in worker processes). Loading the control pickle with that import fails with `AttributeError: Can't get attribute 'Result' on <module '__main__'>`. The sealed analysis cannot read any arm.

## Correction

New file scripts/analyze_amend1.py. It keeps the sealed per-logic summary (`complete`, count of GOOD axioms) and calls the sealed `cohort.decide` and `cohort.sign_test_two_sided` unchanged. The only change is a custom unpickler that resolves `__main__` and `__mp_main__` to `evaluations.modal`. It also records, per arm and logic, the GOOD axiom texts and the count of each candidate result type (secondary measures in PROTOCOL.md). Output goes to a new file, results/analysis-amend1.json; results/analysis.json is not written by the amended script.

## What is unchanged

PROTOCOL.md, cohort, arms, seeds, bounds, timeout, endpoint, decision rule and every sealed file. The five run directories under results/runs/ were produced by the sealed runner and are not rerun. The failing sealed analyze.py run is kept with its output in results/runs/analyze-sealed.log.

## Timed-out arm (no new run)

The rerun-treatment arm (bound 2, seed 1) reached the runner's 3600 s cap with D4 still in synthesis. Its directory is kept as is (13 of 14 logics in the pickle, progress.jsonl records `timed_out: true`). PROTOCOL.md Failure handling already fixes how this counts: D4 is not complete in that arm. No rerun was made. Four orphaned worker processes from that arm were stopped after the cap.
