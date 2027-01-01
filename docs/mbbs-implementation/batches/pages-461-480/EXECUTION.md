# B24 — Execution Checklist (`notes/pages-461-480.md`, PDF pp. 461–480)

- **Source**: `notes/pages-461-480.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PE`, `PS`
- **Totals**: **112** owning rows | **76** cross-listings | **10** executable part(s)
- **Adjacent batches**: prev=B23, next=B25
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B24-01` | `owning_competencies` | 471–471 | 9 | 0 | `pending` | — |
| `B24-02` | `owning_competencies` | 471–473 | 19 | 0 | `pending` | — |
| `B24-03` | `owning_competencies` | 473–475 | 20 | 0 | `pending` | — |
| `B24-04` | `owning_competencies` | 475–476 | 14 | 0 | `pending` | — |
| `B24-05` | `owning_competencies` | 476–477 | 14 | 0 | `pending` | — |
| `B24-06` | `owning_competencies` | 477–479 | 20 | 0 | `pending` | — |
| `B24-07` | `owning_competencies` | 479–480 | 16 | 0 | `pending` | — |
| `B24-08` | `integration_cross_listings` | 461–464 | 0 | 30 | `pending` | — |
| `B24-09` | `integration_cross_listings` | 464–468 | 0 | 30 | `pending` | — |
| `B24-10` | `integration_cross_listings` | 468–469 | 0 | 16 | `pending` | — |

---
## Part `B24-01` — PS owning: Doctor patient relationship … (+1 topic(s)) (9 rows)

- **Data file**: [`parts/B24-01.json`](parts/B24-01.json)
- **PDF pages**: 471–471 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Topic starts**: PS#1 Doctor patient relationship (p.471); PS#2 Mental health (p.471)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Doctor patient relationship** (PS1.1, PS1.2, PS1.3, PS1.4) — evaluate Role-play prep script + AETCOM scenario / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Mental health** (PS2.1, PS2.2, PS2.3, PS2.4, PS2.5) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PS1.1`, `PS1.2`, `PS1.3`, `PS1.4`, `PS2.1`, `PS2.2`, `PS2.3`, `PS2.4`, `PS2.5` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-01.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-01` (keep status=`draft`)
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
## Part `B24-02` — PS owning: Introduction to psychiatry … (+1 topic(s)) (19 rows)

- **Data file**: [`parts/B24-02.json`](parts/B24-02.json)
- **PDF pages**: 471–473 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: PS#3 Introduction to psychiatry (p.471); PS#4 Psychotic disorders (p.472)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Introduction to psychiatry** (PS3.1, PS3.2, PS3.3, PS3.4, PS3.5, PS3.6, PS3.7, PS3.8, PS3.9, PS3.10, PS3.11, PS3.12) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Psychotic disorders** (PS4.1, PS4.2, PS4.3, PS4.4, PS4.5, PS4.6, PS4.7) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PS3.1`, `PS3.2`, `PS3.3`, `PS3.4`, `PS3.5`, `PS3.6`, `PS3.7`, `PS3.8`, `PS3.9`, `PS3.10`, `PS3.11`, `PS3.12`, `PS4.1`, `PS4.2`, `PS4.3`, `PS4.4`, `PS4.5`, `PS4.6`, `PS4.7` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-02.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-02` (keep status=`draft`)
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
## Part `B24-03` — PS owning: Psychotic disorders … (+2 topic(s)) (20 rows)

- **Data file**: [`parts/B24-03.json`](parts/B24-03.json)
- **PDF pages**: 473–475 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Review / defect flags**: `SOURCE_TRUNCATED`
- **Topic starts**: PS#5 Psychotic disorders (p.473); PS#6 Depression (p.473); PS#7 Bipolar disorders (p.474)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Psychotic disorders** (PS5.1, PS5.2, PS5.3, PS5.4, PS5.5, PS5.6) — evaluate Comparison table + spaced-repetition MCQ / Admin/faculty review card / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Depression** (PS6.1, PS6.2, PS6.3, PS6.4, PS6.5, PS6.6, PS6.7) — evaluate Comparison table + spaced-repetition MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Bipolar disorders** (PS7.1, PS7.2, PS7.3, PS7.4, PS7.5, PS7.6, PS7.7) — evaluate Comparison table + spaced-repetition MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PS5.1`, `PS5.2`, `PS5.3`, `PS5.4`, `PS5.5`, `PS5.6`, `PS6.1`, `PS6.2`, `PS6.3`, `PS6.4`, `PS6.5`, `PS6.6`, `PS6.7`, `PS7.1`, `PS7.2`, `PS7.3`, `PS7.4`, `PS7.5`, `PS7.6`, `PS7.7` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-03` (keep status=`draft`)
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
## Part `B24-04` — PS owning: Anxiety disorders … (+1 topic(s)) (14 rows)

- **Data file**: [`parts/B24-04.json`](parts/B24-04.json)
- **PDF pages**: 475–476 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Topic starts**: PS#8 Anxiety disorders (p.475); PS#9 Stress related disorders (p.475)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anxiety disorders** (PS8.1, PS8.2, PS8.3, PS8.4, PS8.5, PS8.6, PS8.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Stress related disorders** (PS9.1, PS9.2, PS9.3, PS9.4, PS9.5, PS9.6, PS9.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PS8.1`, `PS8.2`, `PS8.3`, `PS8.4`, `PS8.5`, `PS8.6`, `PS8.7`, `PS9.1`, `PS9.2`, `PS9.3`, `PS9.4`, `PS9.5`, `PS9.6`, `PS9.7` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-04.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-04` (keep status=`draft`)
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
## Part `B24-05` — PS owning: Somatoform disorders … (+1 topic(s)) (14 rows)

- **Data file**: [`parts/B24-05.json`](parts/B24-05.json)
- **PDF pages**: 476–477 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Topic starts**: PS#10 Somatoform disorders (p.476); PS#11 Personality disorders (p.476)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Somatoform disorders** (PS10.1, PS10.2, PS10.3, PS10.4, PS10.5, PS10.6, PS10.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Personality disorders** (PS11.1, PS11.2, PS11.3, PS11.4, PS11.5, PS11.6, PS11.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PS10.1`, `PS10.2`, `PS10.3`, `PS10.4`, `PS10.5`, `PS10.6`, `PS10.7`, `PS11.1`, `PS11.2`, `PS11.3`, `PS11.4`, `PS11.5`, `PS11.6`, `PS11.7` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-05.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-05` (keep status=`draft`)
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
## Part `B24-06` — PS owning: Psychosomatic disorders … (+2 topic(s)) (20 rows)

- **Data file**: [`parts/B24-06.json`](parts/B24-06.json)
- **PDF pages**: 477–479 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Topic starts**: PS#12 Psychosomatic disorders (p.477); PS#13 Psychosexual and gender identity disorders (p.478); PS#14 Psychiatric disorders in childhood and adolescence (p.478)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Psychosomatic disorders** (PS12.1, PS12.2, PS12.3, PS12.4, PS12.5, PS12.6, PS12.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Psychosexual and gender identity disorders** (PS13.1, PS13.2, PS13.3, PS13.4, PS13.5, PS13.6, PS13.7) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Psychiatric disorders in childhood and adolescence** (PS14.1, PS14.2, PS14.3, PS14.4, PS14.5, PS14.6) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PS12.1`, `PS12.2`, `PS12.3`, `PS12.4`, `PS12.5`, `PS12.6`, `PS12.7`, `PS13.1`, `PS13.2`, `PS13.3`, `PS13.4`, `PS13.5`, `PS13.6`, `PS13.7`, `PS14.1`, `PS14.2`, `PS14.3`, `PS14.4`, `PS14.5`, `PS14.6` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-06.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-06` (keep status=`draft`)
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
## Part `B24-07` — PS owning: Mental retardation … (+4 topic(s)) (16 rows)

- **Data file**: [`parts/B24-07.json`](parts/B24-07.json)
- **PDF pages**: 479–480 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-20, F-24
- **Same topics in other batches** B25. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Topic starts**: PS#15 Mental retardation (p.479); PS#16 Psychiatric disorders in the elderly (p.479); PS#17 Psychiatric emergencies (p.480); PS#18 Therapeutics (p.480); PS#19 Miscellaneous (p.480)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Mental retardation** (PS15.1, PS15.2, PS15.3, PS15.4) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Psychiatric disorders in the elderly** (PS16.1, PS16.2, PS16.3, PS16.4, PS16.5) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Psychiatric emergencies** (PS17.1, PS17.2, PS17.3) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Therapeutics** (PS18.1, PS18.2, PS18.3) — evaluate Drug table + rubric-checked exercise / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Miscellaneous** (PS19.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PS15.1`, `PS15.2`, `PS15.3`, `PS15.4`, `PS16.1`, `PS16.2`, `PS16.3`, `PS16.4`, `PS16.5`, `PS17.1`, `PS17.2`, `PS17.3`, `PS18.1`, `PS18.2`, `PS18.3`, `PS19.1` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B24-07.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B24-07` (keep status=`draft`)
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
## Part `B24-08` — PE integration links (30 cross-listings, pp. 461–464)

- **Data file**: [`parts/B24-08.json`](parts/B24-08.json)
- **PDF pages**: 461–464 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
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
## Part `B24-09` — PE integration links (30 cross-listings, pp. 464–468)

- **Data file**: [`parts/B24-09.json`](parts/B24-09.json)
- **PDF pages**: 464–468 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Continuation**: from=`B24-08` | continues_next=`True`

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
## Part `B24-10` — PE integration links (16 cross-listings, pp. 468–469)

- **Data file**: [`parts/B24-10.json`](parts/B24-10.json)
- **PDF pages**: 468–469 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Continuation**: from=`B24-09` | continues_next=`False`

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
