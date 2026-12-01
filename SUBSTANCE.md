# Substance

## What an expert learns

On 14 held-out modal logics, lowering the model size bound from 4 to 2 cut automatic completeness proofs from 10 to 7, but with 4 lost and 1 gained (p = 0.375) and seed-dependent flips on 5 logic records, the effect is not separable from run-to-run noise at this sample size.

## Strongest objection

Every arm ran on a shared machine with load average between 38 and 200 on 14 cores and a 300 s completeness timeout, so a "not complete" verdict may reflect a proof attempt that ran short of CPU time rather than the bound; the control itself differs from the paper on 3 of 14 logics, which points the same way.

## Auditor verdict

Accept. All 12 claims in claims.json trace to a results file or the sealed protocol, and the numbers on the site match them (spot checks: 7 and 10 of 14 complete, 4 lost and 1 gained, p = 0.375, KB5 kept 2 GOOD axioms at both bounds, bound 3 at 10 of 14). The primary result is inconclusive and the site and email say so. Two limits stay attached: the clean rerun of the bound 2, seed 1 arm was not run, so C7 and C8 carry "clean rerun did not match", and the shared machine load (C12) was not tested as a cause.
