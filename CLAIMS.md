# Claims

Every sentence and number for the site or the email. Machine copy: claims.json.

## C1

At model size bound 2, 7 of 14 cohort logics were proven complete automatically; at the paper's bound 4, 10 of 14 were.

- Label: measured, fresh reproduced
- Evidence: results/analysis-amend1.json#/primary/complete_treatment, results/analysis-amend1.json#/primary/complete_control, results/ablation-validation.json#/recomputed, results/rerun.json
- Display values: 2, 7, 14, 4, 10

## C2

Four logics were lost at bound 2 (K45, KB5, M4, M5) and one was gained (D4); the exact two-sided sign test gives p = 0.375, so the result is inconclusive.

- Label: measured, fresh reproduced
- Evidence: results/analysis-amend1.json#/primary/lost, results/analysis-amend1.json#/primary/gained, results/analysis-amend1.json#/primary/p_two_sided, results/ablation-validation.json#/recomputed
- Display values: 4, 1, 0.375, 2

## C3

The sealed target was at least 6 lost and 0 gained; 5 discordant logics fall below the precision floor of 6.

- Label: protocol
- Evidence: PROTOCOL.md
- Display values: 6, 0, 5

## C4

The mechanism check fails: KB5 is lost at bound 2 but keeps 2 GOOD axioms at both bounds.

- Label: measured, fresh reproduced
- Evidence: results/analysis-amend1.json#/primary/mechanism_check, results/analysis-amend1.json#/arms/control/KB5, results/analysis-amend1.json#/arms/treatment/KB5
- Display values: 2

## C5

At bound 3, 10 of 14 logics were complete: K45 lost and D4 gained against the control.

- Label: measured, fresh reproduced
- Evidence: results/analysis-amend1.json#/complete_bound3, results/rerun-pass2.json
- Display values: 3, 10, 14

## C6

The paper's Table 2 predicts 11 of these 14 logics complete at bound 4; our control gives 10 of 14, with M5 complete and D4 and D45 not, which we read as a difference in setup (300 s timeout, heavily loaded shared machine).

- Label: measured against paper, difference in setup
- Evidence: PROTOCOL.md, results/analysis-amend1.json#/arms/control
- Display values: 2, 11, 14, 4, 10, 300, 5, 45

## C7

Seed 1 changes complete for 2 of 14 logics at bound 4 (EUCLIDEAN, D45) and 3 of 14 at bound 2 (DENSE, D4, D5).

- Label: measured, clean rerun did not match (bound 2 seed 1 arm not rerun)
- Evidence: results/analysis-amend1.json#/rerun_control_differs, results/analysis-amend1.json#/rerun_treatment_differs, results/rerun-disposition.json
- Display values: 1, 2, 14, 4, 45, 3, 5

## C8

K45, KB5, M4 and M5 are lost under both seeds; dropping D4 as seed-dependent gives 4 lost, 0 gained, p = 0.125, still inconclusive.

- Label: measured, clean rerun did not match (bound 2 seed 1 arm not rerun)
- Evidence: results/analysis-amend1.json#/arms, results/rerun-disposition.json
- Display values: 45, 5, 4, 0, 0.125

## C9

The bound 2, seed 1 arm hit the 3600 s cap with D4 unfinished, so D4 counts as not complete there.

- Label: measured
- Evidence: results/analysis-amend1.json#/missing_logics, AMENDMENT-1.md
- Display values: 2, 1, 3600, 4

## C10

An independent validator passed 32 of 32 checks and rejected 6 of 6 planted corruptions.

- Label: validation
- Evidence: results/ablation-validation.json#/checks, results/ablation-validation.json#/corruption_tests
- Display values: 32, 6

## C11

A clean rerun of 4 of 5 arms matched exactly: 0 of 56 logic records differ in complete or GOOD count.

- Label: clean rerun
- Evidence: results/rerun.json, results/rerun-pass2.json, results/rerun-disposition.json
- Display values: 4, 5, 0, 56

## C12

Host load average was between 38 and 200 during the runs; whether it caused any timeout was not measured.

- Label: context, not verified as a cause
- Evidence: CONTINUATION.md
- Display values: 38, 200
