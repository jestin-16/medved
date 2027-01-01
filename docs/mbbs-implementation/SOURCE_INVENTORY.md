# Source Inventory — MBBS Curriculum Analysis Materials

- **Source Git Branch**: `origin/curriculum-analysis` (commit `ba81f3b`, single commit directly on top of `main` `e7c4434`)
- **Working Tree Impact**: Zero — read-only extraction via `git archive` to conversation scratch directory.
- **Original 690-page PDF (`mbbs_merged.pdf`) in repo?**: **NO.** Verified via workspace scan. (`tmp/curriculum-research/m.pdf` is 2.3 MB / ~62 KB extracted text — KUHS MBBS regulations, NOT the 690-page 2018 MCI/BoG CBME PDF.)
- **Verification Scope**: All counts, codes, tables, and reconciliations are verified **against the extracted Markdown & CSV materials** on `origin/curriculum-analysis` (which `check-log.md` records as visually verified batch-by-batch plus a 30-page random audit with 0 errors).
- **Edition**: *Competency Based Undergraduate Curriculum for the Indian Medical Graduate*, **2018**, MCI / Board of Governors, Volumes I, II & III (Copyright Reg. No. `L-63913/2016`).
- **Distinction from KUHS / Newer NMC**: Do NOT assume every 2018 requirement applies identically to later admission batches (e.g., NMC CBME 2023/2024 updates, Family Adoption Programme, revised phase durations, statutory updates IPC/CrPC→BNS/BNSS, RNTCP→NTEP). MEDVED's existing `learning/curriculum.py` tracks **KUHS 2023 regulations (001)** separately.

## Top-Level Curriculum Files (4 files)

| File | Purpose | Size / Scope |
|---|---|---|
| `MBBS_Curriculum_Analysis.md` | Master summary report of the 2018 PDF extraction | 34,890 bytes, 315 lines |
| `competencies.csv` | Structured core competency export (9 cols, omits Col H/I/J & integration rows) | 692,752 bytes, 2,948 lines (header + 2,947 rows) |
| `coverage.md` | Page-by-page inventory of all 690 PDF pages (all marked `done`) | 61,903 bytes, 726 lines |
| `check-log.md` | Independent QA log across all 35 batches + 30-page random audit | 16,642 bytes, 47 lines |

## Batch Notes Files (`notes/`, 35 files, 690 PDF pages)

| File | Pages | Lines | Bytes | Core Rows | Integ Rows | Topic Banners |
|---|---:|---:|---:|---:|---:|---:|
| `notes/pages-001-020.md` | 20 | 639 | 34,352 | 0 | 0 | 0 |
| `notes/pages-021-040.md` | 20 | 784 | 33,804 | 0 | 0 | 0 |
| `notes/pages-041-060.md` | 20 | 414 | 47,690 | 184 | 0 | 28 |
| `notes/pages-061-080.md` | 20 | 441 | 51,800 | 201 | 0 | 49 |
| `notes/pages-081-100.md` | 20 | 410 | 50,441 | 102 | 85 | 12 |
| `notes/pages-101-120.md` | 20 | 417 | 53,827 | 59 | 149 | 4 |
| `notes/pages-121-140.md` | 20 | 418 | 47,896 | 100 | 82 | 12 |
| `notes/pages-141-160.md` | 20 | 413 | 57,560 | 74 | 131 | 4 |
| `notes/pages-161-180.md` | 20 | 436 | 57,554 | 154 | 17 | 30 |
| `notes/pages-181-200.md` | 20 | 440 | 60,019 | 27 | 166 | 6 |
| `notes/pages-201-220.md` | 20 | 431 | 55,933 | 54 | 121 | 8 |
| `notes/pages-221-240.md` | 20 | 403 | 55,083 | 55 | 118 | 3 |
| `notes/pages-241-260.md` | 20 | 444 | 51,373 | 107 | 24 | 11 |
| `notes/pages-261-280.md` | 20 | 239 | 11,510 | 0 | 0 | 0 |
| `notes/pages-281-300.md` | 20 | 111 | 7,604 | 0 | 0 | 0 |
| `notes/pages-301-320.md` | 20 | 371 | 44,523 | 107 | 37 | 20 |
| `notes/pages-321-340.md` | 20 | 425 | 58,605 | 161 | 43 | 7 |
| `notes/pages-341-360.md` | 20 | 459 | 63,295 | 226 | 0 | 12 |
| `notes/pages-361-380.md` | 20 | 444 | 62,002 | 119 | 93 | 7 |
| `notes/pages-381-400.md` | 20 | 439 | 63,135 | 0 | 201 | 0 |
| `notes/pages-401-420.md` | 20 | 414 | 52,947 | 78 | 99 | 7 |
| `notes/pages-421-440.md` | 20 | 435 | 55,566 | 203 | 0 | 19 |
| `notes/pages-441-460.md` | 20 | 449 | 54,035 | 172 | 30 | 11 |
| `notes/pages-461-480.md` | 20 | 445 | 58,188 | 112 | 76 | 19 |
| `notes/pages-481-500.md` | 20 | 425 | 50,790 | 97 | 57 | 22 |
| `notes/pages-501-520.md` | 20 | 402 | 23,656 | 24 | 4 | 5 |
| `notes/pages-521-540.md` | 20 | 111 | 7,626 | 0 | 0 | 0 |
| `notes/pages-541-560.md` | 20 | 247 | 26,289 | 71 | 0 | 22 |
| `notes/pages-561-580.md` | 20 | 392 | 52,045 | 61 | 124 | 8 |
| `notes/pages-581-600.md` | 20 | 377 | 47,516 | 60 | 96 | 9 |
| `notes/pages-601-620.md` | 20 | 393 | 51,662 | 110 | 44 | 16 |
| `notes/pages-621-640.md` | 20 | 394 | 52,122 | 92 | 73 | 26 |
| `notes/pages-641-660.md` | 20 | 337 | 43,008 | 39 | 80 | 14 |
| `notes/pages-661-680.md` | 20 | 370 | 42,745 | 75 | 50 | 16 |
| `notes/pages-681-690.md` | 10 | 306 | 16,724 | 23 | 1 | 5 |
| **TOTAL (35 files)** | **690** | **14,075** | **1,602,925** | **2,947** | **2,001** | **412** |

## External Documents Referenced in the 2018 PDF (NOT Present in Source)

1. **Graduate Medical Education Regulations (GMR), 2018** — Only Clauses 2 & 3 appear (PDF pp. 15–21). Phase durations, teaching hours, clinical posting weeks, exam patterns, marks, and pass percentages are **absent**.
2. **Table 11: Certifiable Procedural Skills** (referenced PDF p. 18) — NOT included.
3. **AETCOM Module Booklet** (*Attitude, Ethics & Communication*, referenced on ~50 pages; 84 core rows point to it) — NOT included.
4. **"Document on Integration"** (referenced PDF p. 26) — NOT included.
5. **GMR 1997** (referenced in Preamble, PDF p. 12) — NOT included.
6. **Subject-code legend list** `(see list)` (referenced PDF p. 28 Col A callout) — only present in Volume Contents tables (pp. 9–11).

## Existing MEDVED Sources Inspected (Read-Only)

- `README.md`, `docs/KERALA_CURRICULUM.md`, `docs/STABILIZATION_REPORT.md`, `docs/ANTIGRAVITY.md`
- `config/settings.py`, `config/urls.py`
- `learning/models.py`, `learning/roles.py`, `learning/forms.py`, `learning/curriculum.py`, `learning/kerala.py`, `learning/anatomy.py`, `learning/atlas.py`, `learning/assistant.py`
- `learning/services/{access,analytics,curriculum,offline,resources,scoring,simulations}.py`
- `learning/views/{courses,assessments,dashboards,curriculum}.py`
- `learning/management/commands/{seed_demo,seed_curriculum,seed_kerala}.py`
- `learning/migrations/0008_curriculum_pilot.py`
- `learning/templates/learning/{base,kerala_map}.html`
- `frontend/{viewer,atlas,organ}.js`, `learning/static/learning/models/` (including `ATTRIBUTION.md` and `hra/`)
- `requirements.txt`, `package.json`, read-only SQLite counts, test count inventory (56 test methods across 9 test modules).
