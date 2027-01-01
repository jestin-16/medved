# Start Here — MEDVED MBBS Curriculum Implementation Guide

Welcome! This is the single entry point for developers and AI coding agents working on the **MEDVED MBBS CBME 2018 curriculum integration**.

> **Important**: Planning is complete and verified. **Zero application code has been modified yet.** Work one task or one batch part at a time, and stop after recording evidence.

---

## 1. Project Overview

MEDVED is integrating the **2018 MCI/BoG CBME Undergraduate Curriculum** (Volumes I–III, 690 PDF pages, 23 subjects, 412 topics, 2,947 owning competency records, 2,001 raw cross-subject integration rows) as a separate immutable edition (`cbme-2018`) alongside existing KUHS programmes (`nursing` 2021, `mbbs` 2023, `bpt` 2024, `mlt` 2024).

- **Pinned curriculum source**: `origin/curriculum-analysis` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Target codebase baseline**: `main` at `e7c4434` (Django 5.2.20, Three.js 0.180.0, esbuild 0.25.11, SQLite / PostgreSQL 15)
- **Non-negotiable rules**: Edition isolation (`cbme-2018` ≠ `kuhs-mbbs-2023`), backward-compatible `CurriculumLink.unit` keys, zero auto-certification from digital activity, zero fabricated curriculum text, strict access control via `learning/services/access.py`.

---

## 2. Document Navigation

| Need | Open |
| --- | --- |
| Full verification results & readiness status | [`FINAL_READINESS_REPORT.md`](FINAL_READINESS_REPORT.md) |
| End-to-end delivery plan & `AN1.1` walkthrough | [`DELIVERY_PLAN.md`](DELIVERY_PLAN.md) |
| Master table of contents (all docs, CSVs, subjects) | [`README.md`](README.md) |
| All 71 tasks with dependencies & acceptance criteria | [`IMPLEMENTATION_TASKS.csv`](IMPLEMENTATION_TASKS.csv) · [`13_MASTER_TASK_CHECKLIST.md`](13_MASTER_TASK_CHECKLIST.md) |
| Shared platform prerequisites (`S1`–`S16`) | [`batches/SHARED.md`](batches/SHARED.md) |
| Task → prompt → batch/part mapping | [`batches/TASK_MAP.csv`](batches/TASK_MAP.csv) |
| All 35 page-ordered curriculum batches (293 parts) | [`batches/README.md`](batches/README.md) · [`batches/INDEX.csv`](batches/INDEX.csv) |
| Stage 12 subject-by-subject expansion (196 parts) | [`batches/STAGE12.md`](batches/STAGE12.md) |
| Live progress & evidence tracker | [`batches/STATE.json`](batches/STATE.json) |
| Pending academic, regulatory & licensing decisions | [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) |

---

## 3. Recommended Development Sequence

1. **Baseline**: `MBBS-004` using [`prompts/00_baseline.md`](prompts/00_baseline.md) *(first task — start here!)*.
2. **Stabilisation & Academic Review** *(parallel)*: `MBBS-001`–`003` and `MBBS-005`–`009` ([`prompts/00b_academic_review.md`](prompts/00b_academic_review.md)).
3. **Database Schema & Importer**: `MBBS-010`–`018` ([`prompts/01_stage_01_03_04_foundation_and_import.md`](prompts/01_stage_01_03_04_foundation_and_import.md)). Note: `MBBS-015` requires both `MBBS-006` and `MBBS-011`.
4. **Explorer & Student Dashboard**: `MBBS-019`–`027` ([`prompts/02_stage_05_06_navigation_and_dashboard.md`](prompts/02_stage_05_06_navigation_and_dashboard.md)).
5. **Anatomy Pilot (45 records, 7 parts)**: `MBBS-028`–`032` ([`prompts/03_stage_07_anatomy_pilot.md`](prompts/03_stage_07_anatomy_pilot.md)) — first content part is `B03-01` (`AN1.1` only).
6. **Interactive Tools, Assessments, Progress & Faculty Console**: `MBBS-033`–`052` (prompts `04`–`07`).
7. **Stage 12 Subject Expansion (2,902 records, 196 parts)**: `MBBS-053`–`057` ([`batches/STAGE12.md`](batches/STAGE12.md)).
8. **Simulations, Logbook, Analytics & Release Readiness**: `MBBS-058`–`071` (prompts `08`–`10`).

---

## 4. How to Select & Execute Work

### Selecting a Platform Task
1. Open [`batches/STATE.json`](batches/STATE.json) and find a task with `"status": "pending"`.
2. Check its `depends_on` column in [`IMPLEMENTATION_TASKS.csv`](IMPLEMENTATION_TASKS.csv). Every dependency must have recorded completion evidence in `STATE.json`.
3. Open its mapped prompt from [`batches/TASK_MAP.csv`](batches/TASK_MAP.csv) and execute **only that single task**.

### Selecting a Curriculum Batch & Executing One Part
1. Look up the batch in [`batches/README.md`](batches/README.md) (or [`batches/STAGE12.md`](batches/STAGE12.md) for expansion).
2. Open `batches/<source_stem>/PROMPT.md` and `EXECUTION.md`.
3. Read **only** the single target JSON file (`batches/<source_stem>/parts/<PART_ID>.json`) — do not load all 35 batches or `COMPETENCY_MAPPING.csv`.
4. Verify prerequisites against the live codebase (not just `STATE.json`), complete that one part, and stop.

### Verifying Completed Work
- For **planning changes**, run from the repository root:
  ```bash
  python3 docs/mbbs-implementation/batches/scripts/review_plan.py
  python3 docs/mbbs-implementation/batches/scripts/validate_batches.py --run-fixture-tests
  python3 docs/mbbs-implementation/scripts/final_validate.py
  ```
- For **application changes**, run Django checks, migration drift checks, and focused + regression tests in an isolated disposable SQLite (and PostgreSQL where available) environment:
  ```bash
  .venv/bin/python manage.py check
  .venv/bin/python manage.py makemigrations --check --dry-run
  .venv/bin/python manage.py test learning
  ```

### Updating Progress & Resuming Interrupted Work
- Record status, test output, changed files, open questions, and next action in the batch's `EXECUTION.md` and in [`batches/STATE.json`](batches/STATE.json) (task `evidence` and per-part `notes`). **Do not store human notes inside `parts/*.json` or `manifest.json`**, because `generate_batches.py` regenerates those deterministically.
- To resume after an interruption, inspect `STATE.json` and the latest `EXECUTION.md` entry, verify the current Git diff/test state, and continue only the first incomplete part whose prerequisites have passed.

### Handling Blocked Dependencies
- If a prerequisite task, external document, source errata decision, or asset licence is missing: **do not guess or invent data**.
- Leave the blocked item unchecked, record `"status": "blocked"` (or hold notes) with the exact missing prerequisite and owner from [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) or [`batches/SHARED.md`](batches/SHARED.md), and switch only to another eligible task with zero unmet dependencies.

### Finding the Next Eligible Task
- Currently, the **recommended first task** is **`MBBS-004`** ([`prompts/00_baseline.md`](prompts/00_baseline.md)).
- Root tasks with zero dependencies are: `MBBS-001`, `MBBS-002`, `MBBS-004`, `MBBS-005`, `MBBS-009`, `MBBS-035`, `MBBS-036`, `MBBS-038`, `MBBS-039`. Follow the sequence in Section 3 unless explicitly instructed otherwise.
