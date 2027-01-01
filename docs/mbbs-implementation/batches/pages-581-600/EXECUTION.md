# B30 — Execution Checklist (`notes/pages-581-600.md`, PDF pp. 581–600)

- **Source**: `notes/pages-581-600.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `OP`, `SU`
- **Totals**: **60** owning rows | **96** cross-listings | **8** executable part(s)
- **Adjacent batches**: prev=B29, next=B31
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B30-01` | `owning_competencies` | 591–592 | 13 | 0 | `pending` | — |
| `B30-02` | `owning_competencies` | 592–594 | 19 | 0 | `pending` | — |
| `B30-03` | `owning_competencies` | 594–596 | 18 | 0 | `pending` | — |
| `B30-04` | `owning_competencies` | 597–598 | 10 | 0 | `pending` | — |
| `B30-05` | `integration_cross_listings` | 598–599 | 0 | 13 | `pending` | — |
| `B30-06` | `integration_cross_listings` | 581–584 | 0 | 30 | `pending` | — |
| `B30-07` | `integration_cross_listings` | 584–587 | 0 | 30 | `pending` | — |
| `B30-08` | `integration_cross_listings` | 587–589 | 0 | 23 | `pending` | — |

---
## Part `B30-01` — OP owning: Visual Acuity Assessment … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B30-01.json`](parts/B30-01.json)
- **PDF pages**: 591–592 | **Subjects**: OP
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-15, F-20, F-24 | Assets: Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/16_OP_ophthalmology.md`](../../subjects/16_OP_ophthalmology.md)
- **Topic starts**: OP#1 Visual Acuity Assessment (p.591); OP#2 Lids and Adnexa, Orbit (p.591)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Visual Acuity Assessment** (OP1.1, OP1.2, OP1.3, OP1.4, OP1.5) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Lids and Adnexa, Orbit** (OP2.1, OP2.2, OP2.3, OP2.4, OP2.5, OP2.6, OP2.7, OP2.8) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Comparison table + spaced-repetition MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OP1.1`, `OP1.2`, `OP1.3`, `OP1.4`, `OP1.5`, `OP2.1`, `OP2.2`, `OP2.3`, `OP2.4`, `OP2.5`, `OP2.6`, `OP2.7`, `OP2.8` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B30-01.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B30-01` (keep status=`draft`)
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
## Part `B30-02` — OP owning: Conjunctiva … (+1 topic(s)) (19 rows)

- **Data file**: [`parts/B30-02.json`](parts/B30-02.json)
- **PDF pages**: 592–594 | **Subjects**: OP
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-15, F-20, F-24 | Assets: Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/16_OP_ophthalmology.md`](../../subjects/16_OP_ophthalmology.md)
- **Topic starts**: OP#3 Conjunctiva (p.592); OP#4 Corneas (p.593)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Conjunctiva** (OP3.1, OP3.2, OP3.3, OP3.4, OP3.5, OP3.6, OP3.7, OP3.8, OP3.9) — evaluate Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Corneas** (OP4.1, OP4.2, OP4.3, OP4.4, OP4.5, OP4.6, OP4.7, OP4.8, OP4.9, OP4.10) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `OP3.1`, `OP3.2`, `OP3.3`, `OP3.4`, `OP3.5`, `OP3.6`, `OP3.7`, `OP3.8`, `OP3.9`, `OP4.1`, `OP4.2`, `OP4.3`, `OP4.4`, `OP4.5`, `OP4.6`, `OP4.7`, `OP4.8`, `OP4.9`, `OP4.10` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B30-02.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B30-02` (keep status=`draft`)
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
## Part `B30-03` — OP owning: Sclera … (+2 topic(s)) (18 rows)

- **Data file**: [`parts/B30-03.json`](parts/B30-03.json)
- **PDF pages**: 594–596 | **Subjects**: OP
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-15, F-20, F-24 | Assets: Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/16_OP_ophthalmology.md`](../../subjects/16_OP_ophthalmology.md)
- **Review / defect flags**: `BLANK_CORE`, `EDITION_CHECK`
- **Topic starts**: OP#5 Sclera (p.594); OP#6 Iris and Anterior chamber (p.595); OP#7 Lens (p.596)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Sclera** (OP5.1, OP5.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Iris and Anterior chamber** (OP6.1, OP6.2, OP6.3, OP6.4, OP6.5, OP6.6, OP6.7, OP6.8, OP6.9, OP6.10) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Lens** (OP7.1, OP7.2, OP7.3, OP7.4, OP7.5, OP7.6) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `OP5.1`, `OP5.2`, `OP6.1`, `OP6.2`, `OP6.3`, `OP6.4`, `OP6.5`, `OP6.6`, `OP6.7`, `OP6.8`, `OP6.9`, `OP6.10`, `OP7.1`, `OP7.2`, `OP7.3`, `OP7.4`, `OP7.5`, `OP7.6` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B30-03.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B30-03` (keep status=`draft`)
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
## Part `B30-04` — OP owning: Retina & optic Nerve … (+1 topic(s)) (10 rows)

- **Data file**: [`parts/B30-04.json`](parts/B30-04.json)
- **PDF pages**: 597–598 | **Subjects**: OP
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/16_OP_ophthalmology.md`](../../subjects/16_OP_ophthalmology.md)
- **Review / defect flags**: `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: OP#8 Retina & optic Nerve (p.597); OP#9 Miscellaneous (p.597)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Retina & optic Nerve** (OP8.1, OP8.2, OP8.3, OP8.4, OP8.5) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Miscellaneous** (OP9.1, OP9.2, OP9.3, OP9.4, OP9.5) — evaluate Pre-lab brief + supervised logbook entry / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OP8.1`, `OP8.2`, `OP8.3`, `OP8.4`, `OP8.5`, `OP9.1`, `OP9.2`, `OP9.3`, `OP9.4`, `OP9.5` (10 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B30-04.json` owning rows (10) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B30-04` (keep status=`draft`)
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
## Part `B30-05` — OP integration links (13 cross-listings, pp. 598–599)

- **Data file**: [`parts/B30-05.json`](parts/B30-05.json)
- **PDF pages**: 598–599 | **Subjects**: OP
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/16_OP_ophthalmology.md`](../../subjects/16_OP_ophthalmology.md)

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

---
## Part `B30-06` — SU integration links (30 cross-listings, pp. 581–584)

- **Data file**: [`parts/B30-06.json`](parts/B30-06.json)
- **PDF pages**: 581–584 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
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
## Part `B30-07` — SU integration links (30 cross-listings, pp. 584–587)

- **Data file**: [`parts/B30-07.json`](parts/B30-07.json)
- **PDF pages**: 584–587 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B30-06` | continues_next=`True`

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
## Part `B30-08` — SU integration links (23 cross-listings, pp. 587–589)

- **Data file**: [`parts/B30-08.json`](parts/B30-08.json)
- **PDF pages**: 587–589 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B30-07` | continues_next=`False`

- **Expected results** 23 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 23 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
