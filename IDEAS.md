# Ideas

## Candidates

1. Frame-bound ablation. Rerun the 14 held-out logics with the counterexample frame bound at 2 and 3 instead of 4 and count which keep an automatically proven complete axiomatization. Mechanism: bounded entailment in independence and pruning. Cost: about 3 runs of 14 logics, minutes each.
2. Seed stability. Rerun the 14 logics at bound 4 with seeds 1 and 2 and count how many final axiom sets and completeness verdicts change. Mechanism: z3 search order. Cost: same as candidate 1.
3. Completeness timeout sensitivity. Rerun (5), (C) and (M5) with a 1200 s completeness timeout to see whether the 3 timeouts become proofs. Mechanism: the Formula 4 to Formula 5 reduction may just be slow, not inapplicable. The paper argues the convergence case cannot succeed (page 19), so this mostly tests the other 2. Cost: up to 1 hour.

## Novelty check

Not searched (quick depth). The closest paper I already met in the reading is the source paper itself: its Section 5.3.3 compares the learner against enumeration without counterexamples, which is the far end of the same axis as candidate 1 (no frames instead of smaller frames). It reports no run with a frame bound other than 4.

## Chosen hypothesis

Candidate 1, at bound 2 against the paper's bound 4, with bound 3 as a secondary arm.

Hypothesis: lowering the frame bound from 4 to 2 reduces the number of the 14 held-out logics whose final axiom set is proven complete by the automatic check, because bounded entailment with 2-world frames cannot separate some independent axioms, so they are pruned as dependent or never proposed.

Outcomes that can be told apart:

- Supported: at least 6 of the 14 logics are complete at bound 4 and not complete at bound 2, with no logic going the other way (exact sign test, two-sided p = 0.031), and each such logic has fewer final GOOD axioms at bound 2 than at bound 4 (mechanism check).
- Tie: 0 discordant logics. Bound 2 suffices on this catalogue.
- Inconclusive: 1 to 5 discordant logics, or discordant logics without the axiom-count drop. Reported as counts, with no claim either way.
- Contradicted: more logics complete at bound 2 than at bound 4.
