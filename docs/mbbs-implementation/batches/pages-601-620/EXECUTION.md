# B31 — Execution Checklist (`notes/pages-601-620.md`, PDF pp. 601–620)

- **Source**: `notes/pages-601-620.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `EN`, `OG`
- **Totals**: **110** owning rows | **44** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B30, next=B32
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B31-01` | `owning_competencies` | 601–602 | 17 | 0 | `pending` | — |
| `B31-02` | `owning_competencies` | 602–603 | 6 | 0 | `pending` | — |
| `B31-03` | `owning_competencies` | 603–605 | 20 | 0 | `pending` | — |
| `B31-04` | `owning_competencies` | 605–608 | 20 | 0 | `pending` | — |
| `B31-05` | `owning_competencies` | 608–609 | 13 | 0 | `pending` | — |
| `B31-06` | `owning_competencies` | 616–618 | 18 | 0 | `pending` | — |
| `B31-07` | `owning_competencies` | 618–620 | 16 | 0 | `pending` | — |
| `B31-08` | `integration_cross_listings` | 609–612 | 0 | 30 | `pending` | — |
| `B31-09` | `integration_cross_listings` | 612–613 | 0 | 14 | `pending` | — |

---
## Part `B31-01` — EN owning: Anatomy and Physiology of ear, nose, throat, head & neck … (+1 topic(s)) (17 rows)

- **Data file**: [`parts/B31-01.json`](parts/B31-01.json)
- **PDF pages**: 601–602 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-14, F-15, F-20, F-24 | Assets: 3D Inner Ear, Middle Ear & Larynx Detailed Models; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: EN#1 Anatomy and Physiology of ear, nose, throat, head & neck (p.601); EN#2 Clinical Skills (p.601)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anatomy and Physiology of ear, nose, throat, head & neck** (EN1.1, EN1.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Clinical Skills** (EN2.1, EN2.2, EN2.3, EN2.4, EN2.5, EN2.6, EN2.7, EN2.8, EN2.9, EN2.10, EN2.11, EN2.12, EN2.13, EN2.14, EN2.15) — evaluate Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `EN1.1`, `EN1.2`, `EN2.1`, `EN2.2`, `EN2.3`, `EN2.4`, `EN2.5`, `EN2.6`, `EN2.7`, `EN2.8`, `EN2.9`, `EN2.10`, `EN2.11`, `EN2.12`, `EN2.13`, `EN2.14`, `EN2.15` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-01.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-01` (keep status=`draft`)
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
## Part `B31-02` — EN owning: Diagnostic and Therapeutic procedures in ENT (6 rows)

- **Data file**: [`parts/B31-02.json`](parts/B31-02.json)
- **PDF pages**: 602–603 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-14, F-15, F-20, F-24 | Assets: 3D Inner Ear, Middle Ear & Larynx Detailed Models; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Topic starts**: EN#3 Diagnostic and Therapeutic procedures in ENT (p.602)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diagnostic and Therapeutic procedures in ENT** (EN3.1, EN3.2, EN3.3, EN3.4, EN3.5, EN3.6) — evaluate Guided annotated slide + OSPE spotter / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `EN3.1`, `EN3.2`, `EN3.3`, `EN3.4`, `EN3.5`, `EN3.6` (6 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-02.json` owning rows (6) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-02` (keep status=`draft`)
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
## Part `B31-03` — EN owning: Management of diseases of ear, nose & throat (20 rows)

- **Data file**: [`parts/B31-03.json`](parts/B31-03.json)
- **PDF pages**: 603–605 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-14, F-15, F-20, F-24 | Assets: 3D Inner Ear, Middle Ear & Larynx Detailed Models; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Topic starts**: EN#4 Management of diseases of ear, nose & throat (p.603)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Management of diseases of ear, nose & throat** (EN4.1, EN4.2, EN4.3, EN4.4, EN4.5, EN4.6, EN4.7, EN4.8, EN4.9, EN4.10, EN4.11, EN4.12, EN4.13, EN4.14, EN4.15, EN4.16, EN4.17, EN4.18, EN4.19, EN4.20) — evaluate Step-by-step demo + simulation prep / Structured visual lesson + labelling quiz / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `EN4.1`, `EN4.2`, `EN4.3`, `EN4.4`, `EN4.5`, `EN4.6`, `EN4.7`, `EN4.8`, `EN4.9`, `EN4.10`, `EN4.11`, `EN4.12`, `EN4.13`, `EN4.14`, `EN4.15`, `EN4.16`, `EN4.17`, `EN4.18`, `EN4.19`, `EN4.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-03` (keep status=`draft`)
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
## Part `B31-04` — EN owning: Management of diseases of ear, nose & throat (20 rows) [cont.]

- **Data file**: [`parts/B31-04.json`](parts/B31-04.json)
- **PDF pages**: 605–608 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-14, F-15, F-20, F-24 | Assets: 3D Inner Ear, Middle Ear & Larynx Detailed Models; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Continuation**: from=`B31-03` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Management of diseases of ear, nose & throat** (EN4.21, EN4.22, EN4.23, EN4.24, EN4.25, EN4.26, EN4.27, EN4.28, EN4.29, EN4.30, EN4.31, EN4.32, EN4.33, EN4.34, EN4.35, EN4.36, EN4.37, EN4.38, EN4.39, EN4.40) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `EN4.21`, `EN4.22`, `EN4.23`, `EN4.24`, `EN4.25`, `EN4.26`, `EN4.27`, `EN4.28`, `EN4.29`, `EN4.30`, `EN4.31`, `EN4.32`, `EN4.33`, `EN4.34`, `EN4.35`, `EN4.36`, `EN4.37`, `EN4.38`, `EN4.39`, `EN4.40` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-04.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-04` (keep status=`draft`)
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
## Part `B31-05` — EN owning: Management of diseases of ear, nose & throat (13 rows) [cont.]

- **Data file**: [`parts/B31-05.json`](parts/B31-05.json)
- **PDF pages**: 608–609 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-14, F-15, F-20, F-24 | Assets: 3D Inner Ear, Middle Ear & Larynx Detailed Models; Ophthalmology Fundus & ENT Otoscopy Photo Packs
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Continuation**: from=`B31-04` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Management of diseases of ear, nose & throat** (EN4.41, EN4.42, EN4.43, EN4.44, EN4.45, EN4.46, EN4.47, EN4.48, EN4.49, EN4.50, EN4.51, EN4.52, EN4.53) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `EN4.41`, `EN4.42`, `EN4.43`, `EN4.44`, `EN4.45`, `EN4.46`, `EN4.47`, `EN4.48`, `EN4.49`, `EN4.50`, `EN4.51`, `EN4.52`, `EN4.53` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-05.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-05` (keep status=`draft`)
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
## Part `B31-06` — OG owning: Demographic and Vital Statistics … (+7 topic(s)) (18 rows)

- **Data file**: [`parts/B31-06.json`](parts/B31-06.json)
- **PDF pages**: 616–618 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: OG#1 Demographic and Vital Statistics (p.616); OG#2 Anatomy of the female reproductive tract (Basic anatomy and embryology) (p.616); OG#3 Physiology of conception (p.616); OG#4 Development of the fetus and the placenta (p.616); OG#5 Preconception counselling (p.617); OG#6 Diagnosis of pregnancy (p.617); OG#7 Maternal Changes in pregnancy (p.617); OG#8 Antenatal Care (p.617)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Demographic and Vital Statistics** (OG1.1, OG1.2, OG1.3) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Anatomy of the female reproductive tract (Basic anatomy and embryology)** (OG2.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Physiology of conception** (OG3.1) — evaluate Animated visual lesson + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Development of the fetus and the placenta** (OG4.1) — evaluate Animated visual lesson + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Preconception counselling** (OG5.1, OG5.2) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Diagnosis of pregnancy** (OG6.1) — evaluate Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Maternal Changes in pregnancy** (OG7.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Antenatal Care** (OG8.1, OG8.2, OG8.3, OG8.4, OG8.5, OG8.6, OG8.7, OG8.8) — evaluate Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `OG1.1`, `OG1.2`, `OG1.3`, `OG2.1`, `OG3.1`, `OG4.1`, `OG5.1`, `OG5.2`, `OG6.1`, `OG7.1`, `OG8.1`, `OG8.2`, `OG8.3`, `OG8.4`, `OG8.5`, `OG8.6`, `OG8.7`, `OG8.8` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-06.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-06` (keep status=`draft`)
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
## Part `B31-07` — OG owning: Complications in early pregnancy … (+3 topic(s)) (16 rows)

- **Data file**: [`parts/B31-07.json`](parts/B31-07.json)
- **PDF pages**: 618–620 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `BLANK_ASSESS`, `EDITION_CHECK`
- **Topic starts**: OG#9 Complications in early pregnancy (p.618); OG#10 Antepartum haemorrhage (p.619); OG#11 Multiple pregnancies (p.619); OG#12 Medical Disorders in pregnancy (p.619)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Complications in early pregnancy** (OG9.1, OG9.2, OG9.3, OG9.4, OG9.5) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Antepartum haemorrhage** (OG10.1, OG10.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Multiple pregnancies** (OG11.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Medical Disorders in pregnancy** (OG12.1, OG12.2, OG12.3, OG12.4, OG12.5, OG12.6, OG12.7, OG12.8) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OG9.1`, `OG9.2`, `OG9.3`, `OG9.4`, `OG9.5`, `OG10.1`, `OG10.2`, `OG11.1`, `OG12.1`, `OG12.2`, `OG12.3`, `OG12.4`, `OG12.5`, `OG12.6`, `OG12.7`, `OG12.8` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B31-07.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B31-07` (keep status=`draft`)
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
## Part `B31-08` — EN integration links (30 cross-listings, pp. 609–612)

- **Data file**: [`parts/B31-08.json`](parts/B31-08.json)
- **PDF pages**: 609–612 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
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
## Part `B31-09` — EN integration links (14 cross-listings, pp. 612–613)

- **Data file**: [`parts/B31-09.json`](parts/B31-09.json)
- **PDF pages**: 612–613 | **Subjects**: EN
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/17_EN_ent.md`](../../subjects/17_EN_ent.md)
- **Continuation**: from=`B31-08` | continues_next=`False`

- **Expected results** 14 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 14 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
