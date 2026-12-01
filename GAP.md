# Gap analysis

Paper: Krogmeier, Lin, Murali and Madhusudan, "Synthesizing Axiomatizations using Logic Learning", OOPSLA 2022 (https://doi.org/10.1145/3563348). Quick depth: no literature search beyond the paper and its artifact.

## Demonstrated

- Given a first-order description of a class of Kripke frames, the LAS learner (Algorithm 1, page 11) synthesizes modal axioms that are sound, nontrivial and independent in order of discovery.
- On the 17 frame classes of Table 1 (9 single properties, 8 combinations), with formula height up to 3 over one proposition and counterexample frames bounded at 4 worlds, the paper reports complete axiomatizations for 17/17 and automatic completeness proofs for 14/17 (Table 2, page 17). The 3 others, (5), (C) and (M5), time out in the completeness check and were checked by hand.
- Assumptions: the class catalogue comes from textbook correspondence theory; the frame bound (4), the height schedule (1, 2, 3) and the 300 s completeness timeout are fixed and not ablated.

## Reproducible here

- The released Zenodo code runs on this laptop (macOS arm64) with the paper's z3 pin. A development slice of 3 logics, (M), (D) and (4), ran at paper defaults in 30 s wall clock and matched Table 2 within the stated tolerance (BASELINE_FIDELITY.md).
- The other 14 logics have not been run yet; they are the held-out evaluation cohort.
- Not reproducible here at quick depth: the enumeration baselines (3-hour and 24-hour budgets) and the Kleene algebra experiment, which needs a Linux x86-64 Vampire binary.

## Weakness

- Two components rely on a bounded frame search with bound 4: the independence query merged into synthesis, and the post-pass that prunes axioms entailed by the others (evaluations/modal.py, `check_modal_entailment(..., model_size_bound=...)`). Bounded entailment is an under-approximation of non-entailment: if the only frame separating an axiom from the others needs more worlds than the bound, the axiom looks dependent. The code says so: "this may have false positives (i.e. independent axioms might be pruned)" (modal.py line 365).
- The paper does not report how the result depends on the bound. Whether 4 is needed, or whether a smaller bound gives the same 14/17, is not known from the paper.
- The 14/17 completeness count is measured with one seed (0) and one timeout.

## Prior work

- The paper itself fixes the bound at 4 and reports no ablation of it. Section 5.3.3 compares against enumeration, which removes counterexamples entirely, not against a smaller bound.
- Not searched (quick depth) for later work that ablates the frame bound. The closest work I met in the reading is the paper's own enumeration comparison in Section 5.3.3.

## Outcomes

- Useful: a smaller bound (2 worlds) loses automatic completeness on some cohort logics, and those logics show more pruned or missing axioms than at bound 4. That locates where the bound matters.
- Tie: the same logics are proven complete at bound 2 and at bound 4 (0 discordant logics). That says bound 4 is not binding on this catalogue, which is also worth knowing.
- Failure: the control arm (bound 4) does not reproduce Table 2 on the cohort, or runs cannot finish within the time cap, so no comparison is possible.
