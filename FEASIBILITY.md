# Feasibility

Checked 2026-12-01 on this laptop (macOS arm64, 14 cores). Evidence label: actual local execution for every preflight line below.

## Tools

- uv 0.11.31 (Homebrew), CPython 3.10.20 fetched by uv.
- z3-solver 4.10.2.0: the paper's pin. PyPI has a `macosx_11_0_arm64` wheel for it, so no version change was needed. The open question from the reading stage is closed.
- lark-parser 0.9.0, PySMT from git+https://github.com/rod-lin/pysmt at commit 051efe1c29eac8da7c3e6d49d05c26a30adb420a (Apache 2.0), pytest 8.3.3.
- setuptools 69.5.1: added because z3 4.10.2 imports `pkg_resources`. The first `uv sync` without it failed on `import z3` with `ModuleNotFoundError: No module named 'pkg_resources'`.

## Install commands used

```
cd projects/study-062/environment
uv lock
uv sync
.venv/bin/python -c "import z3,platform; print(z3.get_version_string(), platform.machine())"   # 4.10.2 arm64
```

Lockfile: environment/uv.lock, sha256 d5e6d7a738e10346171c2041795dbe1d6d564450f7cde9968a0858f119d3faa3 (13 packages resolved).

## Pinned inputs

- Zenodo record 10.5281/zenodo.7072506 v0.0.1, file axiom-synthesis-ae.tar.gz, sha256 cb2a7b12a01ac71144f6088745ffd83c8765a475978988f0ed7ffe5608bc7fd3. Unpacked without Docker into the shared cache at cache/datasets/axiom-synthesis-zenodo-7072506/src/opt/synthesis. The code has no LICENSE file; the Zenodo record grants CC BY 4.0. It is run in place from the cache and not copied into this package.
- Paper PDF sha256 f9d57e6748ca4ba76507bbb450d9b8c32ea1b2a0e6a311f223a00f2e3af8c830 (private/paper/).

## Preflight

- Import check: z3 4.10.2 arm64, PySMT 0.9.5 (fork), lark 0.9.0 import cleanly.
- Baseline smoke run: 3 logics at paper defaults finished in 29.9 s wall clock with exit 0 (BASELINE_FIDELITY.md).
- Cost estimate for the sealed runs: the 3-logic slice took under 10 s of synthesis per logic. The paper's 3 completeness timeouts cap at 300 s each and run in parallel with `-j 14`, so one 14-logic arm should take about 5 to 6 minutes. 5 arms (PROTOCOL.md) should take about 30 minutes in total. This is an estimate, not a measurement.
- Disk: the environment (.venv) is 75 MB; result pickles are a few MB.
- Not used: Docker, the bundled Vampire binary (Linux x86-64, Kleene experiments only).
