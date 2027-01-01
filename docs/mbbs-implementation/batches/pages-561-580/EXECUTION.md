# B29 — Execution Checklist (`notes/pages-561-580.md`, PDF pp. 561–580)

- **Source**: `notes/pages-561-580.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `SU`
- **Totals**: **61** owning rows | **124** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B28, next=B30
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B29-01` | `owning_competencies` | 561–563 | 18 | 0 | `pending` | — |
| `B29-02` | `owning_competencies` | 563–563 | 8 | 0 | `pending` | — |
| `B29-03` | `owning_competencies` | 563–565 | 18 | 0 | `pending` | — |
| `B29-04` | `owning_competencies` | 565–567 | 17 | 0 | `pending` | — |
| `B29-05` | `integration_cross_listings` | 567–570 | 0 | 30 | `pending` | — |
| `B29-06` | `integration_cross_listings` | 570–573 | 0 | 30 | `pending` | — |
| `B29-07` | `integration_cross_listings` | 573–576 | 0 | 30 | `pending` | — |
| `B29-08` | `integration_cross_listings` | 576–580 | 0 | 30 | `pending` | — |
| `B29-09` | `integration_cross_listings` | 580–580 | 0 | 4 | `pending` | — |

---
## Part `B29-01` — SU owning: Endocrine General Surgery: Thyroid and parathyroid … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B29-01.json`](parts/B29-01.json)
- **PDF pages**: 561–563 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Same topics in other batches** B28. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Topic starts**: SU#23 Adrenal glands (p.561); SU#24 Pancreas (p.562); SU#25 Breast (p.562); SU#26 Cardio-thoracic General Surgery- Chest - Heart and Lungs (p.562)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Endocrine General Surgery: Thyroid and parathyroid** (SU22.3, SU22.4, SU22.5, SU22.6) — evaluate Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Adrenal glands** (SU23.1, SU23.2, SU23.3) — evaluate Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- [ ] **Pancreas** (SU24.1, SU24.2, SU24.3) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Breast** (SU25.1, SU25.2, SU25.3, SU25.4, SU25.5) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Cardio-thoracic General Surgery- Chest - Heart and Lungs** (SU26.1, SU26.3, SU26.4) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `SU22.3`, `SU22.4`, `SU22.5`, `SU22.6`, `SU23.1`, `SU23.2`, `SU23.3`, `SU24.1`, `SU24.2`, `SU24.3`, `SU25.1`, `SU25.2`, `SU25.3`, `SU25.4`, `SU25.5`, `SU26.1`, `SU26.3`, `SU26.4` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B29-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B29-01` (keep status=`draft`)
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
## Part `B29-02` — SU owning: Vascular diseases (8 rows)

- **Data file**: [`parts/B29-02.json`](parts/B29-02.json)
- **PDF pages**: 563–563 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Topic starts**: SU#27 Vascular diseases (p.563)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Vascular diseases** (SU27.1, SU27.2, SU27.3, SU27.4, SU27.5, SU27.6, SU27.7, SU27.8) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `SU27.1`, `SU27.2`, `SU27.3`, `SU27.4`, `SU27.5`, `SU27.6`, `SU27.7`, `SU27.8` (8 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B29-02.json` owning rows (8) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B29-02` (keep status=`draft`)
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
## Part `B29-03` — SU owning: Abdomen (18 rows)

- **Data file**: [`parts/B29-03.json`](parts/B29-03.json)
- **PDF pages**: 563–565 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Topic starts**: SU#28 Abdomen (p.563)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Abdomen** (SU28.1, SU28.2, SU28.3, SU28.4, SU28.5, SU28.6, SU28.7, SU28.8, SU28.9, SU28.10, SU28.11, SU28.12, SU28.13, SU28.14, SU28.15, SU28.16, SU28.17, SU28.18) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `SU28.1`, `SU28.2`, `SU28.3`, `SU28.4`, `SU28.5`, `SU28.6`, `SU28.7`, `SU28.8`, `SU28.9`, `SU28.10`, `SU28.11`, `SU28.12`, `SU28.13`, `SU28.14`, `SU28.15`, `SU28.16`, `SU28.17`, `SU28.18` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B29-03.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B29-03` (keep status=`draft`)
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
## Part `B29-04` — SU owning: Urinary System … (+1 topic(s)) (17 rows)

- **Data file**: [`parts/B29-04.json`](parts/B29-04.json)
- **PDF pages**: 565–567 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: SU#29 Urinary System (p.565); SU#30 Penis, Testis and scrotum (p.566)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Urinary System** (SU29.1, SU29.2, SU29.3, SU29.4, SU29.5, SU29.6, SU29.7, SU29.8, SU29.9, SU29.10, SU29.11) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Penis, Testis and scrotum** (SU30.1, SU30.2, SU30.3, SU30.4, SU30.5, SU30.6) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `SU29.1`, `SU29.2`, `SU29.3`, `SU29.4`, `SU29.5`, `SU29.6`, `SU29.7`, `SU29.8`, `SU29.9`, `SU29.10`, `SU29.11`, `SU30.1`, `SU30.2`, `SU30.3`, `SU30.4`, `SU30.5`, `SU30.6` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B29-04.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B29-04` (keep status=`draft`)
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
## Part `B29-05` — SU integration links (30 cross-listings, pp. 567–570)

- **Data file**: [`parts/B29-05.json`](parts/B29-05.json)
- **PDF pages**: 567–570 | **Subjects**: SU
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
## Part `B29-06` — SU integration links (30 cross-listings, pp. 570–573)

- **Data file**: [`parts/B29-06.json`](parts/B29-06.json)
- **PDF pages**: 570–573 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B29-05` | continues_next=`True`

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
## Part `B29-07` — SU integration links (30 cross-listings, pp. 573–576)

- **Data file**: [`parts/B29-07.json`](parts/B29-07.json)
- **PDF pages**: 573–576 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B29-06` | continues_next=`True`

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
## Part `B29-08` — SU integration links (30 cross-listings, pp. 576–580)

- **Data file**: [`parts/B29-08.json`](parts/B29-08.json)
- **PDF pages**: 576–580 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B29-07` | continues_next=`True`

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
## Part `B29-09` — SU integration links (4 cross-listings, pp. 580–580)

- **Data file**: [`parts/B29-09.json`](parts/B29-09.json)
- **PDF pages**: 580–580 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Continuation**: from=`B29-08` | continues_next=`False`

- **Expected results** 4 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 4 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
