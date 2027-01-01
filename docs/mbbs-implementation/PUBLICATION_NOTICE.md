# Publication & Redistribution Notice (`mbbs-implementation-planning-public`)

> **Why this branch exists**: The GitHub repository `https://github.com/jestin-16/medved.git` is **public**. The 2018 MCI/BoG *Competency Based Undergraduate Curriculum for the Indian Medical Graduate* (Volumes I–III, Copyright Registration No. `L-63913/2016`) explicitly states on PDF p. 8 (printed p. 7) that reproducing any part of the document in any form requires prior written permission from the competent authorities of the Medical Council of India (now NMC).
>
> Existing public availability of extracted notes on `origin/curriculum-analysis` (`ba81f3b47e5b18d52f650210091ea06283251d2e`) does **not** establish redistribution permission. Until written permission is confirmed, this public-safe branch omits files containing verbatim extracted curriculum text, tables, topic lists, or quotes.

## What Is Included Here (164 Original MEDVED Files + This Notice)

- Original MEDVED architecture, database design, gap analysis, roadmap, UX/faculty/assessment/testing/risk specs (`00_EXECUTIVE_SUMMARY.md`–`18_FINAL_COVERAGE_REPORT.md`, `START_HERE.md`, `DELIVERY_PLAN.md`, `FINAL_READINESS_REPORT.md`, `OPEN_QUESTIONS.md`, `PROGRESS.md`, `README.md`, `SOURCE_INVENTORY.md`, `ANALYSIS_STATE.json`).
- Original MEDVED CSVs without verbatim third-party curriculum text: `ASSET_REQUIREMENTS.csv`, `FEATURE_MATRIX.csv`, `IMPLEMENTATION_TASKS.csv`, `batches/INDEX.csv`, `batches/TASK_MAP.csv`.
- Original MEDVED prompts and checklists: 12 shared prompts (`prompts/`), 35 batch prompts (`batches/pages-*/PROMPT.md`), 35 batch execution checklists (`batches/pages-*/EXECUTION.md`), 35 structural manifests (`batches/pages-*/manifest.json`), `batches/SHARED.md`, `batches/STAGE12.md`, `batches/STATE.json`, `batches/VALIDATION.md`, `batches/README.md`, and `docs/ANTIGRAVITY_MBBS_BATCHES.md`.
- Aggregate non-verbatim stats/index JSONs: `analysis/file_stats.json`, `analysis/mapping_summary.json`, `analysis/pages_index.json`.
- Reproducible generator and validator scripts (`scripts/`, `batches/scripts/`).
- Two single-line verbatim wording quotes in `07_STUDENT_EXPERIENCE.md` (`AN44.1` wireframe example) and `DELIVERY_PLAN.md` (`AN1.1` walkthrough row) have been replaced with paraphrased summaries and code/page references only.

## Excluded Files (323 Files — Preserved on Local Branch `mbbs-implementation-planning`)

These files are **excluded from this branch and its Git history** because they contain verbatim extracted text, topic tables, or table columns from the copyrighted MCI/BoG 2018 CBME document:

| Path / Pattern | Count | Reason |
| --- | ---: | --- |
| `docs/mbbs-implementation/COMPETENCY_MAPPING.csv` | 1 | Contains full `competency_description`, `topic`, T-L, assessment, and integration columns for all 2,947 records |
| `docs/mbbs-implementation/analysis/core_competencies_full.json` | 1 | Full extracted text of all 2,947 owning competency rows |
| `docs/mbbs-implementation/analysis/integration_rows_full.json` | 1 | Full extracted text of all 2,001 cross-subject integration rows |
| `docs/mbbs-implementation/analysis/topics_full.json` | 1 | All 412 extracted verbatim topic titles |
| `docs/mbbs-implementation/analysis/subject_stats.json` | 1 | Embeds verbatim topic titles and top T-L/assessment method strings |
| `docs/mbbs-implementation/analysis/validation_audit.json` | 1 | Embeds 44 verbatim competency wording sample diffs |
| `docs/mbbs-implementation/analysis/parser_anomalies.json` | 1 | Embeds verbatim legend/footnote table rows from the PDF |
| `docs/mbbs-implementation/subjects/*.md` | 23 | Embeds full topic tables, verbatim T-L/assessment lists, and representative verbatim competency outcomes |
| `docs/mbbs-implementation/batches/pages-*/parts/*.json` | 293 | 285 files contain verbatim competency/integration wording; `B02-03.json` contains a verbatim excerpt; all 293 omitted together for consistency |
| **Total excluded** | **323** | |

## Local Dependency Requirements

1. **Validators & generators**: Running `review_plan.py`, `validate_batches.py --run-fixture-tests`, `final_validate.py`, `generate_data_and_subjects.py`, or `generate_batches.py` requires the excluded files listed above (available on the local-only `mbbs-implementation-planning` branch, verified clean at commit `044efc43f8410c2698c2ccc4f0d2d8c9aff3ac03`).
2. **Broken relative links on this branch**: Relative Markdown links in this branch that point to `COMPETENCY_MAPPING.csv`, `subjects/*.md`, `batches/pages-*/parts/*.json`, or excluded `analysis/*.json` files intentionally resolve only when paired with the complete local `mbbs-implementation-planning` package or an authorised local copy of the official curriculum data.
3. **Executing curriculum content/import tasks (`MBBS-015`–`018`, `MBBS-028`–`032`, `MBBS-053`–`057`)**: Requires the complete local `mbbs-implementation-planning` branch (or independently authorised institutional curriculum files).
4. **Executing `MBBS-004` (Baseline)**: Can run directly using this branch plus the live MEDVED codebase.
5. **Existing remote branch notice**: `origin/curriculum-analysis` (`ba81f3b47e5b18d52f650210091ea06283251d2e`) was **not** modified by this delivery. The repository owner should separately review whether that branch should remain public or be removed/privatized pending copyright clearance.
