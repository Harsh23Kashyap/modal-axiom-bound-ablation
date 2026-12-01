# Environment setup on a fresh machine

Requirements: uv (0.11 or later) and network access to PyPI and GitHub for the first sync. No Docker, no compiler.

1. Get the code. Download axiom-synthesis-ae.tar.gz from Zenodo record 10.5281/zenodo.7072506 (v0.0.1) and check sha256 cb2a7b12a01ac71144f6088745ffd83c8765a475978988f0ed7ffe5608bc7fd3. It is a Docker image saved as a tarball. Unpack its layer tarballs with `tar` (no Docker needed) and keep the directory `opt/synthesis` (it holds `synthesis/`, `evaluations/` and `requirements.txt`). Place it at `cache/datasets/axiom-synthesis-zenodo-7072506/src/opt/synthesis` relative to the professor-research root, which is where the scripts look for it.
2. Build the Python environment:
   ```
   cd environment
   uv sync --frozen
   .venv/bin/python -c "import z3; print(z3.get_version_string())"   # expect 4.10.2
   ```
   `pyproject.toml` pins z3-solver 4.10.2.0, lark-parser 0.9.0, PySMT at commit 051efe1c of the rod-lin fork, pytest 8.3.3 and setuptools 69.5.1 (z3 4.10.2 needs `pkg_resources`). `uv.lock` holds the exact wheels and hashes.
3. Run the tests: `environment/.venv/bin/python -m pytest tests -q` from the package root.
4. Runs go through the heavy lock: `cd toolkit && python3 -m prt heavy -- python3 <pkg>/scripts/<runner>.py ...`.

Tested on macOS 26 arm64 only. The paper used Linux in Docker; on Linux the same lockfile has manylinux wheels for z3.
