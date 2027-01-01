# B18 — Execution Checklist (`notes/pages-341-360.md`, PDF pp. 341–360)

- **Source**: `notes/pages-341-360.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `IM`
- **Totals**: **226** owning rows | **0** cross-listings | **16** executable part(s)
- **Adjacent batches**: prev=B17, next=B19
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B18-01` | `owning_competencies` | 341–341 | 6 | 0 | `pending` | — |
| `B18-02` | `owning_competencies` | 341–343 | 20 | 0 | `pending` | — |
| `B18-03` | `owning_competencies` | 343–344 | 20 | 0 | `pending` | — |
| `B18-04` | `owning_competencies` | 344–344 | 1 | 0 | `pending` | — |
| `B18-05` | `owning_competencies` | 344–346 | 20 | 0 | `pending` | — |
| `B18-06` | `owning_competencies` | 346–347 | 11 | 0 | `pending` | — |
| `B18-07` | `owning_competencies` | 347–349 | 20 | 0 | `pending` | — |
| `B18-08` | `owning_competencies` | 349–349 | 4 | 0 | `pending` | — |
| `B18-09` | `owning_competencies` | 349–350 | 15 | 0 | `pending` | — |
| `B18-10` | `owning_competencies` | 351–352 | 19 | 0 | `pending` | — |
| `B18-11` | `owning_competencies` | 352–354 | 15 | 0 | `pending` | — |
| `B18-12` | `owning_competencies` | 354–355 | 18 | 0 | `pending` | — |
| `B18-13` | `owning_competencies` | 355–357 | 17 | 0 | `pending` | — |
| `B18-14` | `owning_competencies` | 357–358 | 14 | 0 | `pending` | — |
| `B18-15` | `owning_competencies` | 358–360 | 17 | 0 | `pending` | — |
| `B18-16` | `owning_competencies` | 360–360 | 9 | 0 | `pending` | — |

---
## Part `B18-01` — IM owning: Rheumatologic problems (6 rows)

- **Data file**: [`parts/B18-01.json`](parts/B18-01.json)
- **PDF pages**: 341–341 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Same topics in other batches** B17. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Rheumatologic problems** (IM7.22, IM7.23, IM7.24, IM7.25, IM7.26, IM7.27) — evaluate Role-play prep script + AETCOM scenario / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `IM7.22`, `IM7.23`, `IM7.24`, `IM7.25`, `IM7.26`, `IM7.27` (6 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-01.json` owning rows (6) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-01` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-02` — IM owning: Hypertension (20 rows)

- **Data file**: [`parts/B18-02.json`](parts/B18-02.json)
- **PDF pages**: 341–343 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: IM#8 Hypertension (p.341)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Hypertension** (IM8.1, IM8.2, IM8.3, IM8.4, IM8.5, IM8.6, IM8.7, IM8.8, IM8.9, IM8.10, IM8.11, IM8.12, IM8.13, IM8.14, IM8.15, IM8.16, IM8.17, IM8.18, IM8.19, IM8.20) — evaluate Worked example + numeric/plot check / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / ECG strip trainer + clinical vignette / Role-play prep script + AETCOM scenario / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- **Codes**: `IM8.1`, `IM8.2`, `IM8.3`, `IM8.4`, `IM8.5`, `IM8.6`, `IM8.7`, `IM8.8`, `IM8.9`, `IM8.10`, `IM8.11`, `IM8.12`, `IM8.13`, `IM8.14`, `IM8.15`, `IM8.16`, `IM8.17`, `IM8.18`, `IM8.19`, `IM8.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-02` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-03` — IM owning: Anemia (20 rows)

- **Data file**: [`parts/B18-03.json`](parts/B18-03.json)
- **PDF pages**: 343–344 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`, `NONSTANDARD_CORE`
- **Topic starts**: IM#9 Anemia (p.343)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anemia** (IM9.1, IM9.2, IM9.3, IM9.4, IM9.5, IM9.6, IM9.7, IM9.8, IM9.9, IM9.10, IM9.11, IM9.12, IM9.13, IM9.14, IM9.15, IM9.16, IM9.17, IM9.18, IM9.19, IM9.20) — evaluate Micro-lesson + retrieval-practice MCQ / Worked example + numeric/plot check / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Guided annotated slide + OSPE spotter / Drug table + rubric-checked exercise / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM9.1`, `IM9.2`, `IM9.3`, `IM9.4`, `IM9.5`, `IM9.6`, `IM9.7`, `IM9.8`, `IM9.9`, `IM9.10`, `IM9.11`, `IM9.12`, `IM9.13`, `IM9.14`, `IM9.15`, `IM9.16`, `IM9.17`, `IM9.18`, `IM9.19`, `IM9.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-03` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-04` — IM owning: Anemia (1 row) [cont.]

- **Data file**: [`parts/B18-04.json`](parts/B18-04.json)
- **PDF pages**: 344–344 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B18-03` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anemia** (IM9.21) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `IM9.21` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-04.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-04` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-05` — IM owning: Acute Kidney Injury and Chronic renal failure (20 rows)

- **Data file**: [`parts/B18-05.json`](parts/B18-05.json)
- **PDF pages**: 344–346 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: IM#10 Acute Kidney Injury and Chronic renal failure (p.344)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Acute Kidney Injury and Chronic renal failure** (IM10.1, IM10.2, IM10.3, IM10.4, IM10.5, IM10.6, IM10.7, IM10.8, IM10.9, IM10.10, IM10.11, IM10.12, IM10.13, IM10.14, IM10.15, IM10.16, IM10.17, IM10.18, IM10.19, IM10.20) — evaluate Micro-lesson + retrieval-practice MCQ / Comparison table + spaced-repetition MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / ECG strip trainer + clinical vignette / Image spotter + plane-correlated explanation / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- **Codes**: `IM10.1`, `IM10.2`, `IM10.3`, `IM10.4`, `IM10.5`, `IM10.6`, `IM10.7`, `IM10.8`, `IM10.9`, `IM10.10`, `IM10.11`, `IM10.12`, `IM10.13`, `IM10.14`, `IM10.15`, `IM10.16`, `IM10.17`, `IM10.18`, `IM10.19`, `IM10.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-05.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-05` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-06` — IM owning: Acute Kidney Injury and Chronic renal failure (11 rows) [cont.]

- **Data file**: [`parts/B18-06.json`](parts/B18-06.json)
- **PDF pages**: 346–347 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`, `LEVEL_P_NO_CERT_COUNT`
- **Continuation**: from=`B18-05` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Acute Kidney Injury and Chronic renal failure** (IM10.21, IM10.22, IM10.23, IM10.24, IM10.25, IM10.26, IM10.27, IM10.28, IM10.29, IM10.30, IM10.31) — evaluate Pre-lab brief + supervised logbook entry / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario / Text lesson + visual + formative quiz / Drug table + rubric-checked exercise / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM10.21`, `IM10.22`, `IM10.23`, `IM10.24`, `IM10.25`, `IM10.26`, `IM10.27`, `IM10.28`, `IM10.29`, `IM10.30`, `IM10.31` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-06.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-06` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-07` — IM owning: Diabetes Mellitus (20 rows)

- **Data file**: [`parts/B18-07.json`](parts/B18-07.json)
- **PDF pages**: 347–349 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-19, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: IM#11 Diabetes Mellitus (p.347)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diabetes Mellitus** (IM11.1, IM11.2, IM11.3, IM11.4, IM11.5, IM11.6, IM11.7, IM11.8, IM11.9, IM11.10, IM11.11, IM11.12, IM11.13, IM11.14, IM11.15, IM11.16, IM11.17, IM11.18, IM11.19, IM11.20) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / ECG strip trainer + clinical vignette / Pre-lab brief + supervised logbook entry / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM11.1`, `IM11.2`, `IM11.3`, `IM11.4`, `IM11.5`, `IM11.6`, `IM11.7`, `IM11.8`, `IM11.9`, `IM11.10`, `IM11.11`, `IM11.12`, `IM11.13`, `IM11.14`, `IM11.15`, `IM11.16`, `IM11.17`, `IM11.18`, `IM11.19`, `IM11.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-07.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-07` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-08` — IM owning: Diabetes Mellitus (4 rows) [cont.]

- **Data file**: [`parts/B18-08.json`](parts/B18-08.json)
- **PDF pages**: 349–349 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B18-07` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diabetes Mellitus** (IM11.21, IM11.22, IM11.23, IM11.24) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM11.21`, `IM11.22`, `IM11.23`, `IM11.24` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-08.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-08` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-09` — IM owning: Thyroid dysfunction (15 rows)

- **Data file**: [`parts/B18-09.json`](parts/B18-09.json)
- **PDF pages**: 349–350 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#12 Thyroid dysfunction (p.349)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Thyroid dysfunction** (IM12.1, IM12.2, IM12.3, IM12.4, IM12.5, IM12.6, IM12.7, IM12.8, IM12.9, IM12.10, IM12.11, IM12.12, IM12.13, IM12.14, IM12.15) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / ECG strip trainer + clinical vignette / Case-linked lab worksheet + MCQ/SAQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM12.1`, `IM12.2`, `IM12.3`, `IM12.4`, `IM12.5`, `IM12.6`, `IM12.7`, `IM12.8`, `IM12.9`, `IM12.10`, `IM12.11`, `IM12.12`, `IM12.13`, `IM12.14`, `IM12.15` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-09.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-09` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-10` — IM owning: Common malignancies (19 rows)

- **Data file**: [`parts/B18-10.json`](parts/B18-10.json)
- **PDF pages**: 351–352 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: IM#13 Common malignancies (p.351)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Common malignancies** (IM13.1, IM13.2, IM13.3, IM13.4, IM13.5, IM13.6, IM13.7, IM13.8, IM13.9, IM13.10, IM13.11, IM13.12, IM13.13, IM13.14, IM13.15, IM13.16, IM13.17, IM13.18, IM13.19) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Guided annotated slide + OSPE spotter / Case-linked lab worksheet + MCQ/SAQ / Image spotter + plane-correlated explanation / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM13.1`, `IM13.2`, `IM13.3`, `IM13.4`, `IM13.5`, `IM13.6`, `IM13.7`, `IM13.8`, `IM13.9`, `IM13.10`, `IM13.11`, `IM13.12`, `IM13.13`, `IM13.14`, `IM13.15`, `IM13.16`, `IM13.17`, `IM13.18`, `IM13.19` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-10.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-10` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-11` — IM owning: Obesity (15 rows)

- **Data file**: [`parts/B18-11.json`](parts/B18-11.json)
- **PDF pages**: 352–354 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: IM#14 Obesity (p.352)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Obesity** (IM14.1, IM14.2, IM14.3, IM14.4, IM14.5, IM14.6, IM14.7, IM14.8, IM14.9, IM14.10, IM14.11, IM14.12, IM14.13, IM14.14, IM14.15) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Worked example + numeric/plot check / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM14.1`, `IM14.2`, `IM14.3`, `IM14.4`, `IM14.5`, `IM14.6`, `IM14.7`, `IM14.8`, `IM14.9`, `IM14.10`, `IM14.11`, `IM14.12`, `IM14.13`, `IM14.14`, `IM14.15` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-11.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-11` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-12` — IM owning: GI bleeding (18 rows)

- **Data file**: [`parts/B18-12.json`](parts/B18-12.json)
- **PDF pages**: 354–355 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `BLANK_ASSESS`, `EDITION_CHECK`
- **Topic starts**: IM#15 GI bleeding (p.354)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **GI bleeding** (IM15.1, IM15.2, IM15.3, IM15.4, IM15.5, IM15.6, IM15.7, IM15.8, IM15.9, IM15.10, IM15.11, IM15.12, IM15.13, IM15.14, IM15.15, IM15.16, IM15.17, IM15.18) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `IM15.1`, `IM15.2`, `IM15.3`, `IM15.4`, `IM15.5`, `IM15.6`, `IM15.7`, `IM15.8`, `IM15.9`, `IM15.10`, `IM15.11`, `IM15.12`, `IM15.13`, `IM15.14`, `IM15.15`, `IM15.16`, `IM15.17`, `IM15.18` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-12.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-12` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-13` — IM owning: Diarrheal disorder (17 rows)

- **Data file**: [`parts/B18-13.json`](parts/B18-13.json)
- **PDF pages**: 355–357 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: IM#16 Diarrheal disorder (p.355)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diarrheal disorder** (IM16.1, IM16.2, IM16.3, IM16.4, IM16.5, IM16.6, IM16.7, IM16.8, IM16.9, IM16.10, IM16.11, IM16.12, IM16.13, IM16.14, IM16.15, IM16.16, IM16.17) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM16.1`, `IM16.2`, `IM16.3`, `IM16.4`, `IM16.5`, `IM16.6`, `IM16.7`, `IM16.8`, `IM16.9`, `IM16.10`, `IM16.11`, `IM16.12`, `IM16.13`, `IM16.14`, `IM16.15`, `IM16.16`, `IM16.17` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-13.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-13` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-14` — IM owning: Headache (14 rows)

- **Data file**: [`parts/B18-14.json`](parts/B18-14.json)
- **PDF pages**: 357–358 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#17 Headache (p.357)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Headache** (IM17.1, IM17.2, IM17.3, IM17.4, IM17.5, IM17.6, IM17.7, IM17.8, IM17.9, IM17.10, IM17.11, IM17.12, IM17.13, IM17.14) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Comparison table + spaced-repetition MCQ / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Drug table + rubric-checked exercise / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM17.1`, `IM17.2`, `IM17.3`, `IM17.4`, `IM17.5`, `IM17.6`, `IM17.7`, `IM17.8`, `IM17.9`, `IM17.10`, `IM17.11`, `IM17.12`, `IM17.13`, `IM17.14` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-14.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-14` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-15` — IM owning: Cerebrovascular accident (17 rows)

- **Data file**: [`parts/B18-15.json`](parts/B18-15.json)
- **PDF pages**: 358–360 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#18 Cerebrovascular accident (p.358)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Cerebrovascular accident** (IM18.1, IM18.2, IM18.3, IM18.4, IM18.5, IM18.6, IM18.7, IM18.8, IM18.9, IM18.10, IM18.11, IM18.12, IM18.13, IM18.14, IM18.15, IM18.16, IM18.17) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM18.1`, `IM18.2`, `IM18.3`, `IM18.4`, `IM18.5`, `IM18.6`, `IM18.7`, `IM18.8`, `IM18.9`, `IM18.10`, `IM18.11`, `IM18.12`, `IM18.13`, `IM18.14`, `IM18.15`, `IM18.16`, `IM18.17` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-15.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-15` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B18-16` — IM owning: Movement disorders (9 rows)

- **Data file**: [`parts/B18-16.json`](parts/B18-16.json)
- **PDF pages**: 360–360 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#19 Movement disorders (p.360)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Movement disorders** (IM19.1, IM19.2, IM19.3, IM19.4, IM19.5, IM19.6, IM19.7, IM19.8, IM19.9) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `IM19.1`, `IM19.2`, `IM19.3`, `IM19.4`, `IM19.5`, `IM19.6`, `IM19.7`, `IM19.8`, `IM19.9` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B18-16.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B18-16` (keep status=`draft`)
- [ ] Record `AssetAttribution` licence/consent entries before publishing any media

**Faculty Approval (Separate Gate — Never Auto-Checked)**
- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`
- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)

**Acceptance Criteria & Rollback**
- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits
- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.
