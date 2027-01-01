# B34 — Execution Checklist (`notes/pages-661-680.md`, PDF pp. 661–680)

- **Source**: `notes/pages-661-680.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `AS`, `RD`, `RT`
- **Totals**: **75** owning rows | **50** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B33, next=B35
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B34-01` | `owning_competencies` | 661–663 | 19 | 0 | `pending` | — |
| `B34-02` | `owning_competencies` | 663–665 | 19 | 0 | `pending` | — |
| `B34-03` | `owning_competencies` | 666–666 | 8 | 0 | `pending` | — |
| `B34-04` | `owning_competencies` | 671–672 | 13 | 0 | `pending` | — |
| `B34-05` | `owning_competencies` | 678–679 | 16 | 0 | `pending` | — |
| `B34-06` | `integration_cross_listings` | 667–669 | 0 | 17 | `pending` | — |
| `B34-07` | `integration_cross_listings` | 672–676 | 0 | 30 | `pending` | — |
| `B34-08` | `integration_cross_listings` | 676–676 | 0 | 2 | `pending` | — |
| `B34-09` | `integration_cross_listings` | 680–680 | 0 | 1 | `pending` | — |

---
## Part `B34-01` — AS owning: Anaesthesiology as a specialty … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B34-01.json`](parts/B34-01.json)
- **PDF pages**: 661–663 | **Subjects**: AS
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/20_AS_anaesthesiology.md`](../../subjects/20_AS_anaesthesiology.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: AS#1 Anaesthesiology as a specialty (p.661); AS#2 Cardiopulmonary resuscitation (p.661); AS#3 Preoperative evaluation and medication (p.661); AS#4 General Anaesthesia (p.662)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anaesthesiology as a specialty** (AS1.1, AS1.2, AS1.3, AS1.4) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Cardiopulmonary resuscitation** (AS2.1, AS2.2) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Preoperative evaluation and medication** (AS3.1, AS3.2, AS3.3, AS3.4, AS3.5, AS3.6) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- [ ] **General Anaesthesia** (AS4.1, AS4.2, AS4.3, AS4.4, AS4.5, AS4.6, AS4.7) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `AS1.1`, `AS1.2`, `AS1.3`, `AS1.4`, `AS2.1`, `AS2.2`, `AS3.1`, `AS3.2`, `AS3.3`, `AS3.4`, `AS3.5`, `AS3.6`, `AS4.1`, `AS4.2`, `AS4.3`, `AS4.4`, `AS4.5`, `AS4.6`, `AS4.7` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B34-01.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B34-01` (keep status=`draft`)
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
## Part `B34-02` — AS owning: Regional anaesthesia … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B34-02.json`](parts/B34-02.json)
- **PDF pages**: 663–665 | **Subjects**: AS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/20_AS_anaesthesiology.md`](../../subjects/20_AS_anaesthesiology.md)
- **Topic starts**: AS#5 Regional anaesthesia (p.663); AS#6 Post-anaesthesia recovery (p.664); AS#7 Intensive Care Management (p.664); AS#8 Pain and its management (p.665)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Regional anaesthesia** (AS5.1, AS5.2, AS5.3, AS5.4, AS5.5, AS5.6) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Post-anaesthesia recovery** (AS6.1, AS6.2, AS6.3) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Intensive Care Management** (AS7.1, AS7.2, AS7.3, AS7.4, AS7.5) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Pain and its management** (AS8.1, AS8.2, AS8.3, AS8.4, AS8.5) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `AS5.1`, `AS5.2`, `AS5.3`, `AS5.4`, `AS5.5`, `AS5.6`, `AS6.1`, `AS6.2`, `AS6.3`, `AS7.1`, `AS7.2`, `AS7.3`, `AS7.4`, `AS7.5`, `AS8.1`, `AS8.2`, `AS8.3`, `AS8.4`, `AS8.5` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B34-02.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B34-02` (keep status=`draft`)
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
## Part `B34-03` — AS owning: Fluids … (+1 topic(s)) (8 rows)

- **Data file**: [`parts/B34-03.json`](parts/B34-03.json)
- **PDF pages**: 666–666 | **Subjects**: AS
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/20_AS_anaesthesiology.md`](../../subjects/20_AS_anaesthesiology.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: AS#9 Fluids (p.665); AS#10 Patient safety (p.666)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Fluids** (AS9.1, AS9.2, AS9.3, AS9.4) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Patient safety** (AS10.1, AS10.2, AS10.3, AS10.4) — evaluate Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `AS9.1`, `AS9.2`, `AS9.3`, `AS9.4`, `AS10.1`, `AS10.2`, `AS10.3`, `AS10.4` (8 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B34-03.json` owning rows (8) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B34-03` (keep status=`draft`)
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
## Part `B34-04` — RD owning: Radiological investigations and Radiation safety (13 rows)

- **Data file**: [`parts/B34-04.json`](parts/B34-04.json)
- **PDF pages**: 671–672 | **Subjects**: RD
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-10, F-15, F-20, F-24 | Assets: Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/21_RD_radiodiagnosis.md`](../../subjects/21_RD_radiodiagnosis.md)
- **Review / defect flags**: `BLANK_ASSESS`, `EDITION_CHECK`
- **Topic starts**: RD#1 Radiological investigations and Radiation safety (p.671)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Radiological investigations and Radiation safety** (RD1.1, RD1.2, RD1.3, RD1.4, RD1.5, RD1.6, RD1.7, RD1.8, RD1.9, RD1.10, RD1.11, RD1.12, RD1.13) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `RD1.1`, `RD1.2`, `RD1.3`, `RD1.4`, `RD1.5`, `RD1.6`, `RD1.7`, `RD1.8`, `RD1.9`, `RD1.10`, `RD1.11`, `RD1.12`, `RD1.13` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B34-04.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B34-04` (keep status=`draft`)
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
## Part `B34-05` — RT owning: Principles of Radiation Oncology (Radiotherapy) … (+4 topic(s)) (16 rows)

- **Data file**: [`parts/B34-05.json`](parts/B34-05.json)
- **PDF pages**: 678–679 | **Subjects**: RT
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/22_RT_radiotherapy.md`](../../subjects/22_RT_radiotherapy.md)
- **Review / defect flags**: `AETCOM_LINKED`, `BLANK_ASSESS`, `BLANK_TL`
- **Topic starts**: RT#1 Principles of Radiation Oncology (Radiotherapy) (p.678); RT#2 Radiation Protection (p.678); RT#3 Radiobiology & Chemoradiation (p.678); RT#4 Radiation Treatment Delivery & outcome (p.678); RT#5 Cancer Prevention & Registries (p.679)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Principles of Radiation Oncology (Radiotherapy)** (RT1.1, RT1.2, RT1.3) — evaluate Drug table + rubric-checked exercise / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Radiation Protection** (RT2.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Radiobiology & Chemoradiation** (RT3.1, RT3.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Radiation Treatment Delivery & outcome** (RT4.1, RT4.2, RT4.3, RT4.4, RT4.5, RT4.6, RT4.7, RT4.8, RT4.9) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Cancer Prevention & Registries** (RT5.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `RT1.1`, `RT1.2`, `RT1.3`, `RT2.1`, `RT3.1`, `RT3.2`, `RT4.1`, `RT4.2`, `RT4.3`, `RT4.4`, `RT4.5`, `RT4.6`, `RT4.7`, `RT4.8`, `RT4.9`, `RT5.1` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B34-05.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B34-05` (keep status=`draft`)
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
## Part `B34-06` — AS integration links (17 cross-listings, pp. 667–669)

- **Data file**: [`parts/B34-06.json`](parts/B34-06.json)
- **PDF pages**: 667–669 | **Subjects**: AS
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/20_AS_anaesthesiology.md`](../../subjects/20_AS_anaesthesiology.md)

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

---
## Part `B34-07` — RD integration links (30 cross-listings, pp. 672–676)

- **Data file**: [`parts/B34-07.json`](parts/B34-07.json)
- **PDF pages**: 672–676 | **Subjects**: RD
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/21_RD_radiodiagnosis.md`](../../subjects/21_RD_radiodiagnosis.md)
- **Review / defect flags**: `UNRESOLVED_OWNER_CODE`
- **Unresolved cross-list refs (1)**: DO NOT auto-guess — hold for faculty verification:
  - `AN541.` (p.673): No exact owning code 'AN541.'. Wording matches candidate AN54.1 (p.73); DO NOT auto-replace pending faculty confirmation.
- **Continuation**: from=`None` | continues_next=`True`

- **Expected results** 29 link candidates, 1 held, 0 duplicate occurrences retained for audit.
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
## Part `B34-08` — RD integration links (2 cross-listings, pp. 676–676)

- **Data file**: [`parts/B34-08.json`](parts/B34-08.json)
- **PDF pages**: 676–676 | **Subjects**: RD
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/21_RD_radiodiagnosis.md`](../../subjects/21_RD_radiodiagnosis.md)
- **Continuation**: from=`B34-07` | continues_next=`False`

- **Expected results** 2 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 2 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
## Part `B34-09` — RT integration links (1 cross-listings, pp. 680–680)

- **Data file**: [`parts/B34-09.json`](parts/B34-09.json)
- **PDF pages**: 680–680 | **Subjects**: RT
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/22_RT_radiotherapy.md`](../../subjects/22_RT_radiotherapy.md)

- **Expected results** 1 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 1 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
