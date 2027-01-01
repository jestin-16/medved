# B17 — Execution Checklist (`notes/pages-321-340.md`, PDF pp. 321–340)

- **Source**: `notes/pages-321-340.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `CM`, `IM`
- **Totals**: **161** owning rows | **43** cross-listings | **14** executable part(s)
- **Adjacent batches**: prev=B16, next=B18
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B17-01` | `owning_competencies` | 326–328 | 20 | 0 | `pending` | — |
| `B17-02` | `owning_competencies` | 328–329 | 10 | 0 | `pending` | — |
| `B17-03` | `owning_competencies` | 329–330 | 20 | 0 | `pending` | — |
| `B17-04` | `owning_competencies` | 330–331 | 4 | 0 | `pending` | — |
| `B17-05` | `owning_competencies` | 331–332 | 19 | 0 | `pending` | — |
| `B17-06` | `owning_competencies` | 333–335 | 20 | 0 | `pending` | — |
| `B17-07` | `owning_competencies` | 335–335 | 6 | 0 | `pending` | — |
| `B17-08` | `owning_competencies` | 335–337 | 18 | 0 | `pending` | — |
| `B17-09` | `owning_competencies` | 337–339 | 20 | 0 | `pending` | — |
| `B17-10` | `owning_competencies` | 339–339 | 3 | 0 | `pending` | — |
| `B17-11` | `owning_competencies` | 339–340 | 20 | 0 | `pending` | — |
| `B17-12` | `owning_competencies` | 340–340 | 1 | 0 | `pending` | — |
| `B17-13` | `integration_cross_listings` | 321–323 | 0 | 30 | `pending` | — |
| `B17-14` | `integration_cross_listings` | 323–324 | 0 | 13 | `pending` | — |

---
## Part `B17-01` — IM owning: Heart Failure (20 rows)

- **Data file**: [`parts/B17-01.json`](parts/B17-01.json)
- **PDF pages**: 326–328 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-19, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Heart & Lung Auscultation Audio Pack; Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: IM#1 Heart Failure (p.326)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Heart Failure** (IM1.1, IM1.2, IM1.3, IM1.4, IM1.5, IM1.6, IM1.7, IM1.8, IM1.9, IM1.10, IM1.11, IM1.12, IM1.13, IM1.14, IM1.15, IM1.16, IM1.17, IM1.18, IM1.19, IM1.20) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / ECG strip trainer + clinical vignette / Pre-lab brief + supervised logbook entry / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `IM1.1`, `IM1.2`, `IM1.3`, `IM1.4`, `IM1.5`, `IM1.6`, `IM1.7`, `IM1.8`, `IM1.9`, `IM1.10`, `IM1.11`, `IM1.12`, `IM1.13`, `IM1.14`, `IM1.15`, `IM1.16`, `IM1.17`, `IM1.18`, `IM1.19`, `IM1.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-01.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-01` (keep status=`draft`)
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
## Part `B17-02` — IM owning: Heart Failure (10 rows) [cont.]

- **Data file**: [`parts/B17-02.json`](parts/B17-02.json)
- **PDF pages**: 328–329 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B17-01` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Heart Failure** (IM1.21, IM1.22, IM1.23, IM1.24, IM1.25, IM1.26, IM1.27, IM1.28, IM1.29, IM1.30) — evaluate Worked example + numeric/plot check / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM1.21`, `IM1.22`, `IM1.23`, `IM1.24`, `IM1.25`, `IM1.26`, `IM1.27`, `IM1.28`, `IM1.29`, `IM1.30` (10 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-02.json` owning rows (10) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-02` (keep status=`draft`)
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
## Part `B17-03` — IM owning: Acute Myocardial Infarction/ IHD (20 rows)

- **Data file**: [`parts/B17-03.json`](parts/B17-03.json)
- **PDF pages**: 329–330 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-19, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: IM#2 Acute Myocardial Infarction/ IHD (p.329)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Acute Myocardial Infarction/ IHD** (IM2.1, IM2.2, IM2.3, IM2.4, IM2.5, IM2.6, IM2.7, IM2.8, IM2.9, IM2.10, IM2.11, IM2.12, IM2.13, IM2.14, IM2.15, IM2.16, IM2.17, IM2.18, IM2.19, IM2.20) — evaluate Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Pre-lab brief + supervised logbook entry / Image spotter + plane-correlated explanation / Text lesson + visual + formative quiz / Interactive graph exercise + MCQ/SAQ / Drug table + rubric-checked exercise / ECG strip trainer + clinical vignette. Record reuse, draft or hold for each code.
- **Codes**: `IM2.1`, `IM2.2`, `IM2.3`, `IM2.4`, `IM2.5`, `IM2.6`, `IM2.7`, `IM2.8`, `IM2.9`, `IM2.10`, `IM2.11`, `IM2.12`, `IM2.13`, `IM2.14`, `IM2.15`, `IM2.16`, `IM2.17`, `IM2.18`, `IM2.19`, `IM2.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-03` (keep status=`draft`)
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
## Part `B17-04` — IM owning: Acute Myocardial Infarction/ IHD (4 rows) [cont.]

- **Data file**: [`parts/B17-04.json`](parts/B17-04.json)
- **PDF pages**: 330–331 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`
- **Continuation**: from=`B17-03` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Acute Myocardial Infarction/ IHD** (IM2.21, IM2.22, IM2.23, IM2.24) — evaluate Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM2.21`, `IM2.22`, `IM2.23`, `IM2.24` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-04.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-04` (keep status=`draft`)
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
## Part `B17-05` — IM owning: Pneumonia (19 rows)

- **Data file**: [`parts/B17-05.json`](parts/B17-05.json)
- **PDF pages**: 331–332 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: IM#3 Pneumonia (p.331)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pneumonia** (IM3.1, IM3.2, IM3.3, IM3.4, IM3.5, IM3.6, IM3.7, IM3.8, IM3.9, IM3.10, IM3.11, IM3.12, IM3.13, IM3.14, IM3.15, IM3.16, IM3.17, IM3.18, IM3.19) — evaluate Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Guided annotated slide + OSPE spotter / Interactive graph exercise + MCQ/SAQ / Case-linked lab worksheet + MCQ/SAQ / Text lesson + visual + formative quiz / Drug table + rubric-checked exercise / Pre-lab brief + supervised logbook entry / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM3.1`, `IM3.2`, `IM3.3`, `IM3.4`, `IM3.5`, `IM3.6`, `IM3.7`, `IM3.8`, `IM3.9`, `IM3.10`, `IM3.11`, `IM3.12`, `IM3.13`, `IM3.14`, `IM3.15`, `IM3.16`, `IM3.17`, `IM3.18`, `IM3.19` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-05.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-05` (keep status=`draft`)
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
## Part `B17-06` — IM owning: Fever and febrile syndromes (20 rows)

- **Data file**: [`parts/B17-06.json`](parts/B17-06.json)
- **PDF pages**: 333–335 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#4 Fever and febrile syndromes (p.332)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Fever and febrile syndromes** (IM4.1, IM4.2, IM4.3, IM4.4, IM4.5, IM4.6, IM4.7, IM4.8, IM4.9, IM4.10, IM4.11, IM4.12, IM4.13, IM4.14, IM4.15, IM4.16, IM4.17, IM4.18, IM4.19, IM4.20) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `IM4.1`, `IM4.2`, `IM4.3`, `IM4.4`, `IM4.5`, `IM4.6`, `IM4.7`, `IM4.8`, `IM4.9`, `IM4.10`, `IM4.11`, `IM4.12`, `IM4.13`, `IM4.14`, `IM4.15`, `IM4.16`, `IM4.17`, `IM4.18`, `IM4.19`, `IM4.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-06.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-06` (keep status=`draft`)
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
## Part `B17-07` — IM owning: Fever and febrile syndromes (6 rows) [cont.]

- **Data file**: [`parts/B17-07.json`](parts/B17-07.json)
- **PDF pages**: 335–335 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Continuation**: from=`B17-06` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Fever and febrile syndromes** (IM4.21, IM4.22, IM4.23, IM4.24, IM4.25, IM4.26) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Drug table + rubric-checked exercise / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM4.21`, `IM4.22`, `IM4.23`, `IM4.24`, `IM4.25`, `IM4.26` (6 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-07.json` owning rows (6) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-07` (keep status=`draft`)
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
## Part `B17-08` — IM owning: Liver disease (18 rows)

- **Data file**: [`parts/B17-08.json`](parts/B17-08.json)
- **PDF pages**: 335–337 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#5 Liver disease (p.335)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Liver disease** (IM5.1, IM5.2, IM5.3, IM5.4, IM5.5, IM5.6, IM5.7, IM5.8, IM5.9, IM5.10, IM5.11, IM5.12, IM5.13, IM5.14, IM5.15, IM5.16, IM5.17, IM5.18) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Image spotter + plane-correlated explanation / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM5.1`, `IM5.2`, `IM5.3`, `IM5.4`, `IM5.5`, `IM5.6`, `IM5.7`, `IM5.8`, `IM5.9`, `IM5.10`, `IM5.11`, `IM5.12`, `IM5.13`, `IM5.14`, `IM5.15`, `IM5.16`, `IM5.17`, `IM5.18` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-08.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-08` (keep status=`draft`)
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
## Part `B17-09` — IM owning: HIV (20 rows)

- **Data file**: [`parts/B17-09.json`](parts/B17-09.json)
- **PDF pages**: 337–339 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: IM#6 HIV (p.337)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **HIV** (IM6.1, IM6.2, IM6.3, IM6.4, IM6.5, IM6.6, IM6.7, IM6.8, IM6.9, IM6.10, IM6.11, IM6.12, IM6.13, IM6.14, IM6.15, IM6.16, IM6.17, IM6.18, IM6.19, IM6.20) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Image spotter + plane-correlated explanation / Interactive graph exercise + MCQ/SAQ / Pre-lab brief + supervised logbook entry / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM6.1`, `IM6.2`, `IM6.3`, `IM6.4`, `IM6.5`, `IM6.6`, `IM6.7`, `IM6.8`, `IM6.9`, `IM6.10`, `IM6.11`, `IM6.12`, `IM6.13`, `IM6.14`, `IM6.15`, `IM6.16`, `IM6.17`, `IM6.18`, `IM6.19`, `IM6.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-09.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-09` (keep status=`draft`)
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
## Part `B17-10` — IM owning: HIV (3 rows) [cont.]

- **Data file**: [`parts/B17-10.json`](parts/B17-10.json)
- **PDF pages**: 339–339 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Continuation**: from=`B17-09` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **HIV** (IM6.21, IM6.22, IM6.23) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM6.21`, `IM6.22`, `IM6.23` (3 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-10.json` owning rows (3) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-10` (keep status=`draft`)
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
## Part `B17-11` — IM owning: Rheumatologic problems (20 rows)

- **Data file**: [`parts/B17-11.json`](parts/B17-11.json)
- **PDF pages**: 339–340 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Same topics in other batches** B18. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#7 Rheumatologic problems (p.339)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Rheumatologic problems** (IM7.1, IM7.2, IM7.3, IM7.4, IM7.5, IM7.6, IM7.7, IM7.8, IM7.9, IM7.10, IM7.11, IM7.12, IM7.13, IM7.14, IM7.15, IM7.16, IM7.17, IM7.18, IM7.19, IM7.20) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Micro-lesson + retrieval-practice MCQ / Image spotter + plane-correlated explanation / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM7.1`, `IM7.2`, `IM7.3`, `IM7.4`, `IM7.5`, `IM7.6`, `IM7.7`, `IM7.8`, `IM7.9`, `IM7.10`, `IM7.11`, `IM7.12`, `IM7.13`, `IM7.14`, `IM7.15`, `IM7.16`, `IM7.17`, `IM7.18`, `IM7.19`, `IM7.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-11.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-11` (keep status=`draft`)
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
## Part `B17-12` — IM owning: Rheumatologic problems (1 row) [cont.]

- **Data file**: [`parts/B17-12.json`](parts/B17-12.json)
- **PDF pages**: 340–340 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Same topics in other batches** B18. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B17-11` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Rheumatologic problems** (IM7.21) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM7.21` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B17-12.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B17-12` (keep status=`draft`)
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
## Part `B17-13` — CM integration links (30 cross-listings, pp. 321–323)

- **Data file**: [`parts/B17-13.json`](parts/B17-13.json)
- **PDF pages**: 321–323 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Continuation**: from=`None` | continues_next=`True`

- **Expected results** 30 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 30 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
- [ ] Do NOT create duplicate `Competency` owning rows for cross-listings
- [ ] Keep any `audit_only_duplicate` (e.g. `IM6.13` 2nd occurrence) or `unresolved_hold` rows out of active relationship creation and logged cleanly
- [ ] Verify bidirectional Harden integration panel renders without N+1 queries

**Faculty Approval**
- [ ] Confirm any flagged/unresolved cross-list code before promoting to active link

**Acceptance Criteria & Rollback**
- [ ] Exact effective-link vs audit-row counts reconciled in import log
- [ ] Rollback: discard test fixtures. For a faulty link isolate the exact import ID and relation, never a page range

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B17-14` — CM integration links (13 cross-listings, pp. 323–324)

- **Data file**: [`parts/B17-14.json`](parts/B17-14.json)
- **PDF pages**: 323–324 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Continuation**: from=`B17-13` | continues_next=`False`

- **Expected results** 13 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 13 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
- [ ] Do NOT create duplicate `Competency` owning rows for cross-listings
- [ ] Keep any `audit_only_duplicate` (e.g. `IM6.13` 2nd occurrence) or `unresolved_hold` rows out of active relationship creation and logged cleanly
- [ ] Verify bidirectional Harden integration panel renders without N+1 queries

**Faculty Approval**
- [ ] Confirm any flagged/unresolved cross-list code before promoting to active link

**Acceptance Criteria & Rollback**
- [ ] Exact effective-link vs audit-row counts reconciled in import log
- [ ] Rollback: discard test fixtures. For a faulty link isolate the exact import ID and relation, never a page range

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.
