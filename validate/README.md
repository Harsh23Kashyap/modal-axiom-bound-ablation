# validate/

Written separately from the producer scripts and importing none of them.

- `validate_ablation.py`: decodes the 5 result pickles with a stub unpickler and recomputes every reported count; 32 of 32 checks pass and 6 of 6 planted corruptions are rejected. Writes results/ablation-validation.json in exclusive mode, so it refuses to run again over an existing file.
- `rerun_clean.py <arm> ...`: clean rerun into results/rerun-clean/<arm>/ with bytecode writing off. Run through the heavy lock.
- `compare_rerun.py [out]`: compares clean rerun arms with the originals on `complete` (gated) and GOOD counts; writes results/<out>.
