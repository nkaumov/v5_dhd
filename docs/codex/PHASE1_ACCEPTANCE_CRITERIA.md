# Phase 1 Acceptance Criteria

## Minimum required outputs per image
For each of the 5 images, the pipeline should save:
- original image copy or reference
- preprocessed image
- edge/line map
- main contour candidate overlay
- simplified polygon overlay
- metrics entry
- optional JSON draft

## Minimum required outputs per run
Each run must save:
- `metrics.json`
- `summary.md`
- `comparison_row.json`
- per-image artifact subfolders

## Proxy Metrics
Use measurable proxy metrics such as:
- `main_contour_found` (0/1)
- `candidate_count`
- `main_contour_area_ratio`
- `polygon_vertex_count`
- `closure_gap_px`
- `closure_gap_ratio`
- `line_straightness_score`
- `noise_component_count`
- `json_export_valid` (0/1)

## Ranking Rule
A new experiment iteration is better if it improves:
1. number of images with `main_contour_found = 1`
2. lower `closure_gap_ratio`
3. lower noise / fewer false candidates
4. more stable polygon extraction across all 5 images

## Human Review Rule
Codex must also produce contact sheets or side-by-side comparisons because purely numeric proxy metrics are not enough.
