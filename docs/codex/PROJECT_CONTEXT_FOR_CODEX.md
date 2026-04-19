# Project Context for Codex

## Product Goal
Build a local lightweight AI-assisted pipeline that converts photos of handwritten room drawings into a valid editor-import JSON.

## Input
Photos of hand-drawn room plans. They may contain:
- inaccurate line lengths in the drawing itself
- approximately correct handwritten numeric dimensions
- non-closed contours
- noise, shadows, grid paper, pencil or pen, different backgrounds
- extra internal or stray lines

## Output
A JSON payload compatible with the editor import contract. The JSON must represent a controllable digital drawing reconstructed from the photo.

## Important Reality
At this stage, we are not solving the full production problem. We are building an experimental loop on 5 difficult images and forcing the system to improve by iteration.

## Current Strategy
1. Work on 5 hard test images first.
2. Save all intermediate outputs for every run.
3. Compute proxy metrics.
4. Tune parameters with evidence.
5. Keep git history clean and meaningful.
6. Move toward a stable contour-first pipeline before any heavy training decisions.

## What matters most right now
- robust main contour extraction
- stable preprocessing under varied inputs
- measurable iteration loop
- reproducible outputs
- JSON generation scaffold for the editor
