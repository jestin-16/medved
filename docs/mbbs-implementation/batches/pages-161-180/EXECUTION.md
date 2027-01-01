# B09 — Execution Checklist (`notes/pages-161-180.md`, PDF pp. 161–180)

- **Source**: `notes/pages-161-180.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PA`, `PH`
- **Totals**: **154** owning rows | **17** cross-listings | **11** executable part(s)
- **Adjacent batches**: prev=B08, next=B10
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B09-01` | `owning_competencies` | 165–167 | 18 | 0 | `pending` | — |
| `B09-02` | `owning_competencies` | 167–168 | 15 | 0 | `pending` | — |
| `B09-03` | `owning_competencies` | 168–170 | 17 | 0 | `pending` | — |
| `B09-04` | `owning_competencies` | 170–171 | 19 | 0 | `pending` | — |
| `B09-05` | `owning_competencies` | 172–173 | 17 | 0 | `pending` | — |
| `B09-06` | `owning_competencies` | 173–175 | 16 | 0 | `pending` | — |
| `B09-07` | `owning_competencies` | 175–176 | 13 | 0 | `pending` | — |
| `B09-08` | `owning_competencies` | 176–177 | 10 | 0 | `pending` | — |
| `B09-09` | `owning_competencies` | 177–179 | 16 | 0 | `pending` | — |
| `B09-10` | `owning_competencies` | 179–180 | 13 | 0 | `pending` | — |
| `B09-11` | `integration_cross_listings` | 161–163 | 0 | 17 | `pending` | — |

---
## Part `B09-01` — PA owning: Introduction to Pathology … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B09-01.json`](parts/B09-01.json)
- **PDF pages**: 165–167 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#1 Introduction to Pathology (p.165); PA#2 Cell Injury and Adaptation (p.165); PA#3 Amyloidosis (p.166); PA#4 Inflammation (p.166); PA#5 Healing and repair (p.166)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Introduction to Pathology** (PA1.1, PA1.2, PA1.3) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Cell Injury and Adaptation** (PA2.1, PA2.2, PA2.3, PA2.4, PA2.5, PA2.6, PA2.7, PA2.8) — evaluate Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Amyloidosis** (PA3.1, PA3.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Inflammation** (PA4.1, PA4.2, PA4.3, PA4.4) — evaluate Micro-lesson + retrieval-practice MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Healing and repair** (PA5.1) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PA1.1`, `PA1.2`, `PA1.3`, `PA2.1`, `PA2.2`, `PA2.3`, `PA2.4`, `PA2.5`, `PA2.6`, `PA2.7`, `PA2.8`, `PA3.1`, `PA3.2`, `PA4.1`, `PA4.2`, `PA4.3`, `PA4.4`, `PA5.1` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-01` (keep status=`draft`)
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
## Part `B09-02` — PA owning: Hemodynamic disorders … (+2 topic(s)) (15 rows)

- **Data file**: [`parts/B09-02.json`](parts/B09-02.json)
- **PDF pages**: 167–168 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#6 Hemodynamic disorders (p.167); PA#7 Neoplastic disorders (p.167); PA#8 Basic diagnostic cytology (p.168)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Hemodynamic disorders** (PA6.1, PA6.2, PA6.3, PA6.4, PA6.5, PA6.6, PA6.7) — evaluate Micro-lesson + retrieval-practice MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Neoplastic disorders** (PA7.1, PA7.2, PA7.3, PA7.4, PA7.5) — evaluate Guided annotated slide + OSPE spotter / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Basic diagnostic cytology** (PA8.1, PA8.2, PA8.3) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `PA6.1`, `PA6.2`, `PA6.3`, `PA6.4`, `PA6.5`, `PA6.6`, `PA6.7`, `PA7.1`, `PA7.2`, `PA7.3`, `PA7.4`, `PA7.5`, `PA8.1`, `PA8.2`, `PA8.3` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-02.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-02` (keep status=`draft`)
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
## Part `B09-03` — PA owning: Immunopathology and AIDS … (+3 topic(s)) (17 rows)

- **Data file**: [`parts/B09-03.json`](parts/B09-03.json)
- **PDF pages**: 168–170 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#9 Immunopathology and AIDS (p.168); PA#10 Infections and Infestations (p.169); PA#11 Genetic and paediatric diseases (p.169); PA#12 Environmental and nutritional diseases (p.169)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Immunopathology and AIDS** (PA9.1, PA9.2, PA9.3, PA9.4, PA9.5, PA9.6, PA9.7) — evaluate Text lesson + visual + formative quiz / Worked example + numeric/plot check / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Infections and Infestations** (PA10.1, PA10.2, PA10.3, PA10.4) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Genetic and paediatric diseases** (PA11.1, PA11.2, PA11.3) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Environmental and nutritional diseases** (PA12.1, PA12.2, PA12.3) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PA9.1`, `PA9.2`, `PA9.3`, `PA9.4`, `PA9.5`, `PA9.6`, `PA9.7`, `PA10.1`, `PA10.2`, `PA10.3`, `PA10.4`, `PA11.1`, `PA11.2`, `PA11.3`, `PA12.1`, `PA12.2`, `PA12.3` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-03.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-03` (keep status=`draft`)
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
## Part `B09-04` — PA owning: Introduction to haematology … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B09-04.json`](parts/B09-04.json)
- **PDF pages**: 170–171 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PA#13 Introduction to haematology (p.170); PA#14 Microcytic anemia (p.170); PA#15 Macrocytic anemia (p.170); PA#16 Hemolytic anemia (p.171)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Introduction to haematology** (PA13.1, PA13.2, PA13.3, PA13.4, PA13.5) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Microcytic anemia** (PA14.1, PA14.2, PA14.3) — evaluate Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Macrocytic anemia** (PA15.1, PA15.2, PA15.3, PA15.4) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Hemolytic anemia** (PA16.1, PA16.2, PA16.3, PA16.4, PA16.5, PA16.6, PA16.7) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PA13.1`, `PA13.2`, `PA13.3`, `PA13.4`, `PA13.5`, `PA14.1`, `PA14.2`, `PA14.3`, `PA15.1`, `PA15.2`, `PA15.3`, `PA15.4`, `PA16.1`, `PA16.2`, `PA16.3`, `PA16.4`, `PA16.5`, `PA16.6`, `PA16.7` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-04.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-04` (keep status=`draft`)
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
## Part `B09-05` — PA owning: Aplastic anemia … (+4 topic(s)) (17 rows)

- **Data file**: [`parts/B09-05.json`](parts/B09-05.json)
- **PDF pages**: 172–173 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Review / defect flags**: `MALFORMED_CODE_IN_SOURCE`
- **Topic starts**: PA#17 Aplastic anemia (p.171); PA#18 Leukocyte disorders (p.172); PA#19 Lymph node and spleen (p.172); PA#20 Plasma cell disorders (p.173); PA#21 Hemorrhagic disorders (p.173)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Aplastic anemia** (PA17.1, PA17.2) — evaluate Micro-lesson + retrieval-practice MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Leukocyte disorders** (PA18.1, PA18.2) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Lymph node and spleen** (PA19.1, PA19.2, PA19.3, PA19.4, PA19.5, PA19.6, PA19.7) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Plasma cell disorders** (PA20.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Hemorrhagic disorders** (PA21.1, PA21.2, PA21.3, PA21.4, PA21.5) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PA17.1`, `PA17.2`, `PA18.1`, `PA18.2`, `PA19.1`, `PA19.2`, `PA19.3`, `PA19.4`, `PA19.5`, `PA19.6`, `PA19.7`, `PA20.1`, `PA21.1`, `PA21.2`, `PA21.3`, `PA21.4`, `PA21.5` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-05.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-05` (keep status=`draft`)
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
## Part `B09-06` — PA owning: Blood banking and transfusion … (+2 topic(s)) (16 rows)

- **Data file**: [`parts/B09-06.json`](parts/B09-06.json)
- **PDF pages**: 173–175 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#22 Blood banking and transfusion (p.173); PA#23 Clinical Pathology (p.174); PA#24 Gastrointestinal tract (p.174)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Blood banking and transfusion** (PA22.1, PA22.2, PA22.4, PA22.5, PA22.6, PA22.7) — evaluate Comparison table + spaced-repetition MCQ / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Clinical Pathology** (PA23.1, PA23.2, PA23.3) — evaluate Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Gastrointestinal tract** (PA24.1, PA24.2, PA24.3, PA24.4, PA24.5, PA24.6, PA24.7) — evaluate Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `PA22.1`, `PA22.2`, `PA22.4`, `PA22.5`, `PA22.6`, `PA22.7`, `PA23.1`, `PA23.2`, `PA23.3`, `PA24.1`, `PA24.2`, `PA24.3`, `PA24.4`, `PA24.5`, `PA24.6`, `PA24.7` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-06.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-06` (keep status=`draft`)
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
## Part `B09-07` — PA owning: Hepatobiliary system … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B09-07.json`](parts/B09-07.json)
- **PDF pages**: 175–176 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PA#25 Hepatobiliary system (p.175); PA#26 Respiratory system (p.176)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Hepatobiliary system** (PA25.1, PA25.2, PA25.3, PA25.4, PA25.5, PA25.6) — evaluate Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Respiratory system** (PA26.1, PA26.2, PA26.3, PA26.4, PA26.5, PA26.6, PA26.7) — evaluate Micro-lesson + retrieval-practice MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `PA25.1`, `PA25.2`, `PA25.3`, `PA25.4`, `PA25.5`, `PA25.6`, `PA26.1`, `PA26.2`, `PA26.3`, `PA26.4`, `PA26.5`, `PA26.6`, `PA26.7` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-07.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-07` (keep status=`draft`)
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
## Part `B09-08` — PA owning: Cardiovascular system (10 rows)

- **Data file**: [`parts/B09-08.json`](parts/B09-08.json)
- **PDF pages**: 176–177 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#27 Cardiovascular system (p.176)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Cardiovascular system** (PA27.1, PA27.2, PA27.3, PA27.4, PA27.5, PA27.6, PA27.7, PA27.8, PA27.9, PA27.10) — evaluate Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `PA27.1`, `PA27.2`, `PA27.3`, `PA27.4`, `PA27.5`, `PA27.6`, `PA27.7`, `PA27.8`, `PA27.9`, `PA27.10` (10 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-08.json` owning rows (10) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-08` (keep status=`draft`)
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
## Part `B09-09` — PA owning: Urinary Tract (16 rows)

- **Data file**: [`parts/B09-09.json`](parts/B09-09.json)
- **PDF pages**: 177–179 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#28 Urinary Tract (p.177)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Urinary Tract** (PA28.1, PA28.2, PA28.3, PA28.4, PA28.5, PA28.6, PA28.7, PA28.8, PA28.9, PA28.10, PA28.11, PA28.12, PA28.13, PA28.14, PA28.15, PA28.16) — evaluate Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PA28.1`, `PA28.2`, `PA28.3`, `PA28.4`, `PA28.5`, `PA28.6`, `PA28.7`, `PA28.8`, `PA28.9`, `PA28.10`, `PA28.11`, `PA28.12`, `PA28.13`, `PA28.14`, `PA28.15`, `PA28.16` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-09.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-09` (keep status=`draft`)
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
## Part `B09-10` — PA owning: Male Genital Tract … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B09-10.json`](parts/B09-10.json)
- **PDF pages**: 179–180 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Same topics in other batches** B10. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#29 Male Genital Tract (p.179); PA#30 Female Genital Tract (p.180)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Male Genital Tract** (PA29.1, PA29.2, PA29.3, PA29.4, PA29.5) — evaluate Comparison table + spaced-repetition MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Female Genital Tract** (PA30.1, PA30.2, PA30.3, PA30.4, PA30.5, PA30.6, PA30.7, PA30.8) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PA29.1`, `PA29.2`, `PA29.3`, `PA29.4`, `PA29.5`, `PA30.1`, `PA30.2`, `PA30.3`, `PA30.4`, `PA30.5`, `PA30.6`, `PA30.7`, `PA30.8` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B09-10.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B09-10` (keep status=`draft`)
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
## Part `B09-11` — PH integration links (17 cross-listings, pp. 161–163)

- **Data file**: [`parts/B09-11.json`](parts/B09-11.json)
- **PDF pages**: 161–163 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)

- **Expected results** 17 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 17 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
