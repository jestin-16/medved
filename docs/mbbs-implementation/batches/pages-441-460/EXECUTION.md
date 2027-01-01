# B23 — Execution Checklist (`notes/pages-441-460.md`, PDF pp. 441–460)

- **Source**: `notes/pages-441-460.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PE`
- **Totals**: **172** owning rows | **30** cross-listings | **13** executable part(s)
- **Adjacent batches**: prev=B22, next=B24
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B23-01` | `owning_competencies` | 441–442 | 17 | 0 | `pending` | — |
| `B23-02` | `owning_competencies` | 442–444 | 20 | 0 | `pending` | — |
| `B23-03` | `owning_competencies` | 444–445 | 15 | 0 | `pending` | — |
| `B23-04` | `owning_competencies` | 445–447 | 20 | 0 | `pending` | — |
| `B23-05` | `owning_competencies` | 447–449 | 20 | 0 | `pending` | — |
| `B23-06` | `owning_competencies` | 449–451 | 20 | 0 | `pending` | — |
| `B23-07` | `owning_competencies` | 451–451 | 3 | 0 | `pending` | — |
| `B23-08` | `owning_competencies` | 451–452 | 12 | 0 | `pending` | — |
| `B23-09` | `owning_competencies` | 452–454 | 13 | 0 | `pending` | — |
| `B23-10` | `owning_competencies` | 454–455 | 11 | 0 | `pending` | — |
| `B23-11` | `owning_competencies` | 455–457 | 20 | 0 | `pending` | — |
| `B23-12` | `owning_competencies` | 457–457 | 1 | 0 | `pending` | — |
| `B23-13` | `integration_cross_listings` | 457–460 | 0 | 30 | `pending` | — |

---
## Part `B23-01` — PE owning: Diarrhoeal diseases and Dehydration … (+2 topic(s)) (17 rows)

- **Data file**: [`parts/B23-01.json`](parts/B23-01.json)
- **PDF pages**: 441–442 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Same topics in other batches** B22. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `CERT_COL_H`, `LEVEL_P_NO_CERT_COUNT`, `LOWERCASE_CORE`
- **Topic starts**: PE#25 Malabsorption (p.441); PE#26 Acute and chronic liver disorders (p.441)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diarrhoeal diseases and Dehydration** (PE24.15, PE24.16, PE24.17) — evaluate Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Malabsorption** (PE25.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Acute and chronic liver disorders** (PE26.1, PE26.2, PE26.3, PE26.4, PE26.5, PE26.6, PE26.7, PE26.8, PE26.9, PE26.10, PE26.11, PE26.12, PE26.13) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE24.15`, `PE24.16`, `PE24.17`, `PE25.1`, `PE26.1`, `PE26.2`, `PE26.3`, `PE26.4`, `PE26.5`, `PE26.6`, `PE26.7`, `PE26.8`, `PE26.9`, `PE26.10`, `PE26.11`, `PE26.12`, `PE26.13` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-01.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-01` (keep status=`draft`)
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
## Part `B23-02` — PE owning: Pediatric Emergencies – Common Pediatric Emergencies (20 rows)

- **Data file**: [`parts/B23-02.json`](parts/B23-02.json)
- **PDF pages**: 442–444 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PE#27 Pediatric Emergencies – Common Pediatric Emergencies (p.442)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pediatric Emergencies – Common Pediatric Emergencies** (PE27.1, PE27.2, PE27.3, PE27.4, PE27.5, PE27.6, PE27.7, PE27.8, PE27.9, PE27.10, PE27.11, PE27.12, PE27.13, PE27.14, PE27.15, PE27.16, PE27.17, PE27.18, PE27.19, PE27.20) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- **Codes**: `PE27.1`, `PE27.2`, `PE27.3`, `PE27.4`, `PE27.5`, `PE27.6`, `PE27.7`, `PE27.8`, `PE27.9`, `PE27.10`, `PE27.11`, `PE27.12`, `PE27.13`, `PE27.14`, `PE27.15`, `PE27.16`, `PE27.17`, `PE27.18`, `PE27.19`, `PE27.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-02` (keep status=`draft`)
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
## Part `B23-03` — PE owning: Pediatric Emergencies – Common Pediatric Emergencies (15 rows) [cont.]

- **Data file**: [`parts/B23-03.json`](parts/B23-03.json)
- **PDF pages**: 444–445 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `BLANK_ASSESS`, `CERT_COL_H`, `EDITION_CHECK`, `MALFORMED_CODE_IN_SOURCE`
- **Continuation**: from=`B23-02` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pediatric Emergencies – Common Pediatric Emergencies** (PF27.21, PE27.22, PE27.23, PE27.24, PE27.25, PE27.26, PE27.27, PE27.28, PE.27.29, PE27.30, PE27.31, PE27.32, PE27.33, PE27.34, PE27.35) — evaluate Pre-lab brief + supervised logbook entry / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PF27.21`, `PE27.22`, `PE27.23`, `PE27.24`, `PE27.25`, `PE27.26`, `PE27.27`, `PE27.28`, `PE.27.29`, `PE27.30`, `PE27.31`, `PE27.32`, `PE27.33`, `PE27.34`, `PE27.35` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-03.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-03` (keep status=`draft`)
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
## Part `B23-04` — PE owning: Respiratory system (20 rows)

- **Data file**: [`parts/B23-04.json`](parts/B23-04.json)
- **PDF pages**: 445–447 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PE#28 Respiratory system (p.445)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Respiratory system** (PE28.1, PE28.2, PE28.3, PE28.4, PE28.5, PE28.6, PE28.7, PE28.8, PE28.9, PE28.10, PE28.11, PE28.12, PE28.13, PE28.14, PE28.15, PE28.16, PE28.17, PE28.18, PE28.19, PE28.20) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `PE28.1`, `PE28.2`, `PE28.3`, `PE28.4`, `PE28.5`, `PE28.6`, `PE28.7`, `PE28.8`, `PE28.9`, `PE28.10`, `PE28.11`, `PE28.12`, `PE28.13`, `PE28.14`, `PE28.15`, `PE28.16`, `PE28.17`, `PE28.18`, `PE28.19`, `PE28.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-04.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-04` (keep status=`draft`)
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
## Part `B23-05` — PE owning: Anemia and other Hemato-oncologic disorders in children (20 rows)

- **Data file**: [`parts/B23-05.json`](parts/B23-05.json)
- **PDF pages**: 447–449 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PE#29 Anemia and other Hemato-oncologic disorders in children (p.447)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anemia and other Hemato-oncologic disorders in children** (PE29.1, PE29.2, PE29.3, PE29.4, PE29.5, PE29.6, PE29.7, PE29.8, PE29.9, PE29.10, PE29.11, PE29.12, PE29.13, PE29.14, PE29.15, PE29.16, PE29.17, PE29.18, PE29.19, PE29.20) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Guided annotated slide + OSPE spotter / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE29.1`, `PE29.2`, `PE29.3`, `PE29.4`, `PE29.5`, `PE29.6`, `PE29.7`, `PE29.8`, `PE29.9`, `PE29.10`, `PE29.11`, `PE29.12`, `PE29.13`, `PE29.14`, `PE29.15`, `PE29.16`, `PE29.17`, `PE29.18`, `PE29.19`, `PE29.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-05.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-05` (keep status=`draft`)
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
## Part `B23-06` — PE owning: Systemic Pediatrics-Central Nervous system (20 rows)

- **Data file**: [`parts/B23-06.json`](parts/B23-06.json)
- **PDF pages**: 449–451 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Topic starts**: PE#30 Systemic Pediatrics-Central Nervous system (p.449)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Systemic Pediatrics-Central Nervous system** (PE30.1, PE30.2, PE30.3, PE30.4, PE30.5, PE30.6, PE30.7, PE30.8, PE30.9, PE30.10, PE30.11, PE30.12, PE30.13, PE30.14, PE30.15, PE30.16, PE30.17, PE30.18, PE30.19, PE30.20) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `PE30.1`, `PE30.2`, `PE30.3`, `PE30.4`, `PE30.5`, `PE30.6`, `PE30.7`, `PE30.8`, `PE30.9`, `PE30.10`, `PE30.11`, `PE30.12`, `PE30.13`, `PE30.14`, `PE30.15`, `PE30.16`, `PE30.17`, `PE30.18`, `PE30.19`, `PE30.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-06.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-06` (keep status=`draft`)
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
## Part `B23-07` — PE owning: Systemic Pediatrics-Central Nervous system (3 rows) [cont.]

- **Data file**: [`parts/B23-07.json`](parts/B23-07.json)
- **PDF pages**: 451–451 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Continuation**: from=`B23-06` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Systemic Pediatrics-Central Nervous system** (PE30.21, PE30.22, PE30.23) — evaluate Image spotter + plane-correlated explanation / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PE30.21`, `PE30.22`, `PE30.23` (3 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-07.json` owning rows (3) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-07` (keep status=`draft`)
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
## Part `B23-08` — PE owning: Allergic Rhinitis , Atopic Dermatitis, Bronchial Asthma , Urticaria Angioedema (12 rows)

- **Data file**: [`parts/B23-08.json`](parts/B23-08.json)
- **PDF pages**: 451–452 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `BLANK_CORE`
- **Topic starts**: PE#31 Allergic Rhinitis , Atopic Dermatitis, Bronchial Asthma , Urticaria Angioedema (p.451)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Allergic Rhinitis , Atopic Dermatitis, Bronchial Asthma , Urticaria Angioedema** (PE31.1, PE31.2, PE31.3, PE31.4, PE31.5, PE31.6, PE31.7, PE31.8, PE31.9, PE31.10, PE31.11, PE31.12) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Image spotter + plane-correlated explanation / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE31.1`, `PE31.2`, `PE31.3`, `PE31.4`, `PE31.5`, `PE31.6`, `PE31.7`, `PE31.8`, `PE31.9`, `PE31.10`, `PE31.11`, `PE31.12` (12 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-08.json` owning rows (12) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-08` (keep status=`draft`)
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
## Part `B23-09` — PE owning: Chromosomal Abnormalities (13 rows)

- **Data file**: [`parts/B23-09.json`](parts/B23-09.json)
- **PDF pages**: 452–454 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Topic starts**: PE#32 Chromosomal Abnormalities (p.452)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Chromosomal Abnormalities** (PE32.1, PE32.2, PE32.3, PE32.4, PE32.5, PE32.6, PE32.7, PE32.8, PE32.9, PE32.10, PE32.11, PE32.12, PE32.13) — evaluate Case-based branching simulation + MCQ / Guided annotated slide + OSPE spotter / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE32.1`, `PE32.2`, `PE32.3`, `PE32.4`, `PE32.5`, `PE32.6`, `PE32.7`, `PE32.8`, `PE32.9`, `PE32.10`, `PE32.11`, `PE32.12`, `PE32.13` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-09.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-09` (keep status=`draft`)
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
## Part `B23-10` — PE owning: Endocrinology (11 rows)

- **Data file**: [`parts/B23-10.json`](parts/B23-10.json)
- **PDF pages**: 454–455 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams; WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: PE#33 Endocrinology (p.454)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Endocrinology** (PE33.1, PE33.2, PE33.3, PE33.4, PE33.5, PE33.6, PE33.7, PE33.8, PE33.9, PE33.10, PE33.11) — evaluate Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ / Pre-lab brief + supervised logbook entry / Step-by-step demo + simulation prep / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE33.1`, `PE33.2`, `PE33.3`, `PE33.4`, `PE33.5`, `PE33.6`, `PE33.7`, `PE33.8`, `PE33.9`, `PE33.10`, `PE33.11` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-10.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-10` (keep status=`draft`)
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
## Part `B23-11` — PE owning: Vaccine preventable Diseases - Tuberculosis (20 rows)

- **Data file**: [`parts/B23-11.json`](parts/B23-11.json)
- **PDF pages**: 455–457 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: PE#34 Vaccine preventable Diseases - Tuberculosis (p.455)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Vaccine preventable Diseases - Tuberculosis** (PE34.1, PE34.2, PE34.3, PE34.4, PE34.5, PE34.6, PE34.7, PE34.8, PE34.9, PE34.10, PE34.11, PE34.12, PE34.13, PE34.14, PE34.15, PE34.16, PE34.17, PE34.18, PE34.19, PE34.20) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Pre-lab brief + supervised logbook entry / Image spotter + plane-correlated explanation / Case-linked lab worksheet + MCQ/SAQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE34.1`, `PE34.2`, `PE34.3`, `PE34.4`, `PE34.5`, `PE34.6`, `PE34.7`, `PE34.8`, `PE34.9`, `PE34.10`, `PE34.11`, `PE34.12`, `PE34.13`, `PE34.14`, `PE34.15`, `PE34.16`, `PE34.17`, `PE34.18`, `PE34.19`, `PE34.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-11.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-11` (keep status=`draft`)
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
## Part `B23-12` — PE owning: The role of the physician in the community (1 row)

- **Data file**: [`parts/B23-12.json`](parts/B23-12.json)
- **PDF pages**: 457–457 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Topic starts**: PE#35 The role of the physician in the community (p.457)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **The role of the physician in the community** (PE35.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE35.1` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B23-12.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B23-12` (keep status=`draft`)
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
## Part `B23-13` — PE integration links (30 cross-listings, pp. 457–460)

- **Data file**: [`parts/B23-13.json`](parts/B23-13.json)
- **PDF pages**: 457–460 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)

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
