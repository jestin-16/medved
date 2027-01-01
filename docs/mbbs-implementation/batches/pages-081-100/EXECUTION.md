# B05 — Execution Checklist (`notes/pages-081-100.md`, PDF pp. 81–100)

- **Source**: `notes/pages-081-100.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `AN`, `PY`
- **Totals**: **102** owning rows | **85** cross-listings | **11** executable part(s)
- **Adjacent batches**: prev=B04, next=B06
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B05-01` | `owning_competencies` | 81–82 | 20 | 0 | `pending` | — |
| `B05-02` | `owning_competencies` | 82–83 | 4 | 0 | `pending` | — |
| `B05-03` | `owning_competencies` | 94–94 | 9 | 0 | `pending` | — |
| `B05-04` | `owning_competencies` | 95–96 | 13 | 0 | `pending` | — |
| `B05-05` | `owning_competencies` | 96–97 | 18 | 0 | `pending` | — |
| `B05-06` | `owning_competencies` | 97–98 | 10 | 0 | `pending` | — |
| `B05-07` | `owning_competencies` | 98–99 | 16 | 0 | `pending` | — |
| `B05-08` | `owning_competencies` | 100–100 | 12 | 0 | `pending` | — |
| `B05-09` | `integration_cross_listings` | 83–86 | 0 | 30 | `pending` | — |
| `B05-10` | `integration_cross_listings` | 86–89 | 0 | 30 | `pending` | — |
| `B05-11` | `integration_cross_listings` | 90–92 | 0 | 25 | `pending` | — |

---
## Part `B05-01` — AN owning: Gametogenesis and fertilization … (+3 topic(s)) (20 rows)

- **Data file**: [`parts/B05-01.json`](parts/B05-01.json)
- **PDF pages**: 81–82 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Embryology Developmental Sequence Animations (Weeks 1–8 & Organs)
- **Same topics in other batches** B04. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#78 Second week of development (p.81); AN#79 3rd to 8th week of development (p.81); AN#80 Fetal membranes (p.82)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Gametogenesis and fertilization** (AN77.5, AN77.6) — evaluate Interactive 3D bone task + hotspot quiz / Animated visual lesson + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Second week of development** (AN78.1, AN78.2, AN78.3, AN78.4, AN78.5) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **3rd to 8th week of development** (AN79.1, AN79.2, AN79.3, AN79.4, AN79.5, AN79.6) — evaluate Interactive 3D bone task + hotspot quiz / Animated visual lesson + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Fetal membranes** (AN80.1, AN80.2, AN80.3, AN80.4, AN80.5, AN80.6, AN80.7) — evaluate Interactive 3D bone task + hotspot quiz / Animated visual lesson + MCQ/SAQ / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN77.5`, `AN77.6`, `AN78.1`, `AN78.2`, `AN78.3`, `AN78.4`, `AN78.5`, `AN79.1`, `AN79.2`, `AN79.3`, `AN79.4`, `AN79.5`, `AN79.6`, `AN80.1`, `AN80.2`, `AN80.3`, `AN80.4`, `AN80.5`, `AN80.6`, `AN80.7` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-01.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-01` (keep status=`draft`)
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
## Part `B05-02` — AN owning: Prenatal Diagnosis … (+1 topic(s)) (4 rows)

- **Data file**: [`parts/B05-02.json`](parts/B05-02.json)
- **PDF pages**: 82–83 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-18, F-19, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Review / defect flags**: `AETCOM_LINKED`, `MALFORMED_CODE_IN_SOURCE`
- **Topic starts**: AN#81 Prenatal Diagnosis (p.82); AN#82 Ethics in Anatomy (p.82)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Prenatal Diagnosis** (AN81.1, AN81.2, AN81.3) — evaluate Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Ethics in Anatomy** (AN82.1) — evaluate Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `AN81.1`, `AN81.2`, `AN81.3`, `AN82.1` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-02.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-02` (keep status=`draft`)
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
## Part `B05-03` — PY owning: General Physiology (9 rows)

- **Data file**: [`parts/B05-03.json`](parts/B05-03.json)
- **PDF pages**: 94–94 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Topic starts**: PY#1 General Physiology (p.94)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **General Physiology** (PY1.1, PY1.2, PY1.3, PY1.4, PY1.5, PY1.6, PY1.7, PY1.8, PY1.9) — evaluate Text lesson + visual + formative quiz / Dynamic simulation graph + short-answer check. Record reuse, draft or hold for each code.
- **Codes**: `PY1.1`, `PY1.2`, `PY1.3`, `PY1.4`, `PY1.5`, `PY1.6`, `PY1.7`, `PY1.8`, `PY1.9` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-03.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-03` (keep status=`draft`)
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
## Part `B05-04` — PY owning: Haematology (13 rows)

- **Data file**: [`parts/B05-04.json`](parts/B05-04.json)
- **PDF pages**: 95–96 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Topic starts**: PY#2 Haematology (p.94)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Haematology** (PY2.1, PY2.2, PY2.3, PY2.4, PY2.5, PY2.6, PY2.7, PY2.8, PY2.9, PY2.10, PY2.11, PY2.12, PY2.13) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Dynamic simulation graph + short-answer check / Image spotter + plane-correlated explanation / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `PY2.1`, `PY2.2`, `PY2.3`, `PY2.4`, `PY2.5`, `PY2.6`, `PY2.7`, `PY2.8`, `PY2.9`, `PY2.10`, `PY2.11`, `PY2.12`, `PY2.13` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-04.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-04` (keep status=`draft`)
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
## Part `B05-05` — PY owning: Nerve and Muscle Physiology (18 rows)

- **Data file**: [`parts/B05-05.json`](parts/B05-05.json)
- **PDF pages**: 96–97 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PY#3 Nerve and Muscle Physiology (p.96)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Nerve and Muscle Physiology** (PY3.1, PY3.2, PY3.3, PY3.4, PY3.5, PY3.6, PY3.7, PY3.8, PY3.9, PY3.10, PY3.11, PY3.12, PY3.13, PY3.14, PY3.15, PY3.16, PY3.17, PY3.18) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Dynamic simulation graph + short-answer check. Record reuse, draft or hold for each code.
- **Codes**: `PY3.1`, `PY3.2`, `PY3.3`, `PY3.4`, `PY3.5`, `PY3.6`, `PY3.7`, `PY3.8`, `PY3.9`, `PY3.10`, `PY3.11`, `PY3.12`, `PY3.13`, `PY3.14`, `PY3.15`, `PY3.16`, `PY3.17`, `PY3.18` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-05.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-05` (keep status=`draft`)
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
## Part `B05-06` — PY owning: Gastro-intestinal Physiology (10 rows)

- **Data file**: [`parts/B05-06.json`](parts/B05-06.json)
- **PDF pages**: 97–98 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Topic starts**: PY#4 Gastro-intestinal Physiology (p.97)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Gastro-intestinal Physiology** (PY4.1, PY4.2, PY4.3, PY4.4, PY4.5, PY4.6, PY4.7, PY4.8, PY4.9, PY4.10) — evaluate Text lesson + visual + formative quiz / Dynamic simulation graph + short-answer check / Case-linked lab worksheet + MCQ/SAQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PY4.1`, `PY4.2`, `PY4.3`, `PY4.4`, `PY4.5`, `PY4.6`, `PY4.7`, `PY4.8`, `PY4.9`, `PY4.10` (10 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-06.json` owning rows (10) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-06` (keep status=`draft`)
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
## Part `B05-07` — PY owning: Cardiovascular Physiology (CVS) (16 rows)

- **Data file**: [`parts/B05-07.json`](parts/B05-07.json)
- **PDF pages**: 98–99 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-19, F-20, F-24 | Assets: 12-Lead ECG Teaching Trace Library; DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Heart & Lung Auscultation Audio Pack; Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Review / defect flags**: `CERT_COL_H`, `CERT_WITH_NON_P_LEVEL`
- **Topic starts**: PY#5 Cardiovascular Physiology (CVS) (p.98)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Cardiovascular Physiology (CVS)** (PY5.1, PY5.2, PY5.3, PY5.4, PY5.5, PY5.6, PY5.7, PY5.8, PY5.9, PY5.10, PY5.11, PY5.12, PY5.13, PY5.14, PY5.15, PY5.16) — evaluate Text lesson + visual + formative quiz / Dynamic simulation graph + short-answer check / ECG strip trainer + clinical vignette / Pre-lab brief + supervised logbook entry / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PY5.1`, `PY5.2`, `PY5.3`, `PY5.4`, `PY5.5`, `PY5.6`, `PY5.7`, `PY5.8`, `PY5.9`, `PY5.10`, `PY5.11`, `PY5.12`, `PY5.13`, `PY5.14`, `PY5.15`, `PY5.16` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-07.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-07` (keep status=`draft`)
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
## Part `B05-08` — PY owning: Respiratory Physiology … (+1 topic(s)) (12 rows)

- **Data file**: [`parts/B05-08.json`](parts/B05-08.json)
- **PDF pages**: 100–100 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Heart & Lung Auscultation Audio Pack; Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Same topics in other batches** B06. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Review / defect flags**: `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: PY#6 Respiratory Physiology (p.99); PY#7 Renal Physiology (p.100)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Respiratory Physiology** (PY6.1, PY6.2, PY6.3, PY6.4, PY6.5, PY6.6, PY6.7, PY6.8, PY6.9, PY6.10) — evaluate Text lesson + visual + formative quiz / Dynamic simulation graph + short-answer check / Interactive graph exercise + MCQ/SAQ / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Renal Physiology** (PY7.1, PY7.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PY6.1`, `PY6.2`, `PY6.3`, `PY6.4`, `PY6.5`, `PY6.6`, `PY6.7`, `PY6.8`, `PY6.9`, `PY6.10`, `PY7.1`, `PY7.2` (12 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B05-08.json` owning rows (12) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B05-08` (keep status=`draft`)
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
## Part `B05-09` — AN integration links (30 cross-listings, pp. 83–86)

- **Data file**: [`parts/B05-09.json`](parts/B05-09.json)
- **PDF pages**: 83–86 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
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
## Part `B05-10` — AN integration links (30 cross-listings, pp. 86–89)

- **Data file**: [`parts/B05-10.json`](parts/B05-10.json)
- **PDF pages**: 86–89 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Continuation**: from=`B05-09` | continues_next=`True`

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
## Part `B05-11` — AN integration links (25 cross-listings, pp. 90–92)

- **Data file**: [`parts/B05-11.json`](parts/B05-11.json)
- **PDF pages**: 90–92 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Continuation**: from=`B05-10` | continues_next=`False`

- **Expected results** 25 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 25 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
