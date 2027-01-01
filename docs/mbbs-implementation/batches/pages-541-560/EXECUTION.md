# B28 — Execution Checklist (`notes/pages-541-560.md`, PDF pp. 541–560)

- **Source**: `notes/pages-541-560.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `SU`
- **Totals**: **71** owning rows | **0** cross-listings | **5** executable part(s)
- **Adjacent batches**: prev=B27, next=B29
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B28-01` | `owning_competencies` | 553–555 | 19 | 0 | `pending` | — |
| `B28-02` | `owning_competencies` | 555–557 | 18 | 0 | `pending` | — |
| `B28-03` | `owning_competencies` | 557–558 | 13 | 0 | `pending` | — |
| `B28-04` | `owning_competencies` | 558–560 | 19 | 0 | `pending` | — |
| `B28-05` | `owning_competencies` | 560–560 | 2 | 0 | `pending` | — |

---
## Part `B28-01` — SU owning: Metabolic response to injury … (+5 topic(s)) (19 rows)

- **Data file**: [`parts/B28-01.json`](parts/B28-01.json)
- **PDF pages**: 553–555 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: SU#1 Metabolic response to injury (p.553); SU#2 Shock (p.553); SU#3 Blood and blood components (p.553); SU#4 Burns (p.554); SU#5 Wound healing and wound care (p.554); SU#6 Surgical infections (p.555)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Metabolic response to injury** (SU1.1, SU1.2, SU1.3) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Shock** (SU2.1, SU2.2, SU2.3) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Blood and blood components** (SU3.1, SU3.2, SU3.3) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Burns** (SU4.1, SU4.2, SU4.3, SU4.4) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Wound healing and wound care** (SU5.1, SU5.2, SU5.3, SU5.4) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- [ ] **Surgical infections** (SU6.1, SU6.2) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `SU1.1`, `SU1.2`, `SU1.3`, `SU2.1`, `SU2.2`, `SU2.3`, `SU3.1`, `SU3.2`, `SU3.3`, `SU4.1`, `SU4.2`, `SU4.3`, `SU4.4`, `SU5.1`, `SU5.2`, `SU5.3`, `SU5.4`, `SU6.1`, `SU6.2` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B28-01.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B28-01` (keep status=`draft`)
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
## Part `B28-02` — SU owning: Surgical Audit and Research … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B28-02.json`](parts/B28-02.json)
- **PDF pages**: 555–557 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Review / defect flags**: `AETCOM_LINKED`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: SU#7 Surgical Audit and Research (p.555); SU#8 Ethics (p.555); SU#9 Investigation of surgical patient (p.555); SU#10 Pre, intra and post- operative management. (p.556); SU#11 Anaesthesia and pain management (p.556)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Surgical Audit and Research** (SU7.1, SU7.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Ethics** (SU8.1, SU8.2, SU8.3) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Investigation of surgical patient** (SU9.1, SU9.2, SU9.3) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Pre, intra and post- operative management.** (SU10.1, SU10.2, SU10.3, SU10.4) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Anaesthesia and pain management** (SU11.1, SU11.2, SU11.3, SU11.4, SU11.5, SU11.6) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `SU7.1`, `SU7.2`, `SU8.1`, `SU8.2`, `SU8.3`, `SU9.1`, `SU9.2`, `SU9.3`, `SU10.1`, `SU10.2`, `SU10.3`, `SU10.4`, `SU11.1`, `SU11.2`, `SU11.3`, `SU11.4`, `SU11.5`, `SU11.6` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B28-02.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B28-02` (keep status=`draft`)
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
## Part `B28-03` — SU owning: Nutrition and fluid therapy … (+4 topic(s)) (13 rows)

- **Data file**: [`parts/B28-03.json`](parts/B28-03.json)
- **PDF pages**: 557–558 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: SU#12 Nutrition and fluid therapy (p.557); SU#13 Transplantation (p.557); SU#14 Basic Surgical Skills (p.558); SU#15 Biohazard disposal (p.558); SU#16 Minimally invasive General Surgery (p.558)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Nutrition and fluid therapy** (SU12.1, SU12.2, SU12.3) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Transplantation** (SU13.1, SU13.2, SU13.3, SU13.4) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Basic Surgical Skills** (SU14.1, SU14.2, SU14.3, SU14.4) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Biohazard disposal** (SU15.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Minimally invasive General Surgery** (SU16.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `SU12.1`, `SU12.2`, `SU12.3`, `SU13.1`, `SU13.2`, `SU13.3`, `SU13.4`, `SU14.1`, `SU14.2`, `SU14.3`, `SU14.4`, `SU15.1`, `SU16.1` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B28-03.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B28-03` (keep status=`draft`)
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
## Part `B28-04` — SU owning: Trauma … (+4 topic(s)) (19 rows)

- **Data file**: [`parts/B28-04.json`](parts/B28-04.json)
- **PDF pages**: 558–560 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Topic starts**: SU#17 Trauma (p.558); SU#18 Skin and subcutaneous tissue (p.559); SU#19 Developmental anomalies of face, mouth and jaws (p.560); SU#20 Oropharyngeal cancer (p.560); SU#21 Disorders of salivary glands (p.560)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Trauma** (SU17.1, SU17.2, SU17.3, SU17.4, SU17.5, SU17.6, SU17.7, SU17.8, SU17.9, SU17.10) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Skin and subcutaneous tissue** (SU18.1, SU18.2, SU18.3) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Developmental anomalies of face, mouth and jaws** (SU19.1, SU19.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Oropharyngeal cancer** (SU20.1, SU20.2) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Disorders of salivary glands** (SU21.1, SU21.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `SU17.1`, `SU17.2`, `SU17.3`, `SU17.4`, `SU17.5`, `SU17.6`, `SU17.7`, `SU17.8`, `SU17.9`, `SU17.10`, `SU18.1`, `SU18.2`, `SU18.3`, `SU19.1`, `SU19.2`, `SU20.1`, `SU20.2`, `SU21.1`, `SU21.2` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B28-04.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B28-04` (keep status=`draft`)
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
## Part `B28-05` — SU owning: Endocrine General Surgery: Thyroid and parathyroid (2 rows)

- **Data file**: [`parts/B28-05.json`](parts/B28-05.json)
- **PDF pages**: 560–560 | **Subjects**: SU
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-14, F-15, F-17, F-20, F-24 | Assets: Surgical Instrument, Suture & Airway Device Visual Library
- **Same topics in other batches** B29. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/15_SU_general_surgery.md`](../../subjects/15_SU_general_surgery.md)
- **Topic starts**: SU#22 Endocrine General Surgery: Thyroid and parathyroid (p.560)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Endocrine General Surgery: Thyroid and parathyroid** (SU22.1, SU22.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `SU22.1`, `SU22.2` (2 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B28-05.json` owning rows (2) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B28-05` (keep status=`draft`)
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
