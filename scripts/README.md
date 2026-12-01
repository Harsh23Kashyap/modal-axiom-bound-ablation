# scripts/

Producer code for the sealed protocol (PROTOCOL.md, seal in results/freeze.json).

- `cohort.py`: the 14-logic held-out cohort rule and the decision rule `decide`.
- `run_extension.py`: runs one arm (bound, seed, 300 s completeness timeout) and writes a new run directory with a receipt. Refuses to overwrite.
- `run_baseline.py`: the 3-logic dev slice at paper defaults.
- `analyze.py`: the sealed analysis. It fails on the result pickles (classes stored under `__main__`); the log is kept in results/runs/analyze-sealed.log.
- `analyze_amend1.py`: AMENDMENT-1 loader fix with the same summary and decision rule; writes results/analysis-amend1.json.

All runs go through the toolkit heavy lock. They need the authors' code from Zenodo (see environment/README.md).
