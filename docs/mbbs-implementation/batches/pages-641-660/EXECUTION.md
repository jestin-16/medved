# B33 — Execution Checklist (`notes/pages-641-660.md`, PDF pp. 641–660)

- **Source**: `notes/pages-641-660.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `OG`, `OR`
- **Totals**: **39** owning rows | **80** cross-listings | **6** executable part(s)
- **Adjacent batches**: prev=B32, next=B34
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B33-01` | `owning_competencies` | 645–645 | 6 | 0 | `pending` | — |
| `B33-02` | `owning_competencies` | 645–648 | 20 | 0 | `pending` | — |
| `B33-03` | `owning_competencies` | 649–652 | 13 | 0 | `pending` | — |
| `B33-04` | `integration_cross_listings` | 641–643 | 0 | 22 | `pending` | — |
| `B33-05` | `integration_cross_listings` | 652–656 | 0 | 30 | `pending` | — |
| `B33-06` | `integration_cross_listings` | 656–659 | 0 | 28 | `pending` | — |

---
## Part `B33-01` — OR owning: Skeletal Trauma, Poly trauma (6 rows)

- **Data file**: [`parts/B33-01.json`](parts/B33-01.json)
- **PDF pages**: 645–645 | **Subjects**: OR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-17, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/19_OR_orthopaedics.md`](../../subjects/19_OR_orthopaedics.md)
- **Topic starts**: OR#1 Skeletal Trauma, Poly trauma (p.645)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Skeletal Trauma, Poly trauma** (OR1.1, OR1.2, OR1.3, OR1.4, OR1.5, OR1.6) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `OR1.1`, `OR1.2`, `OR1.3`, `OR1.4`, `OR1.5`, `OR1.6` (6 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B33-01.json` owning rows (6) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B33-01` (keep status=`draft`)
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
## Part `B33-02` — OR owning: Fractures … (+2 topic(s)) (20 rows)

- **Data file**: [`parts/B33-02.json`](parts/B33-02.json)
- **PDF pages**: 645–648 | **Subjects**: OR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-17, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/19_OR_orthopaedics.md`](../../subjects/19_OR_orthopaedics.md)
- **Topic starts**: OR#2 Fractures (p.645); OR#3 Musculoskeletal Infection (p.648); OR#4 Skeletal Tuberculosis (p.648)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Fractures** (OR2.1, OR2.2, OR2.3, OR2.4, OR2.5, OR2.6, OR2.7, OR2.8, OR2.9, OR2.10, OR2.11, OR2.12, OR2.13, OR2.14, OR2.15, OR2.16) — evaluate Case-based branching simulation + MCQ / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- [ ] **Musculoskeletal Infection** (OR3.1, OR3.2, OR3.3) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Skeletal Tuberculosis** (OR4.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OR2.1`, `OR2.2`, `OR2.3`, `OR2.4`, `OR2.5`, `OR2.6`, `OR2.7`, `OR2.8`, `OR2.9`, `OR2.10`, `OR2.11`, `OR2.12`, `OR2.13`, `OR2.14`, `OR2.15`, `OR2.16`, `OR3.1`, `OR3.2`, `OR3.3`, `OR4.1` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B33-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B33-02` (keep status=`draft`)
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
## Part `B33-03` — OR owning: Rheumatoid Arthritis and associated inlammatory disorders … (+9 topic(s)) (13 rows)

- **Data file**: [`parts/B33-03.json`](parts/B33-03.json)
- **PDF pages**: 649–652 | **Subjects**: OR
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/19_OR_orthopaedics.md`](../../subjects/19_OR_orthopaedics.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: OR#5 Rheumatoid Arthritis and associated inlammatory disorders (p.648); OR#6 Degenerative disorders (p.649); OR#7 Metabolic bone disorders (p.649); OR#8 Poliomyelitis (p.649); OR#9 Cerebral Palsy (p.649); OR#10 Bone Tumors (p.650); OR#11 Peripheral nerve injuries (p.650); OR#12 Congenital lesions (p.650) … (+2)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Rheumatoid Arthritis and associated inlammatory disorders** (OR5.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Degenerative disorders** (OR6.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Metabolic bone disorders** (OR7.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Poliomyelitis** (OR8.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Cerebral Palsy** (OR9.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Bone Tumors** (OR10.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Peripheral nerve injuries** (OR11.1) — evaluate Worked example + numeric/plot check. Record reuse, draft or hold for each code.
- [ ] **Congenital lesions** (OR12.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Procedural Skills** (OR13.1, OR13.2) — evaluate Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Counselling Skills** (OR14.1, OR14.2, OR14.3) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `OR5.1`, `OR6.1`, `OR7.1`, `OR8.1`, `OR9.1`, `OR10.1`, `OR11.1`, `OR12.1`, `OR13.1`, `OR13.2`, `OR14.1`, `OR14.2`, `OR14.3` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B33-03.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B33-03` (keep status=`draft`)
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
## Part `B33-04` — OG integration links (22 cross-listings, pp. 641–643)

- **Data file**: [`parts/B33-04.json`](parts/B33-04.json)
- **PDF pages**: 641–643 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)

- **Expected results** 22 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 22 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
## Part `B33-05` — OR integration links (30 cross-listings, pp. 652–656)

- **Data file**: [`parts/B33-05.json`](parts/B33-05.json)
- **PDF pages**: 652–656 | **Subjects**: OR
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/19_OR_orthopaedics.md`](../../subjects/19_OR_orthopaedics.md)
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
## Part `B33-06` — OR integration links (28 cross-listings, pp. 656–659)

- **Data file**: [`parts/B33-06.json`](parts/B33-06.json)
- **PDF pages**: 656–659 | **Subjects**: OR
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/19_OR_orthopaedics.md`](../../subjects/19_OR_orthopaedics.md)
- **Continuation**: from=`B33-05` | continues_next=`False`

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
