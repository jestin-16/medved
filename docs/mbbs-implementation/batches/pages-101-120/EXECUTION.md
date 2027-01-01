# B06 — Execution Checklist (`notes/pages-101-120.md`, PDF pp. 101–120)

- **Source**: `notes/pages-101-120.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PY`
- **Totals**: **59** owning rows | **149** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B05, next=B07
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B06-01` | `owning_competencies` | 101–102 | 13 | 0 | `pending` | — |
| `B06-02` | `owning_competencies` | 102–103 | 12 | 0 | `pending` | — |
| `B06-03` | `owning_competencies` | 103–105 | 20 | 0 | `pending` | — |
| `B06-04` | `owning_competencies` | 105–106 | 14 | 0 | `pending` | — |
| `B06-05` | `integration_cross_listings` | 106–108 | 0 | 30 | `pending` | — |
| `B06-06` | `integration_cross_listings` | 108–111 | 0 | 30 | `pending` | — |
| `B06-07` | `integration_cross_listings` | 111–114 | 0 | 30 | `pending` | — |
| `B06-08` | `integration_cross_listings` | 114–117 | 0 | 30 | `pending` | — |
| `B06-09` | `integration_cross_listings` | 117–120 | 0 | 29 | `pending` | — |

---
## Part `B06-01` — PY owning: Renal Physiology … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B06-01.json`](parts/B06-01.json)
- **PDF pages**: 101–102 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Same topics in other batches** B05. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Topic starts**: PY#8 Endocrine Physiology (p.101)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Renal Physiology** (PY7.3, PY7.4, PY7.5, PY7.6, PY7.7, PY7.8, PY7.9) — evaluate Dynamic simulation graph + short-answer check / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Endocrine Physiology** (PY8.1, PY8.2, PY8.3, PY8.4, PY8.5, PY8.6) — evaluate Dynamic simulation graph + short-answer check. Record reuse, draft or hold for each code.
- **Codes**: `PY7.3`, `PY7.4`, `PY7.5`, `PY7.6`, `PY7.7`, `PY7.8`, `PY7.9`, `PY8.1`, `PY8.2`, `PY8.3`, `PY8.4`, `PY8.5`, `PY8.6` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B06-01.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B06-01` (keep status=`draft`)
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
## Part `B06-02` — PY owning: Reproductive Physiology (12 rows)

- **Data file**: [`parts/B06-02.json`](parts/B06-02.json)
- **PDF pages**: 102–103 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PY#9 Reproductive Physiology (p.102)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Reproductive Physiology** (PY9.1, PY9.2, PY9.3, PY9.4, PY9.5, PY9.6, PY9.7, PY9.8, PY9.9, PY9.10, PY9.11, PY9.12) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-linked lab worksheet + MCQ/SAQ / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PY9.1`, `PY9.2`, `PY9.3`, `PY9.4`, `PY9.5`, `PY9.6`, `PY9.7`, `PY9.8`, `PY9.9`, `PY9.10`, `PY9.11`, `PY9.12` (12 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B06-02.json` owning rows (12) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B06-02` (keep status=`draft`)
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
## Part `B06-03` — PY owning: Neurophysiology (20 rows)

- **Data file**: [`parts/B06-03.json`](parts/B06-03.json)
- **PDF pages**: 103–105 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PY#10 Neurophysiology (p.103)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Neurophysiology** (PY10.1, PY10.2, PY10.3, PY10.4, PY10.5, PY10.6, PY10.7, PY10.8, PY10.9, PY10.10, PY10.11, PY10.12, PY10.13, PY10.14, PY10.15, PY10.16, PY10.17, PY10.18, PY10.19, PY10.20) — evaluate Text lesson + visual + formative quiz / Dynamic simulation graph + short-answer check / Pre-lab brief + supervised logbook entry / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `PY10.1`, `PY10.2`, `PY10.3`, `PY10.4`, `PY10.5`, `PY10.6`, `PY10.7`, `PY10.8`, `PY10.9`, `PY10.10`, `PY10.11`, `PY10.12`, `PY10.13`, `PY10.14`, `PY10.15`, `PY10.16`, `PY10.17`, `PY10.18`, `PY10.19`, `PY10.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B06-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B06-03` (keep status=`draft`)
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
## Part `B06-04` — PY owning: Integrated Physiology (14 rows)

- **Data file**: [`parts/B06-04.json`](parts/B06-04.json)
- **PDF pages**: 105–106 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-12, F-15, F-20, F-24 | Assets: Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Topic starts**: PY#11 Integrated Physiology (p.105)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Integrated Physiology** (PY11.1, PY11.2, PY11.3, PY11.4, PY11.5, PY11.6, PY11.7, PY11.8, PY11.9, PY11.10, PY11.11, PY11.12, PY11.13, PY11.14) — evaluate Dynamic simulation graph + short-answer check / Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Worked example + numeric/plot check / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PY11.1`, `PY11.2`, `PY11.3`, `PY11.4`, `PY11.5`, `PY11.6`, `PY11.7`, `PY11.8`, `PY11.9`, `PY11.10`, `PY11.11`, `PY11.12`, `PY11.13`, `PY11.14` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B06-04.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B06-04` (keep status=`draft`)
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
## Part `B06-05` — PY integration links (30 cross-listings, pp. 106–108)

- **Data file**: [`parts/B06-05.json`](parts/B06-05.json)
- **PDF pages**: 106–108 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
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
## Part `B06-06` — PY integration links (30 cross-listings, pp. 108–111)

- **Data file**: [`parts/B06-06.json`](parts/B06-06.json)
- **PDF pages**: 108–111 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Continuation**: from=`B06-05` | continues_next=`True`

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
## Part `B06-07` — PY integration links (30 cross-listings, pp. 111–114)

- **Data file**: [`parts/B06-07.json`](parts/B06-07.json)
- **PDF pages**: 111–114 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Continuation**: from=`B06-06` | continues_next=`True`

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
## Part `B06-08` — PY integration links (30 cross-listings, pp. 114–117)

- **Data file**: [`parts/B06-08.json`](parts/B06-08.json)
- **PDF pages**: 114–117 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Continuation**: from=`B06-07` | continues_next=`True`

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
## Part `B06-09` — PY integration links (29 cross-listings, pp. 117–120)

- **Data file**: [`parts/B06-09.json`](parts/B06-09.json)
- **PDF pages**: 117–120 | **Subjects**: PY
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/02_PY_physiology.md`](../../subjects/02_PY_physiology.md)
- **Continuation**: from=`B06-08` | continues_next=`False`

- **Expected results** 29 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 29 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
