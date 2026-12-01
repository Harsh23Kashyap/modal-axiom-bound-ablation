# Model size bound ablation for axiom synthesis

An independent study of Synthesizing Axiomatizations using Logic Learning (Paul Krogmeier, Zhengyao Lin, Adithya Murali and P. Madhusudan, OOPSLA 2022). The paper's synthesizer learns axioms for modal logics and then tries to prove them complete automatically. Its released code is Zenodo record 10.5281/zenodo.7072506.

## Question

Does the synthesizer still prove its axioms complete automatically when the model size bound drops from 4 (the paper's setting) to 2?

## Finding

The result is inconclusive. On 14 held-out modal logics, 7 of 14 were proven complete at bound 2. The control at bound 4 gave 10 of 14. Four logics were lost at bound 2 (K45, KB5, M4, M5) and one was gained (D4). The exact two-sided sign test on these 5 discordant logics gives p = 0.375. The sealed target was at least 6 lost and 0 gained, so it was missed. The sealed mechanism check also fails: KB5 is lost at bound 2 but keeps 2 GOOD axioms at both bounds.

The paper's Table 2 implies 11 of these 14 logics complete at bound 4. Our control gives 10 of 14 (M5 complete here; D4 and D45 not). We read this as a difference in setup: a 300 s completeness timeout on a shared machine with load average between 38 and 200 on 14 cores. We did not test whether load caused any timeout.

A second seed changes `complete` for 2 of 14 logics at bound 4 and 3 of 14 at bound 2. The clean rerun repeated 4 of 5 arms and matched them exactly (0 of 56 logic records differ). It did not cover the bound 2, seed 1 arm, so the seed 1 bound 2 results are labelled "clean rerun did not match".

## What was reproduced, extended and built

- Reproduced: the paper's synthesis and completeness check on a 3-logic dev slice (REFLEXIVE, SERIAL, TRANSITIVE), 3 of 3 complete at paper defaults, and the bound 4 control on 14 held-out logics.
- Extended and measured: bound 2 and bound 3 arms, plus a seed 1 repeat of bounds 4 and 2, under a protocol sealed before any arm ran (PROTOCOL.md, AMENDMENT-1.md).
- Application: a static site with a logic bench. Pick a logic, see its 5-run evidence table, compare two runs, step through the result and export the comparison with provenance.

## Layout

- `environment/`: pyproject.toml and uv.lock (CPython 3.10, z3-solver 4.10.2.0, lark-parser 0.9.0, PySMT fork at 051efe1c).
- `scripts/`: cohort rule, run driver, sealed analysis and the amended analysis.
- `tests/`: unit tests for the protocol code.
- `validate/`: independent validator, clean rerun driver and rerun comparison.
- `results/`: run directories with receipts, analysis output, validation and rerun records.
- `website/`: the site source, data projection and checks.

## How to run

The authors' code is not in this repository (it has no license file). Get it from Zenodo as described in `environment/README.md`.

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -B -m pytest tests -q          # 5 tests
python3 -B website/build/check_projection.py                # site data against validated results
```

The 5 arms are long runs (about 5 to 60 minutes each); commands are in PROTOCOL.md. The validator is `validate/validate_ablation.py` and the clean rerun is `validate/rerun_clean.py <arm>` followed by `validate/compare_rerun.py <out>`. Both refuse to overwrite earlier output.

Site: `cd website && npm ci && npm run build && npm run check && npm run preview`. Set `SITE_BASE` to the path the host serves the site under.

## Evidence labels

- measured, fresh reproduced: computed from our runs and matched by the clean rerun.
- measured, clean rerun did not match: computed from our runs; the clean rerun did not cover the arm.
- measured against paper, difference in setup: our number differs from the paper's.
- protocol, validation, clean rerun, context: what the sealed plan said, what the validator checked, what the rerun matched, and observations not tested as causes.

## Limits

- 14 logics, one solver version, one 300 s timeout, two seeds.
- "Not complete" means the proof did not finish, not that the axioms are incomplete.
- Heavy host load during every run, not measured as a cause.
- Novelty was not searched in depth.

## Licenses and credits

Our code is MIT (LICENSE). Third-party credits are in THIRD_PARTY_NOTICES.md and data terms in DATA_AND_LICENSES.md.

Built by Harsh Kashyap.

An independent study of Synthesizing Axiomatizations using Logic Learning; not affiliated with or endorsed by its authors.
