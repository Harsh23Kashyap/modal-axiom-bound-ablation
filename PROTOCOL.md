# Protocol: frame-bound ablation of modal axiom synthesis

## Status at registration

UNRUN; locally frozen. Registered 2026-12-01 at quick depth. Before the seal, only the 3-logic development slice was run, at the paper's bound 4 (results/exposure-ledger.md). No run at bound 2 or 3 exists, and no cohort logic has been run.

## Question

In the released LAS modal synthesizer (Krogmeier, Lin, Murali and Madhusudan, OOPSLA 2022, https://doi.org/10.1145/3563348), does the automatic completeness result depend on the counterexample frame bound of 4 worlds?

## Hypothesis

Lowering the frame bound from 4 to 2 reduces the number of the 14 cohort logics whose final axiom set is proven complete by the automatic check. Mechanism: independence checking during synthesis and the dependent-axiom pruning pass both search frames of at most `--model-size-bound` worlds, so with 2 worlds some independent axioms cannot be separated from the others and are pruned or never proposed, leaving fewer final axioms.

## Data

No external data. The 17 first-order frame classes are written into the released evaluations/modal.py (paper Table 1). Code: Zenodo 10.5281/zenodo.7072506 v0.0.1, tarball sha256 cb2a7b12a01ac71144f6088745ffd83c8765a475978988f0ed7ffe5608bc7fd3, run unmodified from the shared cache.

## Evaluation cohort

Rule fixed now: all 17 logics in the paper's Table 2 minus the development slice. The development slice is REFLEXIVE (M), SERIAL (D) and TRANSITIVE (4), chosen before any run as the three single-property logics used for the baseline. The cohort is the remaining 14: SYMMETRIC, EUCLIDEAN, FUNCTIONAL, SHIFT-REFLEXIVE, DENSE, CONVERGENT, K45, KB5, D4, D5, D45, DB, M4, M5 (scripts/cohort.py, COHORT). This is every logic left; no smaller cohort can reach the significance floor below if the paper's 11 automatically proven cohort logics are the only ones that can be lost.

## Methods

- One arm is one run of `python -m evaluations.modal synthesize <14 logics> -j 14 --model-size-bound B --completeness-timeout 300000 --seed S`, launched by scripts/run_extension.py through `prt heavy`. The runner checks the seal and refuses to overwrite an existing run directory.
- Arms (scripts/cohort.py, ARMS): control B=4 S=0; treatment B=2 S=0; secondary B=3 S=0; rerun-control B=4 S=1; rerun-treatment B=2 S=1.
- Per logic, record `complete` (the automatic completeness check passed within 300 s) and the number of final GOOD axioms after pruning. scripts/analyze.py reads the result pickles and writes results/analysis.json.

## Control

The paper's own setting, bound 4, run in the same environment, same code, same seed and same timeout as the treatment. It is the strongest equally informed control: the only difference between arms is the bound.

## Primary endpoint

Number of cohort logics (out of 14) that are complete at bound 4 and not complete at bound 2 ("lost"), against the number complete at bound 2 and not at bound 4 ("gained"). The paper's Table 2 predicts 11/14 complete at bound 4 (all cohort logics except (5), (C) and (M5)). Numerical target for support: at least 6 lost and 0 gained.

## Analysis plan

- Independent unit: one logic. 14 units, paired across arms. No clustering adjustment: combination logics share component properties, so units are not fully independent, and the result is stated for this fixed catalogue only, not for modal logics in general.
- Method: exact two-sided sign test on discordant pairs (lost against gained), scripts/cohort.py `sign_test_two_sided`.
- Minimum detectable effect and sample size: with all discordant pairs in one direction, 6 pairs give p = 0.031 and 5 give p = 0.0625 (calculation recorded before the seal). So the floor is 6 discordant logics; 14 units leave room for up to 11 lost.
- Discordant-pair floor: 6.
- Equivalence margin for a tie: 0 discordant logics.
- Mechanism check: every lost logic has fewer final GOOD axioms at bound 2 than at bound 4.
- Seeds: 0 for the primary comparison; seed 1 for the rerun arms.
- Verdict rule (scripts/cohort.py `decide`): contradicted if gained > lost; tie if 0 discordant; supported if lost >= 6, gained = 0 and the mechanism check holds; otherwise inconclusive (1 to 5 lost, or the mechanism check fails).

## Secondary measures

- Bound 3 arm: number of cohort logics complete, to see whether any loss appears between 2 and 4.
- Per-logic final axiom sets at each bound, reported as text, with no equivalence claim unless checked.
- Count of PRUNED and COUNTEREXAMPLE candidates per logic and arm.
- Wall-clock per arm, as context only.

## Costs

Estimate, not measured: about 5 to 6 minutes per arm with 14 parallel jobs (3 logics may each hit the 300 s completeness timeout), so about 30 minutes for 5 arms, all on CPU through `prt heavy`. No GPU, no paid service.

## Rerun tolerance

The rerun arms (seed 1) must give the same `complete` value as seed 0 for every cohort logic in the same bound. If any logic differs, the primary verdict is reported with that logic named, and a seed-dependent logic counts as discordant only if it is lost under both seeds.

## Failure handling

- A run that exits nonzero, times out (1 hour cap) or yields a pickle missing cohort logics is kept with its receipt and log. The fix goes in AMENDMENT-1.md and a new run directory; the failed directory is not deleted.
- If the control arm gives fewer than 11 complete cohort logics, that is a baseline discrepancy: it is reported before the treatment comparison is interpreted, and the primary comparison still uses the control as run here.
- If the bound 2 run cannot synthesize at all (for example the counterexample generator cannot find a frame and the loop stalls), the logic counts as not complete and the cause is recorded.

## Validation scope

What this can show: whether bound 4 is needed for the automatic completeness count on this 14-logic catalogue with this code, z3 4.10.2 and a 300 s timeout. What it cannot show: behavior on other logics, other solvers, larger formula heights, or whether a not-complete verdict means the axioms are truly incomplete (the completeness check is one-sided). Hand-checking axiom equivalence is outside scope.

## Unrun

Everything below is unrun at registration:

- `cd toolkit && python3 -m prt heavy -- python3 ./scripts/run_extension.py control`
- the same command with `treatment`, `secondary-bound3`, `rerun-control`, `rerun-treatment`
- `cd projects/study-062 && environment/.venv/bin/python scripts/analyze.py`
- Ideas 2 and 3 in IDEAS.md (seed stability at scale, completeness timeout sensitivity).
