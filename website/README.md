# website/

Static site for the study, built with Vite and TypeScript.

- `build/project_data.py`: builds public/data.json from results/analysis-amend1.json after checking that results/ablation-validation.json passed and its input hashes match.
- `build/check_projection.py`: rebuilds the projection and compares every field with dist/data.json and claims.json.
- `tools/check_export.py <export.json> [data.json]`: checks a comparison exported from the logic bench.
- `UI-SPEC.md`, `palette.json`, `design-entry.json`: the design record. `UNSLOP_REVIEW.md`: the design review.

Commands: `npm ci`, `npm run build` (writes dist/), `npm run check`, `npm run preview`. `SITE_BASE` sets the base path (default `./`).
