# B12 — Execution Checklist (`notes/pages-221-240.md`, PDF pp. 221–240)

- **Source**: `notes/pages-221-240.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `FM`, `MI`
- **Totals**: **55** owning rows | **118** cross-listings | **8** executable part(s)
- **Adjacent batches**: prev=B11, next=B13
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B12-01` | `owning_competencies` | 234–235 | 11 | 0 | `pending` | — |
| `B12-02` | `owning_competencies` | 235–237 | 20 | 0 | `pending` | — |
| `B12-03` | `owning_competencies` | 237–239 | 15 | 0 | `pending` | — |
| `B12-04` | `owning_competencies` | 239–240 | 9 | 0 | `pending` | — |
| `B12-05` | `integration_cross_listings` | 221–224 | 0 | 30 | `pending` | — |
| `B12-06` | `integration_cross_listings` | 224–226 | 0 | 30 | `pending` | — |
| `B12-07` | `integration_cross_listings` | 226–229 | 0 | 30 | `pending` | — |
| `B12-08` | `integration_cross_listings` | 229–232 | 0 | 28 | `pending` | — |

---
## Part `B12-01` — FM owning: General Information (11 rows)

- **Data file**: [`parts/B12-01.json`](parts/B12-01.json)
- **PDF pages**: 234–235 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: FM#1 General Information (p.234)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **General Information** (FM1.1, FM1.2, FM1.3, FM1.4, FM1.5, FM1.6, FM1.7, FM1.8, FM1.9, FM1.10, FM1.11) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `FM1.1`, `FM1.2`, `FM1.3`, `FM1.4`, `FM1.5`, `FM1.6`, `FM1.7`, `FM1.8`, `FM1.9`, `FM1.10`, `FM1.11` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B12-01.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B12-01` (keep status=`draft`)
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
## Part `B12-02` — FM owning: Forensic Pathology (20 rows)

- **Data file**: [`parts/B12-02.json`](parts/B12-02.json)
- **PDF pages**: 235–237 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`, `MALFORMED_CODE_IN_SOURCE`
- **Topic starts**: FM#2 Forensic Pathology (p.235)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Forensic Pathology** (FM2.1, FM2.2, FM2.3, FM2.4, FM2.5, FM2.6, FM2.7, FM2.8, FM2.9, FM2.10, FM2.11, FM2.12, FM2.13, FM2.14, FM2.15, FM2.16, FM2.17, FM2.18, FM2.19, FM2.20) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario / Structured lesson + SAQ + MCQ / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `FM2.1`, `FM2.2`, `FM2.3`, `FM2.4`, `FM2.5`, `FM2.6`, `FM2.7`, `FM2.8`, `FM2.9`, `FM2.10`, `FM2.11`, `FM2.12`, `FM2.13`, `FM2.14`, `FM2.15`, `FM2.16`, `FM2.17`, `FM2.18`, `FM2.19`, `FM2.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B12-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B12-02` (keep status=`draft`)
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
## Part `B12-03` — FM owning: Forensic Pathology (15 rows) [cont.]

- **Data file**: [`parts/B12-03.json`](parts/B12-03.json)
- **PDF pages**: 237–239 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `BLANK_CORE`, `EDITION_CHECK`
- **Continuation**: from=`B12-02` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Forensic Pathology** (FM2.21, FM2.22, FM2.23, FM2.24, FM2.25, FM2.26, FM2.27, FM2.28, FM2.29, FM2.30, FM2.31, FM2.32, FM2.33, FM2.34, FM2.35) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `FM2.21`, `FM2.22`, `FM2.23`, `FM2.24`, `FM2.25`, `FM2.26`, `FM2.27`, `FM2.28`, `FM2.29`, `FM2.30`, `FM2.31`, `FM2.32`, `FM2.33`, `FM2.34`, `FM2.35` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B12-03.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B12-03` (keep status=`draft`)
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
## Part `B12-04` — FM owning: Clinical Forensic Medicine (9 rows)

- **Data file**: [`parts/B12-04.json`](parts/B12-04.json)
- **PDF pages**: 239–240 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Same topics in other batches** B13. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: FM#3 Clinical Forensic Medicine (p.239)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Clinical Forensic Medicine** (FM3.1, FM3.2, FM3.3, FM3.4, FM3.5, FM3.6, FM3.7, FM3.8, FM3.9) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `FM3.1`, `FM3.2`, `FM3.3`, `FM3.4`, `FM3.5`, `FM3.6`, `FM3.7`, `FM3.8`, `FM3.9` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B12-04.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B12-04` (keep status=`draft`)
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
## Part `B12-05` — MI integration links (30 cross-listings, pp. 221–224)

- **Data file**: [`parts/B12-05.json`](parts/B12-05.json)
- **PDF pages**: 221–224 | **Subjects**: MI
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
## Part `B12-06` — MI integration links (30 cross-listings, pp. 224–226)

- **Data file**: [`parts/B12-06.json`](parts/B12-06.json)
- **PDF pages**: 224–226 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Review / defect flags**: `SOURCE_DUP_IM6_13`
- **Continuation**: from=`B12-05` | continues_next=`True`

- **Expected results** 29 link candidates, 0 held, 1 duplicate occurrences retained for audit.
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
## Part `B12-07` — MI integration links (30 cross-listings, pp. 226–229)

- **Data file**: [`parts/B12-07.json`](parts/B12-07.json)
- **PDF pages**: 226–229 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Continuation**: from=`B12-06` | continues_next=`True`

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
## Part `B12-08` — MI integration links (28 cross-listings, pp. 229–232)

- **Data file**: [`parts/B12-08.json`](parts/B12-08.json)
- **PDF pages**: 229–232 | **Subjects**: MI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/06_MI_microbiology.md`](../../subjects/06_MI_microbiology.md)
- **Continuation**: from=`B12-07` | continues_next=`False`

- **Expected results** 28 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 28 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
