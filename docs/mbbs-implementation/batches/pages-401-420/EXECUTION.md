# B21 — Execution Checklist (`notes/pages-401-420.md`, PDF pp. 401–420)

- **Source**: `notes/pages-401-420.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `CT`, `IM`, `PE`
- **Totals**: **78** owning rows | **99** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B20, next=B22
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B21-01` | `owning_competencies` | 410–412 | 19 | 0 | `pending` | — |
| `B21-02` | `owning_competencies` | 412–414 | 20 | 0 | `pending` | — |
| `B21-03` | `owning_competencies` | 414–414 | 8 | 0 | `pending` | — |
| `B21-04` | `owning_competencies` | 418–419 | 13 | 0 | `pending` | — |
| `B21-05` | `owning_competencies` | 419–420 | 18 | 0 | `pending` | — |
| `B21-06` | `integration_cross_listings` | 415–416 | 0 | 20 | `pending` | — |
| `B21-07` | `integration_cross_listings` | 401–403 | 0 | 30 | `pending` | — |
| `B21-08` | `integration_cross_listings` | 404–406 | 0 | 30 | `pending` | — |
| `B21-09` | `integration_cross_listings` | 407–408 | 0 | 19 | `pending` | — |

---
## Part `B21-01` — CT owning: Tuberculosis (19 rows)

- **Data file**: [`parts/B21-01.json`](parts/B21-01.json)
- **PDF pages**: 410–412 | **Subjects**: CT
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/10_CT_respiratory_medicine.md`](../../subjects/10_CT_respiratory_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`, `EDITION_CHECK`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: CT#1 Tuberculosis (p.410)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Tuberculosis** (CT1.1, CT1.2, CT1.3, CT1.4, CT1.5, CT1.6, CT1.7, CT1.8, CT1.9, CT1.10, CT1.11, CT1.12, CT1.13, CT1.14, CT1.15, CT1.16, CT1.17, CT1.18, CT1.19) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Pre-lab brief + supervised logbook entry / Case-based branching simulation + MCQ / Image spotter + plane-correlated explanation / Worked example + numeric/plot check / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `CT1.1`, `CT1.2`, `CT1.3`, `CT1.4`, `CT1.5`, `CT1.6`, `CT1.7`, `CT1.8`, `CT1.9`, `CT1.10`, `CT1.11`, `CT1.12`, `CT1.13`, `CT1.14`, `CT1.15`, `CT1.16`, `CT1.17`, `CT1.18`, `CT1.19` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B21-01.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B21-01` (keep status=`draft`)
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
## Part `B21-02` — CT owning: Obstructive airway disease (20 rows)

- **Data file**: [`parts/B21-02.json`](parts/B21-02.json)
- **PDF pages**: 412–414 | **Subjects**: CT
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/10_CT_respiratory_medicine.md`](../../subjects/10_CT_respiratory_medicine.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: CT#2 Obstructive airway disease (p.412)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Obstructive airway disease** (CT2.1, CT2.2, CT2.3, CT2.4, CT2.5, CT2.6, CT2.7, CT2.8, CT2.9, CT2.10, CT2.11, CT2.12, CT2.13, CT2.14, CT2.15, CT2.16, CT2.17, CT2.18, CT2.19, CT2.20) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Interactive graph exercise + MCQ/SAQ / Pre-lab brief + supervised logbook entry / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `CT2.1`, `CT2.2`, `CT2.3`, `CT2.4`, `CT2.5`, `CT2.6`, `CT2.7`, `CT2.8`, `CT2.9`, `CT2.10`, `CT2.11`, `CT2.12`, `CT2.13`, `CT2.14`, `CT2.15`, `CT2.16`, `CT2.17`, `CT2.18`, `CT2.19`, `CT2.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B21-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B21-02` (keep status=`draft`)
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
## Part `B21-03` — CT owning: Obstructive airway disease (8 rows) [cont.]

- **Data file**: [`parts/B21-03.json`](parts/B21-03.json)
- **PDF pages**: 414–414 | **Subjects**: CT
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/10_CT_respiratory_medicine.md`](../../subjects/10_CT_respiratory_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Continuation**: from=`B21-02` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Obstructive airway disease** (CT2.21, CT2.22, CT2.23, CT2.24, CT2.25, CT2.26, CT2.27, CT2.28) — evaluate Role-play prep script + AETCOM scenario / Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `CT2.21`, `CT2.22`, `CT2.23`, `CT2.24`, `CT2.25`, `CT2.26`, `CT2.27`, `CT2.28` (8 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B21-03.json` owning rows (8) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B21-03` (keep status=`draft`)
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
## Part `B21-04` — PE owning: Normal Growth and Development … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B21-04.json`](parts/B21-04.json)
- **PDF pages**: 418–419 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams; WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`, `EDITION_CHECK`, `NON_CORE_CERT`
- **Topic starts**: PE#1 Normal Growth and Development (p.418); PE#2 Common problems related to Growth (p.418)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Normal Growth and Development** (PE1.1, PE1.2, PE1.3, PE1.4, PE1.5, PE1.6, PE1.7) — evaluate Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Common problems related to Growth** (PE2.1, PE2.2, PE2.3, PE2.4, PE2.5, PE2.6) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE1.1`, `PE1.2`, `PE1.3`, `PE1.4`, `PE1.5`, `PE1.6`, `PE1.7`, `PE2.1`, `PE2.2`, `PE2.3`, `PE2.4`, `PE2.5`, `PE2.6` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B21-04.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B21-04` (keep status=`draft`)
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
## Part `B21-05` — PE owning: Common problems related to Development -1 (Developmental delay , Cerebral palsy) … (+2 … (18 rows)

- **Data file**: [`parts/B21-05.json`](parts/B21-05.json)
- **PDF pages**: 419–420 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Same topics in other batches** B22. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Topic starts**: PE#3 Common problems related to Development -1 (Developmental delay , Cerebral palsy) (p.419); PE#4 Common problems related to Development-2 (Scholastic backwardness, Learning Disabilities , Autism , ADHD) (p.420); PE#5 Common problems related to behavior (p.420)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Common problems related to Development -1 (Developmental delay , Cerebral palsy)** (PE3.1, PE3.2, PE3.3, PE3.4, PE3.5, PE3.6, PE3.7, PE3.8) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Common problems related to Development-2 (Scholastic backwardness, Learning Disabilities , Autism , ADHD)** (PE4.1, PE4.2, PE4.3, PE4.4, PE4.5, PE4.6) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Common problems related to behavior** (PE5.1, PE5.2, PE5.3, PE5.4) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE3.1`, `PE3.2`, `PE3.3`, `PE3.4`, `PE3.5`, `PE3.6`, `PE3.7`, `PE3.8`, `PE4.1`, `PE4.2`, `PE4.3`, `PE4.4`, `PE4.5`, `PE4.6`, `PE5.1`, `PE5.2`, `PE5.3`, `PE5.4` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B21-05.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B21-05` (keep status=`draft`)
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
## Part `B21-06` — CT integration links (20 cross-listings, pp. 415–416)

- **Data file**: [`parts/B21-06.json`](parts/B21-06.json)
- **PDF pages**: 415–416 | **Subjects**: CT
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/10_CT_respiratory_medicine.md`](../../subjects/10_CT_respiratory_medicine.md)

- **Expected results** 20 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 20 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
## Part `B21-07` — IM integration links (30 cross-listings, pp. 401–403)

- **Data file**: [`parts/B21-07.json`](parts/B21-07.json)
- **PDF pages**: 401–403 | **Subjects**: IM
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
## Part `B21-08` — IM integration links (30 cross-listings, pp. 404–406)

- **Data file**: [`parts/B21-08.json`](parts/B21-08.json)
- **PDF pages**: 404–406 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B21-07` | continues_next=`True`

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
## Part `B21-09` — IM integration links (19 cross-listings, pp. 407–408)

- **Data file**: [`parts/B21-09.json`](parts/B21-09.json)
- **PDF pages**: 407–408 | **Subjects**: IM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/09_IM_general_medicine.md`](../../subjects/09_IM_general_medicine.md)
- **Continuation**: from=`B21-08` | continues_next=`False`

- **Expected results** 19 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 19 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
