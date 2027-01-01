# 12 — Complete Implementation Roadmap (16 Stages)

> Machine-readable task dependencies & estimates: [IMPLEMENTATION_TASKS.csv](IMPLEMENTATION_TASKS.csv) (`MBBS-001`–`MBBS-071`). Checkbox tracker: [13_MASTER_TASK_CHECKLIST.md](13_MASTER_TASK_CHECKLIST.md). Standalone AI coding prompts: [prompts/](prompts/).

## Dependency Flow

```mermaid
flowchart LR
  S1["S1: Stabilize"] --> S3["S3: DB Schema"]
  S2["S2: Data Validation"] --> S4["S4: Importer"]
  S3 --> S4 --> S5["S5: MBBS Navigation"]
  S5 --> S6["S6: Student Dash"]
  S5 --> S7["S7: AN Pilot"]
  S7 --> S8["S8: Interactive Widgets"]
  S3 --> S9["S9: Assessment Ext"]
  S9 --> S10["S10: Progress & SRS"]
  S5 --> S11["S11: Faculty Console"]
  S8 --> S12["S12: Subject Expansion"]
  S9 --> S13["S13: Clinical Sims"]
  S11 --> S14["S14: Logbook & Sign-off"]
  S10 --> S15["S15: Analytics & RAG"]
  S14 --> S15 --> S16["S16: Prod Readiness"]
```

## Stage-by-Stage Specification

| Stage | Objective | Prereqs | Est. Dev | Est. Content | Key Files (Modify / Create) | Rollback Strategy |
|---|---|---|---:|---:|---|---|
| **Stage 1** — Existing System Stabilisation | Confirm CI (SQLite + Postgres 15), Docker media persistence, legacy test media cleanup, offline CI smoke test, baseline snapshot | None | 2.5 d | 0 d | `.github/workflows/ci.yml`, `learning/test_stabilization.py` | Docs/test only; no schema risk |
| **Stage 2** — Curriculum Data Validation | Resolve/waive 6 missing external docs (GMR/Table 11/AETCOM), create errata YAML for `PS5.2`/`PS19.2`/`PA22.3`/`SU26.2`/`IM6.13`, 27 blank/weird cells, 72 cert-adjacent rows, `edition_check` tags | None (parallel w/ S1) | 2.5 d | 7.5 d | `docs/mbbs-implementation/analysis/` | Pure data/YAML versioning |
| **Stage 3** — Database Architecture | Additive migration `0009`: `Programme`, `CurriculumEdition`, `ProfessionalPhase`, `Subject`, `Topic`, `Competency`, `CompetencyIntegration`, `AssetAttribution`, nullable `CurriculumLink.competency`, indexes | S1 | 7.0 d | 0 d | `learning/models.py`, `learning/migrations/0009_*.py`, `learning/admin.py` | DB backup + `migrate learning 0008` |
| **Stage 4** — Curriculum Import System | Build idempotent `import_mbbs_curriculum` (10-col JSON, `--dry-run`, SHA-256, `IM6.13` dup guard, preserves edits), seed 4 KUHS edition records, full importer tests | S2, S3 | 6.5 d | 0 d | `learning/management/commands/import_mbbs_curriculum.py`, `learning/test_curriculum_import.py` | Delete edition rows by `slug` / restore backup |
| **Stage 5** — MBBS Curriculum Navigation | Routes `/curriculum/mbbs/<edition>/...`, 23 subjects/412 topics/2,947 codes, filters, Harden integration panel, edition/defect banners, link `/library/kerala/mbbs/1/` | S4 | 8.0 d | 0 d | `config/urls.py`, `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html` | Revert URL/view branch (zero DB mutation) |
| **Stage 6** — Student Dashboard Integration | Optional `UserProfile.curriculum_edition`/`current_phase`, MBBS progress cards, competency bookmarks, global search | S5 | 6.5 d | 0 d | `learning/models.py`, `learning/views/dashboards.py`, `learning/templates/learning/dashboard_student.html` | Additive FK; hide card via template |
| **Stage 7** — First Complete Subject Pilot (`AN`) | Scope 45 Anatomy competencies (38 core, 7 non-core) (Planes + Thorax + `RD` 6 views), author 15–20 micro-lessons + 60–80 MCQs + 15 SAQs, `seed_mbbs_an_pilot`, 5-student + 1-faculty usability test | S5 | 3.0 d | 18.0 d | `learning/management/commands/seed_mbbs_an_pilot.py` | Retire pilot links / delete sample course |
| **Stage 8** — Interactive Learning Components | Three.js `clippingPlanes` slicer + 3D hotspot/surface-marking quiz, 2D spotter (`spotter.js`), physiology/ECG/spirometry widgets (`charts.js`), virtual microscopy (`microscopy.js`), metabolic pathways (`pathway.js`), growth/partograph/epi calculators (`calculators.js`), HRA female pelvic organs | S7 (3D), parallel for 2D widgets | 33.0 d | 6.5 d | `frontend/{viewer,atlas,spotter,charts,microscopy,pathway,calculators}.js` | Feature-flag per template; old bundles intact |
| **Stage 9** — Assessment Integration | Extend `Question` (4/5-opt, image, hotspot, M2M Competency), `PracticeSet` builder, `RubricCriterion`/`RubricSubmission` (faculty-graded Rx/reports/AETCOM), OSCE/OSPE mode, immutable Attempt snapshot tests | S3 | 12.0 d | 0 d | `learning/models.py`, `learning/forms.py`, `learning/views/assessments.py` | Additive migration; existing 3-opt MCQs intact |
| **Stage 10** — Student Progress Tracking | `CompetencyProgress` 6-state service, Leitner revision queue, personal study-plan builder | S6, S9 | 6.0 d | 0 d | `learning/services/competency_progress.py`, `learning/models.py` | Revert service/view cleanly |
| **Stage 11** — Faculty Curriculum Management | Upgrade `/dashboard/faculty/curriculum/` (search, edition, defect queue), department role scoping, bulk MCQ/SAQ CSV importer (dry-run), admin edition/attribution console | S5 | 9.5 d | 0 d | `learning/views/curriculum.py`, `learning/roles.py`, `learning/templates/learning/coverage.html` | Revert role/view checks cleanly |
| **Stage 12** — Additional Subject Expansion | Roll out Wave 2 (`AN` rest + `PY` + `BI`), Wave 3 (`PA` + `PH` + `MI`), Wave 4 (`IM`, `PE`, `SU`, `OG`, `CM`, `CT`, `OR`, `OP`, `DR`), Wave 5 (`FM`, `PS`, `EN`, `AS`, `PM`, `RD`, `RT`, `DE`) | S8, S9, S11 | 12.0 d | 455.0 d | DB content packs + verified `AssetAttribution` | Content-pack versioning (`draft`→`reviewed`→`retired`) |
| **Stage 13** — Clinical Simulations | Tabbed patient chart (`History`/`Exam`/`Labs`/`Imaging`) + Competency M2M on `Simulation`, 20 flagship clinical cases, 15 AETCOM branching scenarios | S3, S5 | 3.0 d | 42.0 d | `learning/models.py`, `learning/services/simulations.py`, `learning/templates/` | Backward-compatible w/ 3 existing sims |
| **Stage 14** — Practical & Logbook Support | `LogbookEntry` + immutable `CompetencySignOff`, student mobile logbook UI, faculty verification queue, printable countersignature PDF/summary | S3, S11 | 10.0 d | 0 d | `learning/models.py`, `learning/views/logbook.py`, `learning/templates/logbook_*.html` | Additive tables; zero impact on quizzes |
| **Stage 15** — Analytics & Reporting | Extend `analytics.py` (O(1) competency/domain/level mastery), dept heatmap & CSV export, RAG assistant edition/competency tags + disclaimers | S10, S14 | 7.5 d | 0 d | `learning/services/analytics.py`, `learning/assistant.py` | Read-only analytics; zero data risk |
| **Stage 16** — Performance & Production Readiness | Postgres `EXPLAIN` tuning (<300ms p95), offline media budgets (25 MB soft cap), WCAG 2.1 AA + zero-PHI + cross-dept security audit, backup/restore rehearsal | S14, S15 | 8.5 d | 0 d | `learning/static/learning/offline.js`, `README.md`, `compose.yaml` | Rehearsal on staging clone before prod |

## Total Effort Summary (Transparent Assumptions)

- **Total Engineering Effort**: **~137.5 dev-days** (~27.5 person-weeks; **~6–7 months** for 1 full-time engineer, **~3.5 months** for 2 engineers working parallel tracks like S8 widgets + S9–S11 backend).
  - *MVP / First Complete MBBS Pilot (`S1–S7` + `S8` 3D plane slicer & hotspot)*: **~43.5 dev-days + 27.5 content-days** (~9–10 weeks w/ 1 dev + 1 part-time AN faculty).
- **Total Full-Library Content Effort**: **~529 content/SME person-days** across all 23 subjects (prioritize `Core=Y` and Waves 1–2 first; full 23-subject completion is a multi-year institutional programme, NOT a launch blocker!).
- **Key Parallel Tracks**:
  - `S2` (Academic Data Validation) runs **in parallel** with `S1` & `S3`.
  - `S8` (2D Spotter, Charts, Pathways, Calculators) runs **in parallel** with `S9`–`S11`.
  - `S12` (Subject Content Packs) runs **continuously** once `S4`, `S7`, and `S11` ship.
