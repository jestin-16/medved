# MEDVED — MBBS Curriculum Integration Master Plan (`docs/mbbs-implementation/`)

> **Public-safe planning branch**: Extracted third-party curriculum text, tables, and wording are excluded pending copyright permission (`L-63913/2016`). See **[`PUBLICATION_NOTICE.md`](PUBLICATION_NOTICE.md)** for the full exclusion list (323 files) and local dependency requirements.  
> [Current delivery and team handoff](HANDOFF.md) covers the application on main, verification results and open tasks.
> **Source**: 2018 MCI/BoG *Competency Based Undergraduate Curriculum for the Indian Medical Graduate* (Vols I–III, 690 PDF pages via `origin/curriculum-analysis` commit `ba81f3b`).  
> **Original planning baseline**: MEDVED `main` (`e7c4434`, Django 5.2.20 + Three.js 0.180.0 + esbuild + SQLite/PostgreSQL 15).

## Start here

1. **[`START_HERE.md`](START_HERE.md)** — Simple entry point for developers and AI coding agents (navigation, task/part selection, progress & resume workflow).
2. **[`FINAL_READINESS_REPORT.md`](FINAL_READINESS_REPORT.md)** — Independent final verification results, corrections made, and stage readiness.
3. **[`DELIVERY_PLAN.md`](DELIVERY_PLAN.md)** — End-to-end architecture & `AN1.1` walkthrough.
4. **[`batches/README.md`](batches/README.md)** · **[`batches/VALIDATION.md`](batches/VALIDATION.md)** — 35 source batches (293 parts) and audit log.

Start new code branches from `origin/main`. See [the handoff](HANDOFF.md) before choosing an item from this planning snapshot.

## Quick Navigation

### Core Strategy & Analysis
- [00_EXECUTIVE_SUMMARY.md](00_EXECUTIVE_SUMMARY.md) — Strategic verdict, headline stats, governance rules
- [01_EXISTING_PROJECT_ANALYSIS.md](01_EXISTING_PROJECT_ANALYSIS.md) — Full MEDVED models, services, 3D viewer, constraints
- [02_COMPLETE_CURRICULUM_ANALYSIS.md](02_COMPLETE_CURRICULUM_ANALYSIS.md) — 23 subjects, 412 topics, 2,947 competencies, Harden integration
- [03_DATA_VALIDATION_REPORT.md](03_DATA_VALIDATION_REPORT.md) — Independent audit of CSV vs 35 MD notes, 54 cert + 18 `P`-no-count mismatches
- [04_GAP_ANALYSIS.md](04_GAP_ANALYSIS.md) — Feature gap analysis, P0–P4 priorities, pilot subject comparison

### Architecture, UX & Pedagogy
- [05_SYSTEM_ARCHITECTURE.md](05_SYSTEM_ARCHITECTURE.md) — Modular Django + Three.js target architecture & invariants
- [06_DATABASE_DESIGN.md](06_DATABASE_DESIGN.md) — Mermaid ER diagram, additive migration `0009+` models & constraints
- [07_STUDENT_EXPERIENCE.md](07_STUDENT_EXPERIENCE.md) — Student flows, wireframes, mobile/a11y states
- [08_FACULTY_AND_ADMIN.md](08_FACULTY_AND_ADMIN.md) — Faculty coverage/logbook/analytics & admin governance
- [09_3D_AND_SIMULATION_STRATEGY.md](09_3D_AND_SIMULATION_STRATEGY.md) — When to use 3D vs 2D spotters, microscopy, curves, pathways, calculators
- [10_ASSESSMENT_AND_PROGRESS.md](10_ASSESSMENT_AND_PROGRESS.md) — 6-state progress model, rubrics, OSCE/OSPE, digital logbook
- [11_CONTENT_CREATION_STRATEGY.md](11_CONTENT_CREATION_STRATEGY.md) — Content throughput, OER licensing, quality gates, rollout waves

### Execution, Prompts & Tracking
- [12_IMPLEMENTATION_ROADMAP.md](12_IMPLEMENTATION_ROADMAP.md) — 16 dependency-aware stages with rollback & effort estimates
- [13_MASTER_TASK_CHECKLIST.md](13_MASTER_TASK_CHECKLIST.md) — 71 checkbox tasks (`MBBS-001`–`MBBS-071`)
- [14_TESTING_STRATEGY.md](14_TESTING_STRATEGY.md) — Unit, security, migration, browser, performance & WCAG 2.1 AA tests
- [15_RISKS_AND_LIMITATIONS.md](15_RISKS_AND_LIMITATIONS.md) — 11 tracked risks & concrete mitigations
- [16_FUTURE_ENHANCEMENTS.md](16_FUTURE_ENHANCEMENTS.md) — P4 long-term research/innovation horizon
- [17_FIRST_IMPLEMENTATION_SPRINT.md](17_FIRST_IMPLEMENTATION_SPRINT.md) — Exact 2-week Sprint 1 execution plan
- [18_FINAL_COVERAGE_REPORT.md](18_FINAL_COVERAGE_REPORT.md) — Final Phase 15 validation & exact coverage statistics
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) — 17 academic, regulatory, legal & licensing decisions pending input
- [PROGRESS.md](PROGRESS.md) · [SOURCE_INVENTORY.md](SOURCE_INVENTORY.md) · [ANALYSIS_STATE.json](ANALYSIS_STATE.json)

### Machine-Readable CSVs
- [COMPETENCY_MAPPING.csv](COMPETENCY_MAPPING.csv) — **All 2,947 owning records** (36 cols, 99 distinct recommendations)
- [ASSET_REQUIREMENTS.csv](ASSET_REQUIREMENTS.csv) — **24** 3D/2D/microscopy/ECG/radiology/derm/sim asset packages
- [FEATURE_MATRIX.csv](FEATURE_MATRIX.csv) — **24** prioritized platform features (`F-01`–`F-24`)
- [IMPLEMENTATION_TASKS.csv](IMPLEMENTATION_TASKS.csv) — **71** structured tasks (`MBBS-001`–`MBBS-071`)

### Subdirectories
- [subjects/](subjects/) — **23 individual 22-section subject blueprints** (`01_AN_human_anatomy.md` through `23_DE_dentistry.md`)
- [prompts/](prompts/) — **12** standalone AI coding-agent prompts (`00_baseline.md`, `00b_academic_review.md`, plus stage prompts `01`–`10`)
- [batches/](batches/) — **35** matched batch directories (`PROMPT.md`, `EXECUTION.md`, `manifest.json`, **293** `parts/*.json`), `SHARED.md`, `STAGE12.md`, `TASK_MAP.csv`, `INDEX.csv`, `STATE.json`, `VALIDATION.md`
- [analysis/](analysis/) — Clean extracted JSON datasets (`core_competencies_full.json`, `integration_rows_full.json`, `topics_full.json`, `subject_stats.json`, `validation_audit.json`, `mapping_summary.json`, `file_stats.json`, `pages_index.json`, `parser_anomalies.json`)
- [scripts/](scripts/) — Reproducible Python extraction, mapping, and validation scripts
