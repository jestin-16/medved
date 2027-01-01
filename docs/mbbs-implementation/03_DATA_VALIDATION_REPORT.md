# 03 — Independent Data Validation & Reconciliation Report

> **Audit Scope**: Independent Python parsing of **all 35 Markdown note files** (`notes/pages-001-020.md` to `pages-681-690.md`) reconciled against `competencies.csv` (`origin/curriculum-analysis`, commit `ba81f3b`). **Original 690-page PDF was NOT present in the repository**, so verification is against the extracted files (which `check-log.md` records as visually checked across all 35 batches plus a 30-page random audit).

## 1. Reconciliation Totals

| Metric | PDF Stated (pp. 23–25) | `competencies.csv` | Parsed from 35 MD Notes | Result |
|---|---:|---:|---:|---|
| PDF pages covered | 690 | — | **690** (missing: 0, dup: 0) | **PASS** |
| Topics | 412 | — | **412** | **PASS** |
| Core competencies | 2,949 | **2,947** | **2,947** | **PASS (−2 source PDF gaps)** |
| Duplicate core codes | — | **0** | **0** | **PASS** |
| Only in CSV / Only in MD | — | **0** | **0** | **PASS** |
| Non-topic diffs (`wording`, `domain`, `level`, `core`, `page`, `subject`) | — | — | **0** | **PASS** |
| Integration cross-listed rows (hosted) | — | *omitted from CSV* | **2,001** | **PASS (1 source dup)** |
| Certifiable `P` rows (Col H non-NIL) | — | *omitted from CSV* | **54** | **GAP in CSV!** |

## 2. Critical Omissions in `competencies.csv`

`competencies.csv` has only **9 columns** (`code, subject, topic, wording, domain, level, core, methods, page`). It **omits**:
1. **Column H (`Number required to certify P`)** — 54 populated rows completely missing!
2. **Column I (`Vertical Integration`)** — missing from CSV.
3. **Column J (`Horizontal Integration`)** — missing from CSV.
4. **All 2,001 Integration cross-listed rows** — absent from CSV.
5. **Structured split of T-L vs Assessment methods** — concatenated into a single `methods` string.

**Recommendation**: Stage 4's `import_mbbs_curriculum` command MUST ingest from our **10-column validated JSON** ([analysis/core_competencies_full.json](analysis/core_competencies_full.json) + [analysis/integration_rows_full.json](analysis/integration_rows_full.json)), **NOT** from the legacy 9-column `competencies.csv`.

## 3. Source-PDF Defects Confirmed & Preserved Verbatim

### A. Missing Core Competency Numbers (−2 total)
1. **`PA22.3`** (Pathology, PDF pp. 173–174): `Blood banking and transfusion` declares `(07)` but jumps from `PA22.2` to `PA22.4` (**6 actual rows**).
2. **`SU26.2`** (General Surgery, PDF pp. 562–563): `Cardio-thoracic General Surgery` declares `(04)` but jumps from `SU26.1` to `SU26.3` (**3 actual rows**).

### B. Duplicate Integration Row Within Same Host (1)
- **`IM6.13`** appears **twice** on PDF p. 226 inside Microbiology integration (second sits between `IM16.1` and `IM16.8`, likely a source typo for `IM16.3`). Never guess — flag on import.

### C. Truncated / `UNCLEAR` Wording in Source PDF (2)
- **`PS5.2`** (PDF p. 473): ends at `positive sy` (`[UNCLEAR]`).
- **`PS19.2`** (PDF p. 481): ends at `National Menta` (`[UNCLEAR]`).

### D. Certification Column H vs Miller Level Mismatches (NEW Audit Finding!)
- **18 rows** have `Level` containing **`P`** (`P` or `SH/P`) **WITHOUT** any certification count in Column H:
  - `BI`: `BI11.9`, `BI11.10`, `BI11.11`, `BI11.12`, `BI11.13`, `BI11.14`
  - `FM`: `FM14.1` (`SH/P`)
  - `IM`: `IM3.14`, `IM6.14`, `IM8.17`, `IM10.20`, `IM10.21`
  - `CT`: `CT1.7`, `CT1.17`, `CT1.19`
  - `PE`: `PE23.13`, `PE26.13`
  - `SU`: `SU10.4`
- **4 rows** have a non-NIL **Column H count** despite `Level='SH'` (not `P`):
  - `AN25.1` (cert=`1`), `PY5.12` (cert=`1 each x 3`), `BI11.20` (cert=`1`), `BI11.21` (cert=`1`).
- **1 row** has a non-NIL **Column H count** despite **`Core='N'`**:
  - `PE1.7` (cert=`3`, `Core='N'`).
- **Total certification-adjacent union**: `54 + 18 = 72` rows requiring MEU / Table 11 reconciliation.

### E. Blank & Non-Standard Cells
- **Blank `Core` (3)**: `FM2.35` (p. 239), `PE31.4` (p. 452), `OP6.5` (p. 595).
- **Non-standard `Core` (2)**: `IM9.10`=`P` (p. 343), `PE26.13`=`y` (p. 442).
- **Blank `T-L` (2)**: `OG30.2` (p. 627), `RT4.9` (p. 679).
- **Blank `Assessment` (20)**: `IM15.17`, `PE27.28`, `PM3.5`, `PM3.6`, `OG10.1`, `OG10.2`, **all 13 `RD1.1`–`RD1.13`**, `RT4.9`.
- **Malformed codes (8)**: `AN 82.1`, `PA 17.1`, ``PA`18.2``, `FM 2.15`, `CM 20.3`, `CM 20.4`, `PF27.21` (PE), `PE.27.29`.
- **Malformed Levels (5)**: `PH1.51` (`KH/`), `OR11.1` (`K/H`), `EN4.52` (`ENT`), plus spacing variants (`K/KH/ SH`, `K/KH/S H`, `KH / SH`).
- **Topic banner typos**: `CM10` (`competensies`), `PE` (`Numbcompetencies`), `PM` (`Number ocompetencies`, `Lower motor neruon lesion`), `PH` (`KNOWLEDGE: Topic: Pharmacology`).
- **Minor text artifacts**: `MI1.1` (`diseases+A208`), `AN51.2` (`Domain=K`, `Level=SH`), `AN81.3`/`PA21.4`–`PA21.5`/`FM2.33`–`FM2.34` duplicated/garbled wording noted in `MBBS_Curriculum_Analysis.md`.

### F. Automated Parser Checks Summary
- All **16** unclassified table rows in `analysis/parser_anomalies.json` were verified to be repeating legend footnote rows (`Column C: K- Knowledge...` and MI's `*causative agents...` footnote) — **0 lost competency rows**.
- Reproducible script: [scripts/parse_and_audit.py](scripts/parse_and_audit.py). Full raw audit JSON: [analysis/validation_audit.json](analysis/validation_audit.json).
