# B19 — Execution Checklist (`notes/pages-361-380.md`, PDF pp. 361–380)

- **Source**: `notes/pages-361-380.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `IM`
- **Totals**: **119** owning rows | **93** cross-listings | **12** executable part(s)
- **Adjacent batches**: prev=B18, next=B20
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B19-01` | `owning_competencies` | 361–362 | 17 | 0 | `pending` | — |
| `B19-02` | `owning_competencies` | 362–364 | 18 | 0 | `pending` | — |
| `B19-03` | `owning_competencies` | 364–366 | 20 | 0 | `pending` | — |
| `B19-04` | `owning_competencies` | 366–366 | 2 | 0 | `pending` | — |
| `B19-05` | `owning_competencies` | 366–368 | 13 | 0 | `pending` | — |
| `B19-06` | `owning_competencies` | 368–369 | 20 | 0 | `pending` | — |
| `B19-07` | `owning_competencies` | 369–371 | 20 | 0 | `pending` | — |
| `B19-08` | `owning_competencies` | 371–372 | 9 | 0 | `pending` | — |
| `B19-09` | `integration_cross_listings` | 372–374 | 0 | 30 | `pending` | — |
| `B19-10` | `integration_cross_listings` | 375–377 | 0 | 30 | `pending` | — |
| `B19-11` | `integration_cross_listings` | 377–380 | 0 | 30 | `pending` | — |
| `B19-12` | `integration_cross_listings` | 380–380 | 0 | 3 | `pending` | — |

---
## Part `B19-01` — IM owning: Envenomation … (+1 topic(s)) (17 rows)

- **Data file**: [`parts/B19-01.json`](parts/B19-01.json)
- **PDF pages**: 361–362 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: IM#20 Envenomation (p.361); IM#21 Poisoning (p.361)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Envenomation** (IM20.1, IM20.2, IM20.3, IM20.4, IM20.5, IM20.6, IM20.7, IM20.8, IM20.9) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Drug table + rubric-checked exercise / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Poisoning** (IM21.1, IM21.2, IM21.3, IM21.4, IM21.5, IM21.6, IM21.7, IM21.8) — evaluate Case-based branching simulation + MCQ / Drug table + rubric-checked exercise / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM20.1`, `IM20.2`, `IM20.3`, `IM20.4`, `IM20.5`, `IM20.6`, `IM20.7`, `IM20.8`, `IM20.9`, `IM21.1`, `IM21.2`, `IM21.3`, `IM21.4`, `IM21.5`, `IM21.6`, `IM21.7`, `IM21.8` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-01.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-01` (keep status=`draft`)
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
## Part `B19-02` — IM owning: Mineral, Fluid Electrolyte and Acid base Disorder … (+1 topic(s)) (18 rows)

- **Data file**: [`parts/B19-02.json`](parts/B19-02.json)
- **PDF pages**: 362–364 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#22 Mineral, Fluid Electrolyte and Acid base Disorder (p.362); IM#23 Nutritional and Vitamin Deficiencies (p.363)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Mineral, Fluid Electrolyte and Acid base Disorder** (IM22.1, IM22.2, IM22.3, IM22.4, IM22.5, IM22.6, IM22.7, IM22.8, IM22.9, IM22.10, IM22.11, IM22.12, IM22.13) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Interactive graph exercise + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Nutritional and Vitamin Deficiencies** (IM23.1, IM23.2, IM23.3, IM23.4, IM23.5) — evaluate Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `IM22.1`, `IM22.2`, `IM22.3`, `IM22.4`, `IM22.5`, `IM22.6`, `IM22.7`, `IM22.8`, `IM22.9`, `IM22.10`, `IM22.11`, `IM22.12`, `IM22.13`, `IM23.1`, `IM23.2`, `IM23.3`, `IM23.4`, `IM23.5` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-02.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-02` (keep status=`draft`)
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
## Part `B19-03` — IM owning: Geriatrics (20 rows)

- **Data file**: [`parts/B19-03.json`](parts/B19-03.json)
- **PDF pages**: 364–366 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Topic starts**: IM#24 Geriatrics (p.364)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Geriatrics** (IM24.1, IM24.2, IM24.3, IM24.4, IM24.5, IM24.6, IM24.7, IM24.8, IM24.9, IM24.10, IM24.11, IM24.12, IM24.13, IM24.14, IM24.15, IM24.16, IM24.17, IM24.18, IM24.19, IM24.20) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM24.1`, `IM24.2`, `IM24.3`, `IM24.4`, `IM24.5`, `IM24.6`, `IM24.7`, `IM24.8`, `IM24.9`, `IM24.10`, `IM24.11`, `IM24.12`, `IM24.13`, `IM24.14`, `IM24.15`, `IM24.16`, `IM24.17`, `IM24.18`, `IM24.19`, `IM24.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-03` (keep status=`draft`)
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
## Part `B19-04` — IM owning: Geriatrics (2 rows) [cont.]

- **Data file**: [`parts/B19-04.json`](parts/B19-04.json)
- **PDF pages**: 366–366 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Continuation**: from=`B19-03` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Geriatrics** (IM24.21, IM24.22) — evaluate Role-play prep script + AETCOM scenario / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM24.21`, `IM24.22` (2 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-04.json` owning rows (2) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-04` (keep status=`draft`)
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
## Part `B19-05` — IM owning: Miscellaneous Infections (13 rows)

- **Data file**: [`parts/B19-05.json`](parts/B19-05.json)
- **PDF pages**: 366–368 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: IM#25 Miscellaneous Infections (p.366)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Miscellaneous Infections** (IM25.1, IM25.2, IM25.3, IM25.4, IM25.5, IM25.6, IM25.7, IM25.8, IM25.9, IM25.10, IM25.11, IM25.12, IM25.13) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `IM25.1`, `IM25.2`, `IM25.3`, `IM25.4`, `IM25.5`, `IM25.6`, `IM25.7`, `IM25.8`, `IM25.9`, `IM25.10`, `IM25.11`, `IM25.12`, `IM25.13` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-05.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-05` (keep status=`draft`)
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
## Part `B19-06` — IM owning: The role of the physician in the community (20 rows)

- **Data file**: [`parts/B19-06.json`](parts/B19-06.json)
- **PDF pages**: 368–369 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Topic starts**: IM#26 The role of the physician in the community (p.368)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **The role of the physician in the community** (IM26.1, IM26.2, IM26.3, IM26.4, IM26.5, IM26.6, IM26.7, IM26.8, IM26.9, IM26.10, IM26.11, IM26.12, IM26.13, IM26.14, IM26.15, IM26.16, IM26.17, IM26.18, IM26.19, IM26.20) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM26.1`, `IM26.2`, `IM26.3`, `IM26.4`, `IM26.5`, `IM26.6`, `IM26.7`, `IM26.8`, `IM26.9`, `IM26.10`, `IM26.11`, `IM26.12`, `IM26.13`, `IM26.14`, `IM26.15`, `IM26.16`, `IM26.17`, `IM26.18`, `IM26.19`, `IM26.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-06.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-06` (keep status=`draft`)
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
## Part `B19-07` — IM owning: The role of the physician in the community (20 rows) [cont.]

- **Data file**: [`parts/B19-07.json`](parts/B19-07.json)
- **PDF pages**: 369–371 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-059`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B19-06` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **The role of the physician in the community** (IM26.21, IM26.22, IM26.23, IM26.24, IM26.25, IM26.26, IM26.27, IM26.28, IM26.29, IM26.30, IM26.31, IM26.32, IM26.33, IM26.34, IM26.35, IM26.36, IM26.37, IM26.38, IM26.39, IM26.40) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `IM26.21`, `IM26.22`, `IM26.23`, `IM26.24`, `IM26.25`, `IM26.26`, `IM26.27`, `IM26.28`, `IM26.29`, `IM26.30`, `IM26.31`, `IM26.32`, `IM26.33`, `IM26.34`, `IM26.35`, `IM26.36`, `IM26.37`, `IM26.38`, `IM26.39`, `IM26.40` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-07.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-07` (keep status=`draft`)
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
## Part `B19-08` — IM owning: The role of the physician in the community (9 rows) [cont.]

- **Data file**: [`parts/B19-08.json`](parts/B19-08.json)
- **PDF pages**: 371–372 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-20, F-24 | Assets: Virtual Clinical Case Pack (Fictional Patients Across Specialties)
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B19-07` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **The role of the physician in the community** (IM26.41, IM26.42, IM26.43, IM26.44, IM26.45, IM26.46, IM26.47, IM26.48, IM26.49) — evaluate Text lesson + visual + formative quiz / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `IM26.41`, `IM26.42`, `IM26.43`, `IM26.44`, `IM26.45`, `IM26.46`, `IM26.47`, `IM26.48`, `IM26.49` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B19-08.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B19-08` (keep status=`draft`)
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
## Part `B19-09` — IM integration links (30 cross-listings, pp. 372–374)

- **Data file**: [`parts/B19-09.json`](parts/B19-09.json)
- **PDF pages**: 372–374 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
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
## Part `B19-10` — IM integration links (30 cross-listings, pp. 375–377)

- **Data file**: [`parts/B19-10.json`](parts/B19-10.json)
- **PDF pages**: 375–377 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B19-09` | continues_next=`True`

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
## Part `B19-11` — IM integration links (30 cross-listings, pp. 377–380)

- **Data file**: [`parts/B19-11.json`](parts/B19-11.json)
- **PDF pages**: 377–380 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Review / defect flags**: `UNRESOLVED_OWNER_CODE`
- **Unresolved cross-list refs (3)**: DO NOT auto-guess — hold for faculty verification:
  - `BI1.26` (p.380): No exact owning code 'BI1.26'. Wording matches candidate BI11.22 (p.131); DO NOT auto-replace pending faculty confirmation.
  - `BI1.27` (p.380): No exact owning code 'BI1.27'. Wording matches candidate BI11.23 (p.131); DO NOT auto-replace pending faculty confirmation.
  - `BI1.28` (p.380): No exact owning code 'BI1.28'. Wording matches candidate BI11.24 (p.131); DO NOT auto-replace pending faculty confirmation.
- **Continuation**: from=`B19-10` | continues_next=`True`

- **Expected results** 27 link candidates, 3 held, 0 duplicate occurrences retained for audit.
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
## Part `B19-12` — IM integration links (3 cross-listings, pp. 380–380)

- **Data file**: [`parts/B19-12.json`](parts/B19-12.json)
- **PDF pages**: 380–380 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B19-11` | continues_next=`False`

- **Expected results** 3 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 3 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
