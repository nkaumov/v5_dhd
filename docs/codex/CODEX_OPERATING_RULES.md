# Codex Operating Rules

## Mandatory Rules
1. Use English in code, comments, file names, config names, metric keys, and reports.
2. Do not delete the existing project foundation.
3. Work in small safe iterations.
4. Every meaningful experiment must save artifacts.
5. Every meaningful experiment must produce a short machine-readable report.
6. Every meaningful experiment must be committed to git.
7. Prefer scripts and importable modules over notebook-only logic.
8. Notebooks may orchestrate and visualize, but reusable logic must live in `src/`.
9. Do not invent fake labels or fake quality scores.
10. If no ground truth exists, use proxy metrics and visual evidence.

## Branching Rule
Use a dedicated branch for the phase, for example:
- `codex/phase1-hard5-loop`

## Commit Rule
Commit after each meaningful iteration with messages like:
- `exp: add hard5 batch runner and artifact saver`
- `exp: improve contour preprocessing with adaptive contrast`
- `exp: add polygon closure metrics and run comparison`

## Push Rule
Push after each meaningful commit so the user and ChatGPT can inspect progress.

## Artifact Rule
Every run must create a new folder under:
- `artifacts/runs/<timestamp>_<experiment_name>/`

Each run folder should contain at least:
- original input copy or input manifest
- preprocessed images
- contour overlays
- candidate selection outputs
- metrics.json
- summary.md
- final json outputs if available

## Safety Rule
Do not start heavyweight model training, GPU-only solutions, or remote APIs unless explicitly requested.
