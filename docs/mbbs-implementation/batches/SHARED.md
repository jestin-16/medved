# Shared Platform Prerequisites (`batches/SHARED.md`)

> **Rule**: No individual batch (`B01`–`B35`) should recreate shared Django models, migrations, importers, URL routing, permissions, or test infrastructure. Complete each prerequisite **once**, prove readiness below, and let batch parts reference its ID.

## Page Order ≠ Implementation Order

PDF pages run linearly (`B01`–`B35`), **not** in safe engineering order:
1. Start with [MBBS-004](../prompts/00_baseline.md). Schema design follows that baseline. Run [academic review](../prompts/00b_academic_review.md) alongside it. MBBS-015 requires both MBBS-006 and MBBS-011. Follow the exact task dependencies in TASK_MAP.csv.
2. **Second**: Initial Anatomy pilot (`MBBS-028`–`032` → `B03-01`, `B03-09–11`, `B04-05`, `B04-07–08`) + 3D plane slicer & hotspot widgets (`S8-3D`).
3. **Third**: Faculty console (`S11-FACULTY`), assessments (`S9-ASSESS`), logbook (`S14-LOGBOOK`), non-3D widgets (`S8-2D`).
4. **Fourth**: Stage 12 subject-by-subject expansion (`MBBS-053`–`057`) via [`STAGE12.md`](STAGE12.md).

## Shared Prerequisite Register

| Prereq ID | Covers Tasks | Existing Stage Prompt | Owner | What Proves It Is Ready |
|---|---|---|---|---|
| `S1-BASELINE` | `MBBS-001`–`004` | [`../prompts/00_baseline.md`](../prompts/00_baseline.md) (`004`) · [`../prompts/01_stage_01_03_04_foundation_and_import.md`](../prompts/01_stage_01_03_04_foundation_and_import.md) (`001`–`003`) | DevOps / Backend | CI green (SQLite + Postgres 15); Docker `/app/media` persistence confirmed; DB backup saved; actual baseline results recorded |
| `S2-VALIDATION` | `MBBS-005`–`009` | [`../prompts/00b_academic_review.md`](../prompts/00b_academic_review.md) · [`../OPEN_QUESTIONS.md`](../OPEN_QUESTIONS.md) | Academic Lead / MEU | External booklet waivers/status logged; errata YAML prepared for `PS5.2`, `PS19.2`, `PA22.3`, `SU26.2`, `IM6.13`, `BI1.26–28`, `AN541.`, 27 blank/weird cells, 72 cert-adjacent rows, `edition_check` tags |
| `S3-SCHEMA` | `MBBS-010`–`014` | [`../prompts/01_stage_01_03_04_foundation_and_import.md`](../prompts/01_stage_01_03_04_foundation_and_import.md) | Backend | Next additive migration applies/reverses cleanly on SQLite & Postgres 15; existing 10 `ANAT 105` `CurriculumLink` rows intact; indexes present |
| `S4-IMPORT` | `MBBS-015`–`018` | [`../prompts/01_stage_01_03_04_foundation_and_import.md`](../prompts/01_stage_01_03_04_foundation_and_import.md) | Backend | `import_mbbs_curriculum --edition cbme-2018 --dry-run` makes 0 writes & matches 23 subjects / 412 topics / 2,947 core / 2,001 raw integ (dups/unresolved logged); re-import creates 0 duplicates |
| `S5-NAV` | `MBBS-019`–`023` | [`../prompts/02_stage_05_06_navigation_and_dashboard.md`](../prompts/02_stage_05_06_navigation_and_dashboard.md) | Backend / Frontend | `/curriculum/mbbs/cbme-2018/` live with search, filters, Harden integration panel, edition banners; fewer than 10 queries per list view; `/library/kerala/` preserved |
| `S6-DASH` | `MBBS-024`–`027` | [`../prompts/02_stage_05_06_navigation_and_dashboard.md`](../prompts/02_stage_05_06_navigation_and_dashboard.md) | Backend / Frontend | Student dashboard MBBS cards, `CompetencyBookmark`, global search live; `study_period` unbroken |
| `S7-AN-PILOT` | `MBBS-028`–`032` | [`../prompts/03_stage_07_anatomy_pilot.md`](../prompts/03_stage_07_anatomy_pilot.md) | Backend + AN SME | `seed_mbbs_an_pilot` idempotent; 45 rows reconciled, 38 core and 7 non-core. New links stay in draft until explicit release; 5-student + 1-faculty test logged |
| `S8-3D` | `MBBS-033`, `034`, `040` | [`../prompts/04_stage_08a_3d_planes_and_hotspots.md`](../prompts/04_stage_08a_3d_planes_and_hotspots.md) | Frontend / 3D | Three.js clipping planes (`Sagittal`/`Coronal`/`Transverse`/`T8`/`T10`/`L1`) + raycast hotspot quiz rebuilt; no-WebGL fallback intact |
| `S8-2D` | `MBBS-035`–`039` | [`../prompts/05_stage_08b_non3d_interactive_widgets.md`](../prompts/05_stage_08b_non3d_interactive_widgets.md) | Frontend | `spotter.js`, `microscopy.js`, `charts.js`, `pathway.js`, `calculators.js` built with `node --test` formula checks |
| `S9-ASSESS` | `MBBS-041`–`045` | [`../prompts/06_stage_09_10_assessments_and_progress.md`](../prompts/06_stage_09_10_assessments_and_progress.md) | Backend | 4/5-opt MCQ, image/hotspot Q, Competency M2M, `RubricCriterion`/`RubricSubmission`, OSCE mode live; `Attempt` snapshots immutable |
| `S10-PROGRESS` | `MBBS-046`–`048` | [`../prompts/06_stage_09_10_assessments_and_progress.md`](../prompts/06_stage_09_10_assessments_and_progress.md) | Backend | 6-state `CompetencyProgress` service + Leitner queue + study planner; tests confirm digital events NEVER set `Observed`/`Certified` |
| `S11-FACULTY` | `MBBS-049`–`052` | [`../prompts/07_stage_11_faculty_console_and_admin.md`](../prompts/07_stage_11_faculty_console_and_admin.md) | Backend / Security | Upgraded `/dashboard/faculty/curriculum/`, dept scoping (403/404 cross-dept), bulk CSV MCQ import, admin attribution console |
| `S13-SIMS` | `MBBS-058`–`060` | [`../prompts/08_stage_13_clinical_simulations.md`](../prompts/08_stage_13_clinical_simulations.md) | Backend / Clinical | Tabbed patient chart + Competency M2M on `Simulation` (3 existing sims green); zero-PHI banner enforced |
| `S14-LOGBOOK` | `MBBS-061`–`064` | [`../prompts/09_stage_14_digital_logbook.md`](../prompts/09_stage_14_digital_logbook.md) | Backend / Frontend | `LogbookEntry` + immutable `CompetencySignOff` live; student cannot self-approve; print countersignature export ready |
| `S15-ANALYTICS` | `MBBS-065`–`067` | [`../prompts/10_stage_15_16_analytics_and_readiness.md`](../prompts/10_stage_15_16_analytics_and_readiness.md) | Backend / AI | O(1) competency analytics + dept CSV export + RAG edition/competency tags & disclaimers |
| `S16-READY` | `MBBS-068`–`071` | [`../prompts/10_stage_15_16_analytics_and_readiness.md`](../prompts/10_stage_15_16_analytics_and_readiness.md) | DevOps / Security | Postgres `EXPLAIN` <300ms p95, offline 25 MB soft cap, WCAG 2.1 AA + zero-PHI audit, backup/restore rehearsal |

## Cross-Cutting Safety & Governance Rules

- **Edition isolation**: `cbme-2018` stays strictly separate from `kuhs-mbbs-2023`, `kuhs-nursing-2021`, `kuhs-bpt-2024`, and `kuhs-mlt-2024`.
- **No auto-certification**: Digital completion never grants `observed` or `certified` status, logbook sign-off, or university credit.
- **Unresolved curriculum references (hold — do NOT guess)**:
  - `IM6.13` (MI p. 226): 2 occurrences preserved for audit; **1 effective link only** (`B12`).
  - `BI1.26`, `BI1.27`, `BI1.28` (IM p. 380): no exact owning code; candidates `BI11.22`–`BI11.24` (`B19`).
  - `AN541.` (RD p. 673): no exact owning code; candidate `AN54.1` (`B34`).
  - `PS5.2`, `PS19.2`: truncated in source PDF (`B24`, `B25`).
  - `PA22.3`, `SU26.2`: omitted from source PDF numbering (`B09`, `B29`).
