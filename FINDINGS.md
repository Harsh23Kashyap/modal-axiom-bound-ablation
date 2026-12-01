# Findings

Paper: Synthesizing Axiomatizations using Logic Learning (OOPSLA 2022). Code: Zenodo 10.5281/zenodo.7072506, run without Docker on CPython 3.10, z3-solver 4.10.2.0.

Question: does the synthesizer still prove its axioms complete automatically when the model size bound drops from 4 (the paper's setting) to 2?

## Primary result

The result is inconclusive. At bound 2, 7 of 14 cohort logics were proven complete automatically. At bound 4, the control, 10 of 14 were. Four logics were complete at bound 4 and not at bound 2 (K45, KB5, M4, M5), and one went the other way (D4). The exact two-sided sign test on these 5 discordant logics gives p = 0.375. The sealed target for support was at least 6 lost and 0 gained, and the precision floor was 6 discordant logics, so 5 falls below it.

The sealed mechanism check also fails. The hypothesis was that the smaller bound drops axioms. KB5 is lost at bound 2 but keeps 2 GOOD axioms at both bounds, so for KB5 the loss is in the completeness proof, not in the axiom set.

Bound 3 (secondary arm, seed 0): 10 of 14 complete. Against the control, K45 is lost and D4 is gained.

## Control against the paper

The paper's Table 2 predicts 11 of these 14 logics complete at bound 4 (all except 5, C and M5). Our control gives 10 of 14 and disagrees on 3 logics: M5 is complete here, and D4 and D45 are not. EUCLIDEAN (5) and CONVERGENT (C) are not complete, as in the paper. We read this as a difference in setup, not as an error in the paper. Our runs used a 300 s completeness timeout on a shared machine with a load average between 38 and 200 on 14 cores, and we did not test whether load caused any timeout.

## Seed check

The same two arms were run again with seed 1. Seed 1 changes `complete` for 2 of 14 logics at bound 4 (EUCLIDEAN and D45 become complete, so 12 of 14) and for 3 of 14 at bound 2 (DENSE, D4, D5). K45, KB5, M4 and M5 are lost under both seeds. D4 is gained only under seed 0. If D4 is dropped as seed-dependent, the count is 4 lost and 0 gained, p = 0.125, still inconclusive. The bound 2, seed 1 arm hit the runner's 3600 s cap with D4 unfinished, so D4 counts as not complete in that arm.

## Validation and clean rerun

An independent validator recomputed every count above from the 5 result files and passed 32 of 32 checks. It also rejected 6 of 6 planted corruptions. A clean rerun repeated 4 of the 5 arms (control, treatment, bound 3 and bound 4 with seed 1). All 4 match the original exactly: 0 of 56 logic records differ in `complete` and 0 of 56 differ in GOOD count.

The clean rerun did not cover the bound 2, seed 1 arm. For the results that depend on that arm, the clean rerun did not match, because it did not run that arm: the seed 1 bound 2 differences (DENSE, D4, D5), the claim that K45, KB5, M4 and M5 are lost under both seeds, and the D4-dropped figure (p = 0.125).

## What failed

- The sealed analysis script could not read any result file, because the pickled classes are stored under `__main__`. Amendment 1 added a loader fix and left the counts and the decision rule unchanged. The failing log is kept.
- The bound 2, seed 1 arm hit the 3600 s cap.
- The rerun tolerance check failed: seed 1 changes `complete` for 5 logic records across the two bounds.

## Limits

- 14 logics, one solver version, one timeout (300 s), two seeds. With this many units, only a near one-sided effect could pass the floor.
- The completeness check only works in one direction. "Not complete" means the proof did not finish, not that the axioms are incomplete.
- Heavy host load during every run. Some timeouts may come from CPU contention and not from the bound. This was not measured.
- The baseline dev slice was 3 logics (REFLEXIVE, SERIAL, TRANSITIVE), all 3 of 3 complete at paper defaults.
- Novelty was not searched at quick depth.

## Unrun

- Clean rerun of the bound 2, seed 1 arm (up to 1 hour): `cd <workspace>/toolkit && python3 -m prt heavy -- python3 ./validate/rerun_clean.py rerun-treatment`, then `environment/.venv/bin/python -B validate/compare_rerun.py rerun-pass3.json` from the package directory.
- A run on an idle machine, or with a longer completeness timeout, to separate load from bound. Not designed or sealed.
