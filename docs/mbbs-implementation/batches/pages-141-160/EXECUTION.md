# B08 — Execution Checklist (`notes/pages-141-160.md`, PDF pp. 141–160)

- **Source**: `notes/pages-141-160.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PH`
- **Totals**: **74** owning rows | **131** cross-listings | **10** executable part(s)
- **Adjacent batches**: prev=B07, next=B09
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B08-01` | `owning_competencies` | 141–143 | 20 | 0 | `pending` | — |
| `B08-02` | `owning_competencies` | 143–145 | 20 | 0 | `pending` | — |
| `B08-03` | `owning_competencies` | 145–146 | 13 | 0 | `pending` | — |
| `B08-04` | `owning_competencies` | 146–147 | 14 | 0 | `pending` | — |
| `B08-05` | `owning_competencies` | 147–148 | 7 | 0 | `pending` | — |
| `B08-06` | `integration_cross_listings` | 148–151 | 0 | 30 | `pending` | — |
| `B08-07` | `integration_cross_listings` | 151–154 | 0 | 30 | `pending` | — |
| `B08-08` | `integration_cross_listings` | 154–157 | 0 | 30 | `pending` | — |
| `B08-09` | `integration_cross_listings` | 157–159 | 0 | 30 | `pending` | — |
| `B08-10` | `integration_cross_listings` | 160–160 | 0 | 11 | `pending` | — |

---
## Part `B08-01` — PH owning: Pharmacology (20 rows)

- **Data file**: [`parts/B08-01.json`](parts/B08-01.json)
- **PDF pages**: 141–143 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Same topics in other batches** B07. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pharmacology** (PH1.12, PH1.13, PH1.14, PH1.15, PH1.16, PH1.17, PH1.18, PH1.19, PH1.20, PH1.21, PH1.22, PH1.23, PH1.24, PH1.25, PH1.26, PH1.27, PH1.28, PH1.29, PH1.30, PH1.31) — evaluate Drug table + rubric-checked exercise / Text lesson + visual + formative quiz / ECG strip trainer + clinical vignette. Record reuse, draft or hold for each code.
- **Codes**: `PH1.12`, `PH1.13`, `PH1.14`, `PH1.15`, `PH1.16`, `PH1.17`, `PH1.18`, `PH1.19`, `PH1.20`, `PH1.21`, `PH1.22`, `PH1.23`, `PH1.24`, `PH1.25`, `PH1.26`, `PH1.27`, `PH1.28`, `PH1.29`, `PH1.30`, `PH1.31` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B08-01.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B08-01` (keep status=`draft`)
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
## Part `B08-02` — PH owning: Pharmacology (20 rows) [cont.]

- **Data file**: [`parts/B08-02.json`](parts/B08-02.json)
- **PDF pages**: 143–145 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Same topics in other batches** B07. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Continuation**: from=`B08-01` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pharmacology** (PH1.32, PH1.33, PH1.34, PH1.35, PH1.36, PH1.37, PH1.38, PH1.39, PH1.40, PH1.41, PH1.42, PH1.43, PH1.44, PH1.45, PH1.46, PH1.47, PH1.48, PH1.49, PH1.50, PH1.51) — evaluate Drug table + rubric-checked exercise / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PH1.32`, `PH1.33`, `PH1.34`, `PH1.35`, `PH1.36`, `PH1.37`, `PH1.38`, `PH1.39`, `PH1.40`, `PH1.41`, `PH1.42`, `PH1.43`, `PH1.44`, `PH1.45`, `PH1.46`, `PH1.47`, `PH1.48`, `PH1.49`, `PH1.50`, `PH1.51` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B08-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B08-02` (keep status=`draft`)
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
## Part `B08-03` — PH owning: Pharmacology (13 rows) [cont.]

- **Data file**: [`parts/B08-03.json`](parts/B08-03.json)
- **PDF pages**: 145–146 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Same topics in other batches** B07. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Continuation**: from=`B08-02` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pharmacology** (PH1.52, PH1.53, PH1.54, PH1.55, PH1.56, PH1.57, PH1.58, PH1.59, PH1.60, PH1.61, PH1.62, PH1.63, PH1.64) — evaluate Text lesson + visual + formative quiz / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `PH1.52`, `PH1.53`, `PH1.54`, `PH1.55`, `PH1.56`, `PH1.57`, `PH1.58`, `PH1.59`, `PH1.60`, `PH1.61`, `PH1.62`, `PH1.63`, `PH1.64` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B08-03.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B08-03` (keep status=`draft`)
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
## Part `B08-04` — PH owning: SKILLS: Topic: Clinical Pharmacy … (+2 topic(s)) (14 rows)

- **Data file**: [`parts/B08-04.json`](parts/B08-04.json)
- **PDF pages**: 146–147 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PH#2 SKILLS: Topic: Clinical Pharmacy (p.146); PH#3 SKILLS: Topic: Clinical Pharmacology (p.146); PH#4 SKILLS: Topic: Experimental Pharmacology (p.147)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **SKILLS: Topic: Clinical Pharmacy** (PH2.1, PH2.2, PH2.3, PH2.4) — evaluate Drug table + rubric-checked exercise / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **SKILLS: Topic: Clinical Pharmacology** (PH3.1, PH3.2, PH3.3, PH3.4, PH3.5, PH3.6, PH3.7, PH3.8) — evaluate Pre-lab brief + supervised logbook entry / Drug table + rubric-checked exercise / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **SKILLS: Topic: Experimental Pharmacology** (PH4.1, PH4.2) — evaluate Step-by-step demo + simulation prep / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PH2.1`, `PH2.2`, `PH2.3`, `PH2.4`, `PH3.1`, `PH3.2`, `PH3.3`, `PH3.4`, `PH3.5`, `PH3.6`, `PH3.7`, `PH3.8`, `PH4.1`, `PH4.2` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B08-04.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B08-04` (keep status=`draft`)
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
## Part `B08-05` — PH owning: Communication Topic: Pharmacology (7 rows)

- **Data file**: [`parts/B08-05.json`](parts/B08-05.json)
- **PDF pages**: 147–148 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Topic starts**: PH#5 Communication Topic: Pharmacology (p.147)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Communication Topic: Pharmacology** (PH5.1, PH5.2, PH5.3, PH5.4, PH5.5, PH5.6, PH5.7) — evaluate Role-play prep script + AETCOM scenario / Drug table + rubric-checked exercise / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PH5.1`, `PH5.2`, `PH5.3`, `PH5.4`, `PH5.5`, `PH5.6`, `PH5.7` (7 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B08-05.json` owning rows (7) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B08-05` (keep status=`draft`)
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
## Part `B08-06` — PH integration links (30 cross-listings, pp. 148–151)

- **Data file**: [`parts/B08-06.json`](parts/B08-06.json)
- **PDF pages**: 148–151 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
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
## Part `B08-07` — PH integration links (30 cross-listings, pp. 151–154)

- **Data file**: [`parts/B08-07.json`](parts/B08-07.json)
- **PDF pages**: 151–154 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Continuation**: from=`B08-06` | continues_next=`True`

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
## Part `B08-08` — PH integration links (30 cross-listings, pp. 154–157)

- **Data file**: [`parts/B08-08.json`](parts/B08-08.json)
- **PDF pages**: 154–157 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Continuation**: from=`B08-07` | continues_next=`True`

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
## Part `B08-09` — PH integration links (30 cross-listings, pp. 157–159)

- **Data file**: [`parts/B08-09.json`](parts/B08-09.json)
- **PDF pages**: 157–159 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Continuation**: from=`B08-08` | continues_next=`True`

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
## Part `B08-10` — PH integration links (11 cross-listings, pp. 160–160)

- **Data file**: [`parts/B08-10.json`](parts/B08-10.json)
- **PDF pages**: 160–160 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Continuation**: from=`B08-09` | continues_next=`False`

- **Expected results** 11 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 11 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
