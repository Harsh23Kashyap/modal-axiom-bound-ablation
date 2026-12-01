# Sources

All checked or downloaded 2026-12-01.

| Source | URL | Version or commit | License | Used for |
|---|---|---|---|---|
| School faculty page | https://siebelschool.illinois.edu/about/people/faculty/madhu | live page | page terms | title, department, email, office |
| Personal home page | https://madhu.cs.illinois.edu/ | live page | page terms | research areas, a note for students |
| OpenAlex author and works records | https://api.openalex.org/authors?search=Madhusudan%20Parthasarathy | live API | CC0 | listing recent papers, author affiliations |
| Synthesizing DSLs for Few-Shot Learning (candidate 1) | https://arxiv.org/abs/2508.16063 | arXiv v2, PDF sha256 4afdb6a55682d22b71081a8af085f3bf6116c51cd43ae65aacc8eb01ceb738bc | arXiv license per record | gate check; Data Availability Statement says no artifact |
| Synthesizing Axiomatizations using Logic Learning (chosen) | https://doi.org/10.1145/3563348 | PACMPL 6 OOPSLA2 Art. 185, PDF sha256 f9d57e6748ca4ba76507bbb450d9b8c32ea1b2a0e6a311f223a00f2e3af8c830 | CC BY 4.0 | the paper reproduced |
| Artifact (Zenodo) | https://doi.org/10.5281/zenodo.7072506 | v0.0.1, axiom-synthesis-ae.tar.gz md5 16d867de07434dd45eaa8ffce67f792e, sha256 cb2a7b12a01ac71144f6088745ffd83c8765a475978988f0ed7ffe5608bc7fd3 | CC BY 4.0 (record metadata) | Python source for Experiment 1; stored under the shared cache at datasets/axiom-synthesis-zenodo-7072506 |
| Upstream code repository | https://github.com/zhengyao-lin/fol-synthesis/tree/oopsla22 | branch head 12cb5918fd9fabef7959819949f7279c61ee1bed | no LICENSE file found | cited by the paper; not cloned |
| PySMT fork (dependency) | https://github.com/rod-lin/pysmt/tree/strings | branch head 051efe1c29eac8da7c3e6d49d05c26a30adb420a | Apache License 2.0 | dependency named in requirements.txt |
| z3-solver (dependency) | https://pypi.org/project/z3-solver/ | 4.10.2.0 pinned by the artifact | MIT | SMT solver for every component |
