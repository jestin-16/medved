# Prompt 08 — Stage 13: Clinical & AETCOM Simulation Engine Upgrade (`MBBS-058`–`MBBS-060`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Extend MEDVED's existing graph-validated `Simulation` engine with optional tabbed patient-chart panels (`History`, `Exam`, `Labs`, `Imaging`) and `Competency` M2M tags, keeping full backward compatibility with the 3 seeded simulations and DAG scoring DP.

## Required Context Files
- `docs/mbbs-implementation/09_3D_AND_SIMULATION_STRATEGY.md`
- `docs/mbbs-implementation/06_DATABASE_DESIGN.md`
- `docs/mbbs-implementation/02_COMPLETE_CURRICULUM_ANALYSIS.md` (84 AETCOM-linked rows)

## Existing Code to Inspect
- `learning/models.py` (`Simulation*`), `learning/services/scoring.py`, `learning/services/simulations.py`, `learning/templates/learning/simulation_play.html`

## Exact Requirements
1. Additive migration: `Simulation.competencies` (M2M), `SimulationStep.chart_tabs` (JSONField), `SimulationStep.media_url` (CharField).
2. Render collapsible History/Exam/Labs/Imaging tabs inside `simulation_play.html` when `chart_tabs` is populated (zero visual change when empty!).
3. Add explicit fictional-educational/zero-PHI warning on faculty simulation authoring forms.
4. Provide JSON fixture/template schema for faculty to author 20 flagship clinical cases (`IM`, `PE`, `SU`, `OG`, `CT`, `PH`) and 15 AETCOM/counselling cases.

For 059 and 060, a template alone does not meet the authoring goal. Use synthetic scenarios only, keep drafts unpublished, record competency coverage per case and require actual faculty review. Check 005 before 060.

## Acceptance Criteria
- Existing 3 simulations pass `validate_and_score_simulation()` unchanged.
- All duplicate-submit, archive/restore, `PROTECT` FK, and Postgres row-lock tests remain green.
