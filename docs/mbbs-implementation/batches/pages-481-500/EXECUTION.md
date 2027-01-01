# B25 — Execution Checklist (`notes/pages-481-500.md`, PDF pp. 481–500)

- **Source**: `notes/pages-481-500.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `DR`, `PM`, `PS`
- **Totals**: **97** owning rows | **57** cross-listings | **10** executable part(s)
- **Adjacent batches**: prev=B24, next=B26
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B25-01` | `owning_competencies` | 481–481 | 5 | 0 | `pending` | — |
| `B25-02` | `owning_competencies` | 488–489 | 18 | 0 | `pending` | — |
| `B25-03` | `owning_competencies` | 490–491 | 14 | 0 | `pending` | — |
| `B25-04` | `owning_competencies` | 491–492 | 14 | 0 | `pending` | — |
| `B25-05` | `owning_competencies` | 492–494 | 19 | 0 | `pending` | — |
| `B25-06` | `owning_competencies` | 494–495 | 8 | 0 | `pending` | — |
| `B25-07` | `owning_competencies` | 499–500 | 19 | 0 | `pending` | — |
| `B25-08` | `integration_cross_listings` | 496–497 | 0 | 12 | `pending` | — |
| `B25-09` | `integration_cross_listings` | 481–484 | 0 | 30 | `pending` | — |
| `B25-10` | `integration_cross_listings` | 484–486 | 0 | 15 | `pending` | — |

---
## Part `B25-01` — PS owning: Miscellaneous (5 rows)

- **Data file**: [`parts/B25-01.json`](parts/B25-01.json)
- **PDF pages**: 481–481 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Same topics in other batches** B24. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`, `SOURCE_TRUNCATED`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Miscellaneous** (PS19.2, PS19.3, PS19.4, PS19.5, PS19.6) — evaluate Admin/faculty review card / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PS19.2`, `PS19.3`, `PS19.4`, `PS19.5`, `PS19.6` (5 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-01.json` owning rows (5) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-01` (keep status=`draft`)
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
## Part `B25-02` — DR owning: Acne … (+6 topic(s)) (18 rows)

- **Data file**: [`parts/B25-02.json`](parts/B25-02.json)
- **PDF pages**: 488–489 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-17, F-20, F-24 | Assets: Dermatology Diverse-Skin-Tone Clinical Photo Atlas
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)
- **Topic starts**: DR#1 Acne (p.488); DR#2 Vitiligo (p.488); DR#3 Papulosquamous disorders (p.488); DR#4 Lichen Planus (p.488); DR#5 Scabies (p.489); DR#6 Pediculosis (p.489); DR#7 Fungal Infections (p.489)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Acne** (DR1.1, DR1.2, DR1.3) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Vitiligo** (DR2.1, DR2.2) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Papulosquamous disorders** (DR3.1, DR3.2, DR3.3) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Lichen Planus** (DR4.1, DR4.2) — evaluate Visual pattern library + diagnostic MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Scabies** (DR5.1, DR5.2, DR5.3) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Pediculosis** (DR6.1, DR6.2) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Fungal Infections** (DR7.1, DR7.2, DR7.3) — evaluate Visual pattern library + diagnostic MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `DR1.1`, `DR1.2`, `DR1.3`, `DR2.1`, `DR2.2`, `DR3.1`, `DR3.2`, `DR3.3`, `DR4.1`, `DR4.2`, `DR5.1`, `DR5.2`, `DR5.3`, `DR6.1`, `DR6.2`, `DR7.1`, `DR7.2`, `DR7.3` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-02.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-02` (keep status=`draft`)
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
## Part `B25-03` — DR owning: Viral infections … (+1 topic(s)) (14 rows)

- **Data file**: [`parts/B25-03.json`](parts/B25-03.json)
- **PDF pages**: 490–491 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-17, F-20, F-24 | Assets: Dermatology Diverse-Skin-Tone Clinical Photo Atlas
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: DR#8 Viral infections (p.489); DR#9 Leprosy (p.490)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Viral infections** (DR8.1, DR8.2, DR8.3, DR8.4, DR8.5, DR8.6, DR8.7) — evaluate Visual pattern library + diagnostic MCQ / Guided annotated slide + OSPE spotter / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Leprosy** (DR9.1, DR9.2, DR9.3, DR9.4, DR9.5, DR9.6, DR9.7) — evaluate Visual pattern library + diagnostic MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `DR8.1`, `DR8.2`, `DR8.3`, `DR8.4`, `DR8.5`, `DR8.6`, `DR8.7`, `DR9.1`, `DR9.2`, `DR9.3`, `DR9.4`, `DR9.5`, `DR9.6`, `DR9.7` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-03.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-03` (keep status=`draft`)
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
## Part `B25-04` — DR owning: Sexually Transmitted Diseases … (+1 topic(s)) (14 rows)

- **Data file**: [`parts/B25-04.json`](parts/B25-04.json)
- **PDF pages**: 491–492 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-17, F-20, F-24 | Assets: Dermatology Diverse-Skin-Tone Clinical Photo Atlas
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)
- **Topic starts**: DR#10 Sexually Transmitted Diseases (p.491); DR#11 HIV (p.492)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Sexually Transmitted Diseases** (DR10.1, DR10.2, DR10.3, DR10.4, DR10.5, DR10.6, DR10.7, DR10.8, DR10.9, DR10.10, DR10.11) — evaluate Visual pattern library + diagnostic MCQ / Guided annotated slide + OSPE spotter / Role-play prep script + AETCOM scenario / Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **HIV** (DR11.1, DR11.2, DR11.3) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- **Codes**: `DR10.1`, `DR10.2`, `DR10.3`, `DR10.4`, `DR10.5`, `DR10.6`, `DR10.7`, `DR10.8`, `DR10.9`, `DR10.10`, `DR10.11`, `DR11.1`, `DR11.2`, `DR11.3` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-04.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-04` (keep status=`draft`)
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
## Part `B25-05` — DR owning: Dermatitis and Eczema … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B25-05.json`](parts/B25-05.json)
- **PDF pages**: 492–494 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-17, F-20, F-24 | Assets: Dermatology Diverse-Skin-Tone Clinical Photo Atlas
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)
- **Topic starts**: DR#12 Dermatitis and Eczema (p.492); DR#13 Vesicubullous Lesions (p.493); DR#14 Urticaria Angioedema (p.493); DR#15 Pyoderma (p.494)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Dermatitis and Eczema** (DR12.1, DR12.2, DR12.3, DR12.4, DR12.5, DR12.6, DR12.7) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Vesicubullous Lesions** (DR13.1, DR13.2, DR13.3) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Urticaria Angioedema** (DR14.1, DR14.2, DR14.3, DR14.4, DR14.5) — evaluate Text lesson + visual + formative quiz / Visual pattern library + diagnostic MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Pyoderma** (DR15.1, DR15.2, DR15.3, DR15.4) — evaluate Visual pattern library + diagnostic MCQ / Guided annotated slide + OSPE spotter / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `DR12.1`, `DR12.2`, `DR12.3`, `DR12.4`, `DR12.5`, `DR12.6`, `DR12.7`, `DR13.1`, `DR13.2`, `DR13.3`, `DR14.1`, `DR14.2`, `DR14.3`, `DR14.4`, `DR14.5`, `DR15.1`, `DR15.2`, `DR15.3`, `DR15.4` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-05.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-05` (keep status=`draft`)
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
## Part `B25-06` — DR owning: Collagen Vascular disease … (+2 topic(s)) (8 rows)

- **Data file**: [`parts/B25-06.json`](parts/B25-06.json)
- **PDF pages**: 494–495 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-10, F-15, F-17, F-20, F-24 | Assets: Dermatology Diverse-Skin-Tone Clinical Photo Atlas
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)
- **Topic starts**: DR#16 Collagen Vascular disease (p.494); DR#17 Nutritional Deficiencies and Skin (p.495); DR#18 Systemic diseases and the skin (p.495)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Collagen Vascular disease** (DR16.1, DR16.2) — evaluate Visual pattern library + diagnostic MCQ. Record reuse, draft or hold for each code.
- [ ] **Nutritional Deficiencies and Skin** (DR17.1, DR17.2, DR17.3, DR17.4) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Systemic diseases and the skin** (DR18.1, DR18.2) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `DR16.1`, `DR16.2`, `DR17.1`, `DR17.2`, `DR17.3`, `DR17.4`, `DR18.1`, `DR18.2` (8 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-06.json` owning rows (8) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-06` (keep status=`draft`)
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
## Part `B25-07` — PM owning: Introduction to Physical Medicine … (+3 topic(s)) (19 rows)

- **Data file**: [`parts/B25-07.json`](parts/B25-07.json)
- **PDF pages**: 499–500 | **Subjects**: PM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-20, F-24
- **Same topics in other batches** B26. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/14_PM_pmr.md`](../../subjects/14_PM_pmr.md)
- **Review / defect flags**: `BLANK_ASSESS`, `EDITION_CHECK`
- **Topic starts**: PM#1 Introduction to Physical Medicine (p.499); PM#2 Cerebrovascular accident (p.499); PM#3 Cerebral Palsy Number ocompetencies: (07) Number of procedures that require certification: (NIL) (p.499); PM#4 Musculoskeletal system Number of competencies : (05) Number of procedures that require certification: (NIL) (p.500)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Introduction to Physical Medicine** (PM1.1, PM1.2, PM1.3, PM1.4) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Cerebrovascular accident** (PM2.1, PM2.2, PM2.3, PM2.4) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Cerebral Palsy** (PM3.1, PM3.2, PM3.3, PM3.4, PM3.5, PM3.6, PM3.7) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Musculoskeletal system** (PM4.1, PM4.2, PM4.3, PM4.4) — evaluate Text lesson + visual + formative quiz / Image spotter + plane-correlated explanation / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PM1.1`, `PM1.2`, `PM1.3`, `PM1.4`, `PM2.1`, `PM2.2`, `PM2.3`, `PM2.4`, `PM3.1`, `PM3.2`, `PM3.3`, `PM3.4`, `PM3.5`, `PM3.6`, `PM3.7`, `PM4.1`, `PM4.2`, `PM4.3`, `PM4.4` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B25-07.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B25-07` (keep status=`draft`)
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
## Part `B25-08` — DR integration links (12 cross-listings, pp. 496–497)

- **Data file**: [`parts/B25-08.json`](parts/B25-08.json)
- **PDF pages**: 496–497 | **Subjects**: DR
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/13_DR_dermatology.md`](../../subjects/13_DR_dermatology.md)

- **Expected results** 12 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 12 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
## Part `B25-09` — PS integration links (30 cross-listings, pp. 481–484)

- **Data file**: [`parts/B25-09.json`](parts/B25-09.json)
- **PDF pages**: 481–484 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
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
## Part `B25-10` — PS integration links (15 cross-listings, pp. 484–486)

- **Data file**: [`parts/B25-10.json`](parts/B25-10.json)
- **PDF pages**: 484–486 | **Subjects**: PS
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/12_PS_psychiatry.md`](../../subjects/12_PS_psychiatry.md)
- **Continuation**: from=`B25-09` | continues_next=`False`

- **Expected results** 15 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 15 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
