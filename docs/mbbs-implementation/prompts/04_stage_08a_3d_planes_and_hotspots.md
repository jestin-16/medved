# Prompt 04 — Stage 8A: 3D Clipping-Plane Slicer & Part-Level Hotspot Quiz (`MBBS-033`, `MBBS-034`, `MBBS-040`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Extend MEDVED's existing Three.js viewer (`frontend/viewer.js`, `frontend/atlas.js`) with interactive **anatomical clipping planes** (`sagittal`, `coronal`, `transverse`, `T8`, `T10`, `L1` transpyloric) and a **part-level raycast / surface-marking quiz mode**, keeping full no-WebGL fallback.

## Required Context Files
- `docs/mbbs-implementation/09_3D_AND_SIMULATION_STRATEGY.md`
- `docs/mbbs-implementation/ASSET_REQUIREMENTS.csv`
- `docs/mbbs-implementation/subjects/01_AN_human_anatomy.md`

## Existing Code to Inspect
- `frontend/viewer.js`, `frontend/atlas.js`, `frontend/organ.js`, `package.json`
- `learning/study.py` (`practice`), `learning/templates/learning/atlas.html`, `planes.html`

## Exact Requirements
1. Enable `renderer.localClippingEnabled = true` in `frontend/viewer.js` with toggleable `THREE.Plane` clipping presets (`Sagittal`, `Coronal`, `Transverse`, `T8`, `T10`, `L1`) and offset scrubber.
2. Add crisp 2D SVG fallback controls when WebGL 2 is unavailable.
3. Add part-level click-to-identify / surface-marking quiz mode in `atlas.js` with ≥44 px mobile touch tolerance and instant explanatory feedback.
4. Rebuild bundles with `npm run build` (or `./node_modules/.bin/esbuild` matching `package.json`), updating hashed `viewer.shared-*.js` and verifying the manifest and fallback. Preserve older chunks required by cached pages.
5. For MBBS-040 specifically, inspect the existing organ prototype, attribution and reviewed crosswalk. Record gaps and asset decisions separately. Do not replace the existing model without verified provenance.

## Scope Boundaries
- Do NOT bulk-import unverified external GLBs (e.g., Z-Anatomy). Keep HuBMAP `VH_F_Uterus.glb` v1.1 untouched unless citation/SHA-256 checks are resolved.

## Acceptance Criteria
- Smooth interactive slicing & reset; proper geometry/material disposal; 0 console errors on 390/768/1440 px Chromium; no-WebGL fallback verified; existing `test_atlas.py` passes.
