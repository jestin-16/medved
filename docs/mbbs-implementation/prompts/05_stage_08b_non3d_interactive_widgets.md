# Prompt 05 — Stage 8B: Reusable 2D Spotter, Microscopy, Charts, Pathway & Calculator Widgets (`MBBS-035`–`MBBS-039`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Build modular, zero-framework, esbuild-compiled interactive learning widgets serving the **76.9% of MBBS competencies with Low/No 3D suitability** (`2,073` No + `192` Low; `PA`, `MI`, `DR`, `RD`, `OP`, `EN`, `DE`, `PY`, `BI`, `IM`, `CT`, `PE`, `OG`, `CM`, `SU`).

## Required Context Files
- `docs/mbbs-implementation/09_3D_AND_SIMULATION_STRATEGY.md`
- `docs/mbbs-implementation/ASSET_REQUIREMENTS.csv`

## Existing Code to Inspect
- `package.json`, `frontend/viewer.js` (bundling convention), `learning/templates/learning/base.html`

## Exact Requirements
Create focused standalone ES modules loaded ONLY on pages using them:
1. `frontend/spotter.js` — Pan/zoom 2D annotated image viewer + JSON hotspot quiz mode (supports keyboard navigation & alt text that does not leak answers).
2. `frontend/microscopy.js` — Extends `spotter.js` for progressive high-res WebP slides with toggleable labels + side-by-side normal/pathologic split.
3. `frontend/charts.js` — SVG/Canvas parametric renderers (`Wiggers`, `PV loop`, `O2-Hb dissociation`, `action potential`, `12-lead ECG grid`, `spirometry/flow-volume loops`).
4. `frontend/pathway.js` — Clickable SVG metabolic pathway graph (`glycolysis`, `TCA`, etc.) with enzyme/cofactor/disease overlays + printable fallback.
5. `frontend/calculators.js` — WHO/IAP growth chart plotting, partograph, audiogram, 2×2 epi/biostats table, burn TBSA/Parkland formula trainer.
6. Update `package.json` `scripts.build` and add `node --test` unit checks for all formula math.

## Scope Boundaries
- Do NOT introduce React/Vue/Chart.js bloat unless strictly justified.
- Do NOT download or commit unlicensed medical images/slides (use synthetic/placeholder fixtures in tests).

## Acceptance Criteria
- Formula unit tests pass 100%; widgets render cleanly at 390/768/1440 px; accessible table/text fallbacks present; 0 console errors.
