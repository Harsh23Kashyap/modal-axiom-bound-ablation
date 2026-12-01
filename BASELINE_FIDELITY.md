# Baseline fidelity

Written on 2026-12-01 before the baseline ran. The Verdict section is filled after the run.

## Reported

Krogmeier, Lin, Murali and Madhusudan, "Synthesizing Axiomatizations using Logic Learning", OOPSLA 2022, Section 5.3.2, Table 2 (page 17). For the three development-slice logics the paper reports:

- (M) Reflexive: one final axiom, completeness check proves complete (CM column is a time, not "timeout").
- (D) Serial: one final axiom ("diamond true" in the paper's notation), completeness proved.
- (4) Transitive: one final axiom, completeness proved.

Across all 17 logics the paper reports 17/17 complete axiomatizations and 14/17 proven complete by the automatic check. The authors released no result pickles or logs in the Zenodo record (10.5281/zenodo.7072506); I searched the unpacked source tree for `*.pickle` and `eval_results` and found none. So this baseline is a fresh run of the released code on a development slice, not a replay of released outputs.

## Ours

- Code: the released Zenodo source (v0.0.1), run in place from the shared cache, unmodified.
- Environment: macOS arm64, CPython 3.10.20, z3-solver 4.10.2.0 (the paper's pin, macOS arm64 wheel), lark-parser 0.9.0, PySMT fork at commit 051efe1c. One addition the paper's requirements do not list: setuptools 69.5.1, because z3 4.10.2 imports `pkg_resources`, which recent Python environments no longer ship.
- Settings: paper defaults: `--model-size-bound 4`, `--completeness-timeout 300000`, `--seed 0`.
- Slice: 3 of 17 logics (REFLEXIVE, SERIAL, TRANSITIVE), chosen before running as the three single-property logics whose Table 2 learner time is lowest or near lowest. The other 14 logics are held out as the evaluation cohort and are not run before the seal.
- Hardware: a 14-core laptop, not the paper's 4-core i7-8550U. Timings are recorded but not compared.

## Tolerance

Stated before running. The baseline is within tolerance if, for each of the 3 logics:

1. the completeness check returns complete (3/3 required), and
2. exactly one axiom ends with result GOOD after pruning, and
3. that axiom is the paper's Table 2 axiom or a syntactic variant of it (same formula up to renaming, commutation or double negation).

Any miss on 1 or 2 is a discrepancy that must be explained before the seal. A different but equivalent axiom on 3 is recorded and accepted. Wall-clock time has no tolerance because it is not compared.

## Verdict

Filled after the run on 2026-12-01. Evidence label: actual local execution. Command: `cd toolkit && python3 -m prt heavy -- python3 <pkg>/scripts/run_baseline.py`, exit 0, 29.9 s wall clock. Outputs: results/baseline/dev-slice-bound4-seed0.pickle, two gzip receipts beside it, and run_baseline.log.

| Logic | Completeness check | Final GOOD axioms | Our axiom | Paper axiom (Table 2) |
|---|---|---|---|---|
| (M) Reflexive | passed | 1 | p -> diamond p | not a or diamond a |
| (D) Serial | passed | 1 | diamond true | diamond true |
| (4) Transitive | passed | 1 | diamond diamond p -> diamond p | box a -> box box a |

- Criterion 1: 3/3 complete. Pass.
- Criterion 2: exactly 1 final axiom for each of the 3. Pass. For (M), the learner also found "diamond true" as GOOD and the post-pass pruned it as entailed by "p -> diamond p", which is correct (reflexive frames are serial).
- Criterion 3: (M) and (D) match the paper's axiom up to rewriting an implication as a disjunction. (4) is the dual of the paper's axiom (substitute not p and take the contrapositive), so it is equivalent but not a syntactic variant under my stated rule. Recorded and accepted under the rule for different but equivalent axioms. This is plausibly a solver search-order difference on a different z3 build or CPU, not checked further.

Verdict: within tolerance on 3/3 development-slice logics. The pipeline reproduces the paper's bound 4 behavior on this slice. Learner times (4.9 s, 9.2 s, 9.3 s against the paper's 9.9 s, 26.9 s, 22.7 s) are context only.
