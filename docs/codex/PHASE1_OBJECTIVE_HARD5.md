# Phase 1 Objective: Hard5 Experimental Loop

## Dataset for this phase
Exactly 5 difficult real input photos placed by the user.

## Input folder
- `data/test_inputs/phase1_hard5/`

## Phase 1 Goal
Build a repeatable experiment loop that improves contour extraction and editor-JSON readiness on these 5 difficult images.

## Phase 1 Success Criteria
The phase is considered successful when the pipeline can, for most of the 5 images:
1. find a plausible main contour candidate,
2. produce saved visual overlays for inspection,
3. generate proxy metrics for ranking iterations,
4. export a structured JSON draft for downstream editor import,
5. keep all run artifacts reproducible.

## Non-goals for Phase 1
- full production generalization
- final trained contour model
- perfect OCR on all handwriting styles
- end-to-end full dataset training

## Immediate engineering target
Create a contour-first iterative harness that can be improved systematically.
