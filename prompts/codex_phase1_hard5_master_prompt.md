You are working inside the `v5_dhd` repository on a handwritten drawing digitization project.

Read and follow these files first:
- `docs/codex/PROJECT_CONTEXT_FOR_CODEX.md`
- `docs/codex/CODEX_OPERATING_RULES.md`
- `docs/codex/PHASE1_OBJECTIVE_HARD5.md`
- `docs/codex/PHASE1_ACCEPTANCE_CRITERIA.md`
- `docs/codex/GIT_AND_OUTPUT_POLICY.md`
- `docs/codex/IMPLEMENTATION_PLAN_FOR_CODEX.md`
- `docs/codex/TEST_INPUT_PROTOCOL.md`

Your job is to build a robust experimental loop for 5 difficult input photos placed in `data/test_inputs/phase1_hard5/`.

High-level goal:
Create a contour-first pipeline that processes the 5 hard images, saves all artifacts, computes proxy metrics, compares iterations, and moves toward a valid editor-import JSON draft.

Constraints:
- use English in code and outputs
- keep code modular under `src/`
- use notebooks only for orchestration/visualization
- save artifacts for every run
- commit and push meaningful progress to git
- do not use remote AI APIs
- do not start heavy model training

Required implementation outcomes for this phase:
1. batch runner for 5 hard images
2. artifact-saving run structure
3. contour extraction module
4. proxy metrics module
5. experiment comparison notebook/report
6. first JSON export scaffold

Expected workflow:
- inspect repository state
- inspect the 5 input images
- implement missing reusable modules
- run the batch pipeline
- save artifacts per run
- compute metrics
- compare results
- improve preprocessing/selection logic
- commit and push meaningful progress

Do not stop after one run if there is an obvious next iteration supported by evidence.
Do not make giant refactors without saving progress.
Work systematically.
