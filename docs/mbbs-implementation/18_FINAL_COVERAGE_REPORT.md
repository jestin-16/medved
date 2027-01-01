# 18 — Final Coverage & Phase 15 Audit Report

> Generated after executing `scripts/parse_and_audit.py`, `scripts/generate_data_and_subjects.py`, and `scripts/final_validate.py`.

## 1. Exact Coverage Statistics

| Audit Item | Target | Verified Actual | Status |
|---|---:|---:|---|
| Source files analysed (`origin/curriculum-analysis`) | 39 | **39** (4 top-level + 35 notes) | **100%** |
| PDF pages accounted for | 690 | **690 / 690** (missing: 0, dup: 0) | **100%** |
| Volumes covered | 3 | **3** (Vols I, II, III) | **100%** |
| Subjects analysed & documented | 23 | **23 / 23** individual blueprints | **100%** |
| Topics extracted & reconciled | 412 | **412 / 412** | **100%** |
| Owning records extracted (MD vs CSV) | 2,947 | **2,947 / 2,947** (0 missing, 0 dup) | **100%** |
| Non-topic field diffs (CSV vs MD notes) | 0 | **0** | **100%** |
| Owning records mapped in `COMPETENCY_MAPPING.csv` | 2,947 | **2,947** (36 cols, **99** distinct recommendation patterns) | **100%** |
| Integration cross-listings parsed (non-owning) | 2,001 | **2,001** (1 source dup: `IM6.13` p. 226) | **100%** |
| Certifiable `P` rows (Col H non-NIL) | 54 | **54** (+ **18** `P`-without-Col-H + **4** `SH`-with-Col-H) | **Flagged** |
| AETCOM-linked core rows verified | 84 | **84** (`AN`:1, `AS`:2, `CM`:2, `CT`:2, `FM`:38, `IM`:14, `MI`:1, `OR`:3, `PE`:11, `PS`:2, `RT`:1, `SU`:7) | **100%** |
| Asset packages documented (`ASSET_REQUIREMENTS.csv`) | — | **24** | **Done** |
| Feature matrix rows (`FEATURE_MATRIX.csv`) | — | **24** (`F-01`–`F-24`) | **Done** |
| Implementation stages & tasks | 16 stages | **16 stages, 71 tasks** (`MBBS-001`–`MBBS-071`) | **Done** |
| Standalone AI coding prompts (`prompts/`) | ≥10 | **12** including baseline and academic review. Stage 12 uses [the expansion index](batches/STAGE12.md) | **Done** |

## 2. Phase 15 Checklist Verification

- [x] Every available curriculum source file processed (`39 / 39`).
- [x] Every page range accounted for (`690 / 690`, including blank PDF p. 615).
- [x] Every subject analysed (`23 / 23`) with an individual 22-section blueprint in `subjects/`.
- [x] Every competency accounted for (`2,947 / 2,947`), including `PS5.2`/`PS19.2` truncations and 27 blank/non-standard cells.
- [x] CSV records reconciled with all 35 Markdown notes (`0` missing rows, `0` non-topic diffs; Col H/I/J + integration omissions documented).
- [x] Missing external documents (GMR policy hours/marks, Table 11, AETCOM booklet, Integration doc) clearly separated from verified content.
- [x] Existing MEDVED codebase thoroughly inspected (models, migrations `0001`–`0008`, services, views, URLs, `frontend/`, 3D assets, 56 tests, live DB counts read-only).
- [x] Nursing (`ANAT 105`), KUHS `2023`, BPT `2024–25`, and MLT `2024–25` compatibility preserved.
- [x] Immutable curriculum editions separated (`cbme-2018` vs `kuhs-mbbs-2023`).
- [x] Every major feature has prioritized tasks (`MBBS-001`–`MBBS-071`) with dependencies, effort, rollback, and acceptance criteria.
- [x] Future standalone AI prompts created in `prompts/` so future sessions never need to re-read the 690-page PDF.
- [x] All 4 CSV files parse cleanly with exact column counts; all JSON files valid; all internal Markdown links verified.
- [x] Zero existing application code modified, zero DB mutations, zero migrations run, zero original curriculum files overwritten.

## 3. Clear Separation of Status

1. **Completed & Verified Analysis**: All 39 source files, 690 pages, 412 topics, 2,947 owning records, 2,001 integration rows, MEDVED codebase analysis, architecture, UX, roadmap, 23 subject blueprints, 4 CSVs, and 12 shared prompts plus 35 batch prompts.
2. **Unresolved Source-Extraction / PDF Issues**: Original 690-page PDF not in repo; `PA22.3` & `SU26.2` absent in source PDF; `IM6.13` dup on MI p. 226; `PS5.2` & `PS19.2` truncated; 27 blank/weird core cells; 8 malformed codes; 5 malformed levels.
3. **Work Requiring Academic / Faculty / Legal Verification**: See all 17 items in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) (external booklets, 72 certification-adjacent rows, 2024–2027 statutory/programme updates, third-party media licences, institutional logbook acceptance).
