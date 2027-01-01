# B10 — Execution Checklist (`notes/pages-181-200.md`, PDF pp. 181–200)

- **Source**: `notes/pages-181-200.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PA`
- **Totals**: **27** owning rows | **166** cross-listings | **8** executable part(s)
- **Adjacent batches**: prev=B09, next=B11
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B10-01` | `owning_competencies` | 181–183 | 19 | 0 | `pending` | — |
| `B10-02` | `owning_competencies` | 183–184 | 8 | 0 | `pending` | — |
| `B10-03` | `integration_cross_listings` | 184–187 | 0 | 30 | `pending` | — |
| `B10-04` | `integration_cross_listings` | 187–190 | 0 | 30 | `pending` | — |
| `B10-05` | `integration_cross_listings` | 190–194 | 0 | 30 | `pending` | — |
| `B10-06` | `integration_cross_listings` | 194–196 | 0 | 30 | `pending` | — |
| `B10-07` | `integration_cross_listings` | 197–199 | 0 | 30 | `pending` | — |
| `B10-08` | `integration_cross_listings` | 199–200 | 0 | 16 | `pending` | — |

---
## Part `B10-01` — PA owning: Female Genital Tract … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B10-01.json`](parts/B10-01.json)
- **PDF pages**: 181–183 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-20, F-24 | Assets: Histopathology & Gross Specimen Photo Gallery
- **Same topics in other batches** B09. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Topic starts**: PA#31 Breast (p.181); PA#32 Endocrine system (p.181); PA#33 Bone and soft tissue (p.182)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Female Genital Tract** (PA30.9) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Breast** (PA31.1, PA31.2, PA31.3, PA31.4) — evaluate Comparison table + spaced-repetition MCQ / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Endocrine system** (PA32.1, PA32.2, PA32.3, PA32.4, PA32.5, PA32.6, PA32.7, PA32.8, PA32.9) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- [ ] **Bone and soft tissue** (PA33.1, PA33.2, PA33.3, PA33.4, PA33.5) — evaluate Comparison table + spaced-repetition MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PA30.9`, `PA31.1`, `PA31.2`, `PA31.3`, `PA31.4`, `PA32.1`, `PA32.2`, `PA32.3`, `PA32.4`, `PA32.5`, `PA32.6`, `PA32.7`, `PA32.8`, `PA32.9`, `PA33.1`, `PA33.2`, `PA33.3`, `PA33.4`, `PA33.5` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B10-01.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B10-01` (keep status=`draft`)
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
## Part `B10-02` — PA owning: Skin … (+2 topic(s)) (8 rows)

- **Data file**: [`parts/B10-02.json`](parts/B10-02.json)
- **PDF pages**: 183–184 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-11, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Histopathology & Gross Specimen Photo Gallery
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PA#34 Skin (p.183); PA#35 Central Nervous System (p.183); PA#36 Eye (p.184)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Skin** (PA34.1, PA34.2, PA34.3, PA34.4) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Central Nervous System** (PA35.1, PA35.2, PA35.3) — evaluate Text lesson + visual + formative quiz / Comparison table + spaced-repetition MCQ / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Eye** (PA36.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PA34.1`, `PA34.2`, `PA34.3`, `PA34.4`, `PA35.1`, `PA35.2`, `PA35.3`, `PA36.1` (8 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B10-02.json` owning rows (8) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B10-02` (keep status=`draft`)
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
## Part `B10-03` — PA integration links (30 cross-listings, pp. 184–187)

- **Data file**: [`parts/B10-03.json`](parts/B10-03.json)
- **PDF pages**: 184–187 | **Subjects**: PA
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
## Part `B10-04` — PA integration links (30 cross-listings, pp. 187–190)

- **Data file**: [`parts/B10-04.json`](parts/B10-04.json)
- **PDF pages**: 187–190 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B10-03` | continues_next=`True`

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
## Part `B10-05` — PA integration links (30 cross-listings, pp. 190–194)

- **Data file**: [`parts/B10-05.json`](parts/B10-05.json)
- **PDF pages**: 190–194 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B10-04` | continues_next=`True`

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
## Part `B10-06` — PA integration links (30 cross-listings, pp. 194–196)

- **Data file**: [`parts/B10-06.json`](parts/B10-06.json)
- **PDF pages**: 194–196 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B10-05` | continues_next=`True`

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
## Part `B10-07` — PA integration links (30 cross-listings, pp. 197–199)

- **Data file**: [`parts/B10-07.json`](parts/B10-07.json)
- **PDF pages**: 197–199 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B10-06` | continues_next=`True`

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
## Part `B10-08` — PA integration links (16 cross-listings, pp. 199–200)

- **Data file**: [`parts/B10-08.json`](parts/B10-08.json)
- **PDF pages**: 199–200 | **Subjects**: PA
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/05_PA_pathology.md`](../../subjects/05_PA_pathology.md)
- **Continuation**: from=`B10-07` | continues_next=`False`

- **Expected results** 16 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 16 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
