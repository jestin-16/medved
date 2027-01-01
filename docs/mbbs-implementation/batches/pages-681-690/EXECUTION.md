# B35 — Execution Checklist (`notes/pages-681-690.md`, PDF pp. 681–690)

- **Source**: `notes/pages-681-690.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `DE`
- **Totals**: **23** owning rows | **1** cross-listings | **3** executable part(s)
- **Adjacent batches**: prev=B34, next=None
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B35-01` | `owning_competencies` | 682–683 | 18 | 0 | `pending` | — |
| `B35-02` | `owning_competencies` | 683–684 | 5 | 0 | `pending` | — |
| `B35-03` | `integration_cross_listings` | 684–684 | 0 | 1 | `pending` | — |

---
## Part `B35-01` — DE owning: Dental Caries … (+3 topic(s)) (18 rows)

- **Data file**: [`parts/B35-01.json`](parts/B35-01.json)
- **PDF pages**: 682–683 | **Subjects**: DE
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-20, F-24
- **Subject blueprint**: [`../../subjects/23_DE_dentistry.md`](../../subjects/23_DE_dentistry.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: DE#1 Dental Caries (p.682); DE#2 Edentulous state (p.682); DE#3 Malocclusion (p.683); DE#4 Oral cancer (p.683)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Dental Caries** (DE1.1, DE1.2, DE1.3, DE1.4, DE1.5) — evaluate Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Edentulous state** (DE2.1, DE2.2, DE2.3, DE2.4, DE2.5) — evaluate Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Malocclusion** (DE3.1, DE3.2, DE3.3, DE3.4) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Oral cancer** (DE4.1, DE4.2, DE4.3, DE4.4) — evaluate Worked example + numeric/plot check / Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `DE1.1`, `DE1.2`, `DE1.3`, `DE1.4`, `DE1.5`, `DE2.1`, `DE2.2`, `DE2.3`, `DE2.4`, `DE2.5`, `DE3.1`, `DE3.2`, `DE3.3`, `DE3.4`, `DE4.1`, `DE4.2`, `DE4.3`, `DE4.4` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B35-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B35-01` (keep status=`draft`)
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
## Part `B35-02` — DE owning: Periodontal disease (5 rows)

- **Data file**: [`parts/B35-02.json`](parts/B35-02.json)
- **PDF pages**: 683–684 | **Subjects**: DE
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-20, F-24
- **Subject blueprint**: [`../../subjects/23_DE_dentistry.md`](../../subjects/23_DE_dentistry.md)
- **Topic starts**: DE#5 Periodontal disease (p.683)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Periodontal disease** (DE5.1, DE5.2, DE5.3, DE5.4, DE5.5) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `DE5.1`, `DE5.2`, `DE5.3`, `DE5.4`, `DE5.5` (5 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B35-02.json` owning rows (5) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B35-02` (keep status=`draft`)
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
## Part `B35-03` — DE integration links (1 cross-listings, pp. 684–684)

- **Data file**: [`parts/B35-03.json`](parts/B35-03.json)
- **PDF pages**: 684–684 | **Subjects**: DE
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/23_DE_dentistry.md`](../../subjects/23_DE_dentistry.md)

- **Expected results** 1 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 1 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
