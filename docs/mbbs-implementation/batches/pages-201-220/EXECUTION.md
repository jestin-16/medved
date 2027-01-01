# B11 — Execution Checklist (`notes/pages-201-220.md`, PDF pp. 201–220)

- **Source**: `notes/pages-201-220.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `MI`, `PA`
- **Totals**: **54** owning rows | **121** cross-listings | **8** executable part(s)
- **Adjacent batches**: prev=B10, next=B12
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B11-01` | `owning_competencies` | 210–212 | 18 | 0 | `pending` | — |
| `B11-02` | `owning_competencies` | 212–214 | 20 | 0 | `pending` | — |
| `B11-03` | `owning_competencies` | 214–216 | 16 | 0 | `pending` | — |
| `B11-04` | `integration_cross_listings` | 216–219 | 0 | 30 | `pending` | — |
| `B11-05` | `integration_cross_listings` | 219–220 | 0 | 14 | `pending` | — |
| `B11-06` | `integration_cross_listings` | 201–203 | 0 | 30 | `pending` | — |
| `B11-07` | `integration_cross_listings` | 203–206 | 0 | 30 | `pending` | — |
| `B11-08` | `integration_cross_listings` | 206–208 | 0 | 17 | `pending` | — |

---
## Part `B11-01` — MI owning: General Microbiology and Immunity … (+1 topic(s)) (18 rows)

- **Data file**: [`parts/B11-01.json`](parts/B11-01.json)
- **PDF pages**: 210–212 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Microbiology Stain & Morphology Atlas (Gram, ZN, Stool, Fungal)
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: MI#1 General Microbiology and Immunity (p.210); MI#2 CVS and Blood (p.211)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **General Microbiology and Immunity** (MI1.1, MI1.2, MI1.3, MI1.4, MI1.5, MI1.6, MI1.7, MI1.8, MI1.9, MI1.10, MI1.11) — evaluate Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry / Comparison table + spaced-repetition MCQ / Structured lesson + SAQ + MCQ / Worked example + numeric/plot check. Record reuse, draft or hold for each code.
- [ ] **CVS and Blood** (MI2.1, MI2.2, MI2.3, MI2.4, MI2.5, MI2.6, MI2.7) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `MI1.1`, `MI1.2`, `MI1.3`, `MI1.4`, `MI1.5`, `MI1.6`, `MI1.7`, `MI1.8`, `MI1.9`, `MI1.10`, `MI1.11`, `MI2.1`, `MI2.2`, `MI2.3`, `MI2.4`, `MI2.5`, `MI2.6`, `MI2.7` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B11-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B11-01` (keep status=`draft`)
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
## Part `B11-02` — MI owning: Gastrointestinal and hepatobiliary system … (+4 topic(s)) (20 rows)

- **Data file**: [`parts/B11-02.json`](parts/B11-02.json)
- **PDF pages**: 212–214 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Microbiology Stain & Morphology Atlas (Gram, ZN, Stool, Fungal)
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Review / defect flags**: `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: MI#3 Gastrointestinal and hepatobiliary system (p.212); MI#4 Musculoskeletal system skin and soft tissue infections (p.213); MI#5 Central Nervous System infections (p.213); MI#6 Respiratory tract infections (p.213); MI#7 Genitourinary & Sexually transmitted infections (p.214)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Gastrointestinal and hepatobiliary system** (MI3.1, MI3.2, MI3.3, MI3.4, MI3.5, MI3.6, MI3.7, MI3.8) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Musculoskeletal system skin and soft tissue infections** (MI4.1, MI4.2, MI4.3) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Central Nervous System infections** (MI5.1, MI5.2, MI5.3) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Respiratory tract infections** (MI6.1, MI6.2, MI6.3) — evaluate Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Genitourinary & Sexually transmitted infections** (MI7.1, MI7.2, MI7.3) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `MI3.1`, `MI3.2`, `MI3.3`, `MI3.4`, `MI3.5`, `MI3.6`, `MI3.7`, `MI3.8`, `MI4.1`, `MI4.2`, `MI4.3`, `MI5.1`, `MI5.2`, `MI5.3`, `MI6.1`, `MI6.2`, `MI6.3`, `MI7.1`, `MI7.2`, `MI7.3` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B11-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B11-02` (keep status=`draft`)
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
## Part `B11-03` — MI owning: Zoonotic diseases and miscellaneous (16 rows)

- **Data file**: [`parts/B11-03.json`](parts/B11-03.json)
- **PDF pages**: 214–216 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Microbiology Stain & Morphology Atlas (Gram, ZN, Stool, Fungal)
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: MI#8 Zoonotic diseases and miscellaneous (p.214)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Zoonotic diseases and miscellaneous** (MI8.1, MI8.2, MI8.3, MI8.4, MI8.5, MI8.6, MI8.7, MI8.8, MI8.9, MI8.10, MI8.11, MI8.12, MI8.13, MI8.14, MI8.15, MI8.16) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Pre-lab brief + supervised logbook entry / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `MI8.1`, `MI8.2`, `MI8.3`, `MI8.4`, `MI8.5`, `MI8.6`, `MI8.7`, `MI8.8`, `MI8.9`, `MI8.10`, `MI8.11`, `MI8.12`, `MI8.13`, `MI8.14`, `MI8.15`, `MI8.16` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B11-03.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B11-03` (keep status=`draft`)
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
## Part `B11-04` — MI integration links (30 cross-listings, pp. 216–219)

- **Data file**: [`parts/B11-04.json`](parts/B11-04.json)
- **PDF pages**: 216–219 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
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
## Part `B11-05` — MI integration links (14 cross-listings, pp. 219–220)

- **Data file**: [`parts/B11-05.json`](parts/B11-05.json)
- **PDF pages**: 219–220 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Continuation**: from=`B11-04` | continues_next=`False`

- **Expected results** 14 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 14 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
## Part `B11-06` — PA integration links (30 cross-listings, pp. 201–203)

- **Data file**: [`parts/B11-06.json`](parts/B11-06.json)
- **PDF pages**: 201–203 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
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
## Part `B11-07` — PA integration links (30 cross-listings, pp. 203–206)

- **Data file**: [`parts/B11-07.json`](parts/B11-07.json)
- **PDF pages**: 203–206 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B11-06` | continues_next=`True`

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
## Part `B11-08` — PA integration links (17 cross-listings, pp. 206–208)

- **Data file**: [`parts/B11-08.json`](parts/B11-08.json)
- **PDF pages**: 206–208 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B11-07` | continues_next=`False`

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
