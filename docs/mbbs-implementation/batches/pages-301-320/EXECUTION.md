# B16 — Execution Checklist (`notes/pages-301-320.md`, PDF pp. 301–320)

- **Source**: `notes/pages-301-320.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `CM`
- **Totals**: **107** owning rows | **37** cross-listings | **8** executable part(s)
- **Adjacent batches**: prev=B15, next=B17
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B16-01` | `owning_competencies` | 306–307 | 15 | 0 | `pending` | — |
| `B16-02` | `owning_competencies` | 307–309 | 19 | 0 | `pending` | — |
| `B16-03` | `owning_competencies` | 309–311 | 20 | 0 | `pending` | — |
| `B16-04` | `owning_competencies` | 311–313 | 16 | 0 | `pending` | — |
| `B16-05` | `owning_competencies` | 313–314 | 19 | 0 | `pending` | — |
| `B16-06` | `owning_competencies` | 315–316 | 18 | 0 | `pending` | — |
| `B16-07` | `integration_cross_listings` | 316–320 | 0 | 30 | `pending` | — |
| `B16-08` | `integration_cross_listings` | 320–320 | 0 | 7 | `pending` | — |

---
## Part `B16-01` — CM owning: Concept of Health and Disease … (+1 topic(s)) (15 rows)

- **Data file**: [`parts/B16-01.json`](parts/B16-01.json)
- **PDF pages**: 306–307 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Topic starts**: CM#1 Concept of Health and Disease (p.306); CM#2 Relationship of social and behavioural to health and disease (p.307)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Concept of Health and Disease** (CM1.1, CM1.2, CM1.3, CM1.4, CM1.5, CM1.6, CM1.7, CM1.8, CM1.9, CM1.10) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Relationship of social and behavioural to health and disease** (CM2.1, CM2.2, CM2.3, CM2.4, CM2.5) — evaluate Field prep guide + logbook reflection / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `CM1.1`, `CM1.2`, `CM1.3`, `CM1.4`, `CM1.5`, `CM1.6`, `CM1.7`, `CM1.8`, `CM1.9`, `CM1.10`, `CM2.1`, `CM2.2`, `CM2.3`, `CM2.4`, `CM2.5` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-01.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-01` (keep status=`draft`)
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
## Part `B16-02` — CM owning: Environmental Health Problems … (+2 topic(s)) (19 rows)

- **Data file**: [`parts/B16-02.json`](parts/B16-02.json)
- **PDF pages**: 307–309 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: CM#3 Environmental Health Problems (p.307); CM#4 Principles of health promotion and education (p.308); CM#5 Nutrition (p.308)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Environmental Health Problems** (CM3.1, CM3.2, CM3.3, CM3.4, CM3.5, CM3.6, CM3.7, CM3.8) — evaluate Field prep guide + logbook reflection / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Principles of health promotion and education** (CM4.1, CM4.2, CM4.3) — evaluate Text lesson + visual + formative quiz / Field prep guide + logbook reflection. Record reuse, draft or hold for each code.
- [ ] **Nutrition** (CM5.1, CM5.2, CM5.3, CM5.4, CM5.5, CM5.6, CM5.7, CM5.8) — evaluate Text lesson + visual + formative quiz / Field prep guide + logbook reflection / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `CM3.1`, `CM3.2`, `CM3.3`, `CM3.4`, `CM3.5`, `CM3.6`, `CM3.7`, `CM3.8`, `CM4.1`, `CM4.2`, `CM4.3`, `CM5.1`, `CM5.2`, `CM5.3`, `CM5.4`, `CM5.5`, `CM5.6`, `CM5.7`, `CM5.8` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-02.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-02` (keep status=`draft`)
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
## Part `B16-03` — CM owning: Basic statistics and its applications … (+2 topic(s)) (20 rows)

- **Data file**: [`parts/B16-03.json`](parts/B16-03.json)
- **PDF pages**: 309–311 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: CM#6 Basic statistics and its applications (p.309); CM#7 Epidemiology (p.310); CM#8 Epidemiology of communicable and non- communicable diseases (p.311)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Basic statistics and its applications** (CM6.1, CM6.2, CM6.3, CM6.4) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Epidemiology** (CM7.1, CM7.2, CM7.3, CM7.4, CM7.5, CM7.6, CM7.7, CM7.8, CM7.9) — evaluate Micro-lesson + retrieval-practice MCQ / Worked example + numeric/plot check / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Epidemiology of communicable and non- communicable diseases** (CM8.1, CM8.2, CM8.3, CM8.4, CM8.5, CM8.6, CM8.7) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Field prep guide + logbook reflection / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `CM6.1`, `CM6.2`, `CM6.3`, `CM6.4`, `CM7.1`, `CM7.2`, `CM7.3`, `CM7.4`, `CM7.5`, `CM7.6`, `CM7.7`, `CM7.8`, `CM7.9`, `CM8.1`, `CM8.2`, `CM8.3`, `CM8.4`, `CM8.5`, `CM8.6`, `CM8.7` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-03` (keep status=`draft`)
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
## Part `B16-04` — CM owning: Demography and vital statistics … (+1 topic(s)) (16 rows)

- **Data file**: [`parts/B16-04.json`](parts/B16-04.json)
- **PDF pages**: 311–313 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: CM#9 Demography and vital statistics (p.311); CM#10 Reproductive maternal and child health (p.312)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Demography and vital statistics** (CM9.1, CM9.2, CM9.3, CM9.4, CM9.5, CM9.6, CM9.7) — evaluate Micro-lesson + retrieval-practice MCQ / Worked example + numeric/plot check / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Reproductive maternal and child health** (CM10.1, CM10.2, CM10.3, CM10.4, CM10.5, CM10.6, CM10.7, CM10.8, CM10.9) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Field prep guide + logbook reflection. Record reuse, draft or hold for each code.
- **Codes**: `CM9.1`, `CM9.2`, `CM9.3`, `CM9.4`, `CM9.5`, `CM9.6`, `CM9.7`, `CM10.1`, `CM10.2`, `CM10.3`, `CM10.4`, `CM10.5`, `CM10.6`, `CM10.7`, `CM10.8`, `CM10.9` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-04.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-04` (keep status=`draft`)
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
## Part `B16-05` — CM owning: Occupational Health … (+4 topic(s)) (19 rows)

- **Data file**: [`parts/B16-05.json`](parts/B16-05.json)
- **PDF pages**: 313–314 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: CM#11 Occupational Health (p.313); CM#12 Geriatric services (p.313); CM#13 Disaster Management (p.314); CM#14 Hospital waste management (p.314); CM#15 Mental Health (p.314)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Occupational Health** (CM11.1, CM11.2, CM11.3, CM11.4, CM11.5) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Geriatric services** (CM12.1, CM12.2, CM12.3, CM12.4) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Disaster Management** (CM13.1, CM13.2, CM13.3, CM13.4) — evaluate Field prep guide + logbook reflection. Record reuse, draft or hold for each code.
- [ ] **Hospital waste management** (CM14.1, CM14.2, CM14.3) — evaluate Field prep guide + logbook reflection. Record reuse, draft or hold for each code.
- [ ] **Mental Health** (CM15.1, CM15.2, CM15.3) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `CM11.1`, `CM11.2`, `CM11.3`, `CM11.4`, `CM11.5`, `CM12.1`, `CM12.2`, `CM12.3`, `CM12.4`, `CM13.1`, `CM13.2`, `CM13.3`, `CM13.4`, `CM14.1`, `CM14.2`, `CM14.3`, `CM15.1`, `CM15.2`, `CM15.3` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-05.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-05` (keep status=`draft`)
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
## Part `B16-06` — CM owning: Health planning and management … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B16-06.json`](parts/B16-06.json)
- **PDF pages**: 315–316 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`, `MALFORMED_CODE_IN_SOURCE`
- **Topic starts**: CM#16 Health planning and management (p.315); CM#17 Health care of the communtiy (p.315); CM#18 International Health (p.315); CM#19 Essential Medicine (p.316); CM#20 Recent advances in Community Medicine (p.316)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Health planning and management** (CM16.1, CM16.2, CM16.3, CM16.4) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Health care of the communtiy** (CM17.1, CM17.2, CM17.3, CM17.4, CM17.5) — evaluate Field prep guide + logbook reflection / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **International Health** (CM18.1, CM18.2) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Essential Medicine** (CM19.1, CM19.2, CM19.3) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Recent advances in Community Medicine** (CM20.1, CM20.2, CM20.3, CM20.4) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Field prep guide + logbook reflection. Record reuse, draft or hold for each code.
- **Codes**: `CM16.1`, `CM16.2`, `CM16.3`, `CM16.4`, `CM17.1`, `CM17.2`, `CM17.3`, `CM17.4`, `CM17.5`, `CM18.1`, `CM18.2`, `CM19.1`, `CM19.2`, `CM19.3`, `CM20.1`, `CM20.2`, `CM20.3`, `CM20.4` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B16-06.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B16-06` (keep status=`draft`)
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
## Part `B16-07` — CM integration links (30 cross-listings, pp. 316–320)

- **Data file**: [`parts/B16-07.json`](parts/B16-07.json)
- **PDF pages**: 316–320 | **Subjects**: CM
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
## Part `B16-08` — CM integration links (7 cross-listings, pp. 320–320)

- **Data file**: [`parts/B16-08.json`](parts/B16-08.json)
- **PDF pages**: 320–320 | **Subjects**: CM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/08_CM_community_medicine.md`](../../subjects/08_CM_community_medicine.md)
- **Continuation**: from=`B16-07` | continues_next=`False`

- **Expected results** 7 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 7 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
