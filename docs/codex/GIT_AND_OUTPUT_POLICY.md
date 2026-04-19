# Git and Output Policy

## Versioned content
Commit these:
- source code in `src/`
- scripts in `scripts/`
- notebooks in `notebooks/`
- configs in `configs/`
- lightweight reports in `reports/`
- selected small representative artifacts if size is acceptable

## Usually do not commit
- huge raw binary dumps
- oversized duplicate images
- temporary caches
- unnecessary checkpoints

## Recommended run summary location
- `reports/experiments/phase1_hard5/`

## Recommended experiment registry file
Maintain or create:
- `reports/experiments/phase1_hard5/experiment_registry.csv`

Columns:
- `run_id`
- `timestamp`
- `experiment_name`
- `images_total`
- `images_with_main_contour`
- `mean_closure_gap_ratio`
- `mean_candidate_count`
- `json_valid_count`
- `notes`
