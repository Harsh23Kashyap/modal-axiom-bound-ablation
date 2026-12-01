# Data and licenses

| Item | Source | License | In this package |
|---|---|---|---|
| Paper: Synthesizing Axiomatizations using Logic Learning (OOPSLA 2022) | https://doi.org/10.1145/3563348 | CC BY 4.0 | No. The PDF stays private; the site quotes numbers from Table 2 with a citation. |
| Artifact: Zenodo 10.5281/zenodo.7072506, v0.0.1 (sha256 cb2a7b12a01ac71144f6088745ffd83c8765a475978988f0ed7ffe5608bc7fd3) | https://doi.org/10.5281/zenodo.7072506 | CC BY 4.0 on the record metadata; no LICENSE file in the code tree | No. The code is kept outside the package in a shared cache and is never copied into public files. |
| Upstream code repository | https://github.com/zhengyao-lin/fol-synthesis/tree/oopsla22 | no LICENSE file found | No. Not cloned. |
| PySMT fork, commit 051efe1c | https://github.com/rod-lin/pysmt/tree/strings | Apache-2.0 | Pinned in environment/uv.lock only. |
| z3-solver 4.10.2.0 | https://pypi.org/project/z3-solver/ | MIT | Pinned in environment/uv.lock only. |
| lark-parser 0.9.0 | https://pypi.org/project/lark-parser/ | MIT | Pinned in environment/uv.lock only. |
| Modal logic definitions (17 logics, Table 2) | defined inside the artifact | as the artifact | Logic names and our per-logic outcomes only. |
| Our results (results/) | produced by this study | MIT with our code | Yes. |

The result pickles in results/runs/ hold objects produced by the authors' synthesizer on our machine. They contain formulas and flags, not the authors' source code.
