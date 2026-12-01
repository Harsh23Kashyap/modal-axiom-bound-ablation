# Paper selection

Checked: 2026-12-01. Quick depth (Harsh, 1 Dec): at most 2 candidates, take the first that passes the gate. He said predictable verification does not fit Harsh, so both candidates come from his learning-logics and synthesis line. Neither paper was named or offered by the professor.

## Candidate 1: Synthesizing DSLs for Few-Shot Learning

- Venue and year: Proc. ACM Program. Lang. (OOPSLA 2025), DOI https://doi.org/10.1145/3763073
- Authors: Paul Krogmeier (UIUC), P. Madhusudan (UIUC), last author. Affiliations from OpenAlex and the arXiv metadata.
- Open access: https://arxiv.org/abs/2508.16063 (v2), source bundle read.
- Code and data: none. The paper's Data Availability Statement reads "This paper has no accompanying artifact."
- Feasibility gate: authorship pass; access pass; artifact FAIL (no code); data FAIL (no data); compute fit not applicable; scale not applicable. The paper is decidability proofs over tree automata with no experiment to reproduce. Its conclusion says "Future work should explore practical implementations of DSL synthesis."
- Result: fails the gate. No substance scores given.

## Candidate 2: Synthesizing Axiomatizations using Logic Learning

- Venue and year: Proc. ACM Program. Lang. 6, OOPSLA2, Article 185, October 2022, 29 pages. DOI https://doi.org/10.1145/3563348
- Authors: Paul Krogmeier, Zhengyao Lin, Adithya Murali (equal contribution), P. Madhusudan (last author). All four list the Department of Computer Science, University of Illinois Urbana-Champaign, in the paper's author block.
- Open access: the ACM PDF is open access under CC BY 4.0 (stated on page 1). Saved at private/paper/axioms-oopsla22.pdf.
- Code: Zenodo record 7072506 (https://doi.org/10.5281/zenodo.7072506), version 0.0.1, license CC BY 4.0 in the record metadata. It is a Docker image tarball. I did not use Docker. I unpacked the image layers and kept only the Python source (synthesis/, evaluations/, requirements.txt). The paper also cites https://github.com/zhengyao-lin/fol-synthesis/tree/oopsla22 (branch head 12cb5918). That branch has no LICENSE file at the root: LICENSE, LICENSE.md, LICENSE.txt and COPYING all return 404. So the code's only license is the Zenodo CC BY 4.0 grant, and the code stays in private/ and the shared cache until a later stage decides otherwise.
- Dependencies for the modal experiment (requirements.txt): z3-solver==4.10.2.0, lark-parser==0.9.0, and PySMT from a fork (git+https://github.com/rod-lin/pysmt@strings, branch head 051efe1c, Apache License 2.0 per its LICENSE). All three install with pip, and none needs a compiler. The bundled Vampire binary is a Linux x86-64 executable. Only the Kleene-algebra experiments (Section 6.3) use it, and this package does not run those.
- Data: none needed. The 17 modal-logic classes are first-order formulas written into evaluations/modal.py (paper Table 1).
- Feasibility gate:
  - authorship: pass (professor is last author, UIUC)
  - access: pass (open-access PDF)
  - artifact: pass (Python code, CC BY 4.0 through Zenodo)
  - data: pass (no external data)
  - compute fit: pass. Per Table 2, synthesis took 9.9 to 55.2 s per logic on a 4-core i7-8550U laptop. The artifact README reports about 10 minutes for all 17 logics with 17 parallel jobs on a 20-core desktop, most of it in completeness checks capped by a 300 s timeout (default --completeness-timeout 300000 ms). This laptop has 14 cores, so the full Experiment 1 should finish in well under 30 minutes. That is an estimate, not yet measured here.
  - scale: pass. The full 17-logic run is small enough to run as published, so nothing needs to be scaled down.
  - measurement: the reproduced quantity is a count: how many of 17 logics get a complete axiomatization, how many of those 17 the automatic completeness check proves (paper: 14/17), and whether each synthesized axiom set matches Table 2. No wall-clock claims.
  - risk: z3-solver 4.10.2.0 may have no wheel for macOS arm64. If it does not, the environment stage must pick the nearest available wheel and record the version change as a deviation.
- Substance scores:
  - scientific value: 22/30. A CEGIS-style learner that rediscovers textbook correspondence-theory axioms is a clear, checkable claim.
  - centrality: 21/25. It is one of the papers his home page cites for learning logics (OOPSLA'22), and it sits in the learning-plus-synthesis area his reply pointed Harsh toward.
  - headroom: 13/20. The completeness check is heuristic and fails on 3/17. The counterexample frame bound (4 worlds) and the formula height (3) are fixed choices that were not ablated. The 17/17 result is also measured only on classes from the literature.
  - scale invariance: 14/15. It runs at full published scale, so no scaling down.
  - application and fit: 8/10. It runs as pip-installed Python with z3, uses counts as the metric, and needs no GPU.
  - total: 78/100

## Chosen paper

Chosen paper: Synthesizing Axiomatizations using Logic Learning (Krogmeier, Lin, Murali, Madhusudan, OOPSLA 2022). It is the first of the two candidates to pass the feasibility gate, because candidate 1 has no artifact. The reproduced result is Section 5.3.2, Table 2 and Figure 3: complete axiomatizations for 17/17 modal logic classes, with 14/17 proven complete automatically. No further candidates were examined.

## Notes
- Out of scope for this package: Experiments 2 and 4 (enumeration baselines with 3-hour and 24-hour budgets) and Experiment 3 (Kleene algebra, needs the Linux Vampire binary).
