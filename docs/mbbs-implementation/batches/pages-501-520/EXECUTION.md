# B26 — Execution Checklist (`notes/pages-501-520.md`, PDF pp. 501–520)

- **Source**: `notes/pages-501-520.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PM`
- **Totals**: **24** owning rows | **4** cross-listings | **3** executable part(s)
- **Adjacent batches**: prev=B25, next=B27
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B26-01` | `owning_competencies` | 501–502 | 18 | 0 | `pending` | — |
| `B26-02` | `owning_competencies` | 503–503 | 6 | 0 | `pending` | — |
| `B26-03` | `integration_cross_listings` | 503–504 | 0 | 4 | `pending` | — |

---
## Part `B26-01` — PM owning: Musculoskeletal system … (+3 topic(s)) (18 rows)

- **Data file**: [`parts/B26-01.json`](parts/B26-01.json)
- **PDF pages**: 501–502 | **Subjects**: PM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-20, F-24
- **Same topics in other batches** B25. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/14_PM_pmr.md`](../../subjects/14_PM_pmr.md)
- **Topic starts**: PM#5 Amputation Number of competencies : (04) Number of procedures that require certification: (NIL) (p.501); PM#6 Lower motor neruon lesion Number of competencies :(04) Number of procedures that require certification: (NIL) (p.501); PM#7 Spinal injury (p.501)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Musculoskeletal system** (PM4.5) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Amputation** (PM5.1, PM5.2, PM5.3, PM5.4) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Lower motor neruon lesion** (PM6.1, PM6.2, PM6.3, PM6.4) — evaluate Step-by-step demo + simulation prep / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Spinal injury** (PM7.1, PM7.2, PM7.3, PM7.4, PM7.5, PM7.6, PM7.7, PM7.8, PM7.9) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PM4.5`, `PM5.1`, `PM5.2`, `PM5.3`, `PM5.4`, `PM6.1`, `PM6.2`, `PM6.3`, `PM6.4`, `PM7.1`, `PM7.2`, `PM7.3`, `PM7.4`, `PM7.5`, `PM7.6`, `PM7.7`, `PM7.8`, `PM7.9` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B26-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B26-01` (keep status=`draft`)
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
## Part `B26-02` — PM owning: Traumatic brain injury (TBI) … (+1 topic(s)) (6 rows)

- **Data file**: [`parts/B26-02.json`](parts/B26-02.json)
- **PDF pages**: 503–503 | **Subjects**: PM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-20, F-24
- **Subject blueprint**: [`../../subjects/14_PM_pmr.md`](../../subjects/14_PM_pmr.md)
- **Review / defect flags**: `MALFORMED_CODE_IN_SOURCE`
- **Topic starts**: PM#8 Traumatic brain injury (TBI) (p.502); PM#9 Geriatrics (p.503)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Traumatic brain injury (TBI)** (PM8.1, PM8.2, PM8.3, PM8.4, PM8.5) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Geriatrics** (PM9.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PM8.1`, `PM8.2`, `PM8.3`, `PM8.4`, `PM8.5`, `PM9.1` (6 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B26-02.json` owning rows (6) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B26-02` (keep status=`draft`)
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
## Part `B26-03` — PM integration links (4 cross-listings, pp. 503–504)

- **Data file**: [`parts/B26-03.json`](parts/B26-03.json)
- **PDF pages**: 503–504 | **Subjects**: PM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/14_PM_pmr.md`](../../subjects/14_PM_pmr.md)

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
