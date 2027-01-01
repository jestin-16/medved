# B03 — Execution Checklist (`notes/pages-041-060.md`, PDF pp. 41–60)

- **Source**: `notes/pages-041-060.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `AN`
- **Totals**: **184** owning rows | **0** cross-listings | **14** executable part(s)
- **Adjacent batches**: prev=B02, next=B04
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B03-01` | `owning_competencies` | 43–43 | 1 | 0 | `pending` | — |
| `B03-02` | `owning_competencies` | 44–45 | 19 | 0 | `pending` | — |
| `B03-03` | `owning_competencies` | 45–46 | 9 | 0 | `pending` | — |
| `B03-04` | `owning_competencies` | 46–48 | 19 | 0 | `pending` | — |
| `B03-05` | `owning_competencies` | 48–50 | 15 | 0 | `pending` | — |
| `B03-06` | `owning_competencies` | 50–52 | 17 | 0 | `pending` | — |
| `B03-07` | `owning_competencies` | 52–53 | 16 | 0 | `pending` | — |
| `B03-08` | `owning_competencies` | 53–55 | 17 | 0 | `pending` | — |
| `B03-09` | `owning_competencies` | 55–57 | 18 | 0 | `pending` | — |
| `B03-10` | `owning_competencies` | 57–58 | 13 | 0 | `pending` | — |
| `B03-11` | `owning_competencies` | 58–59 | 9 | 0 | `pending` | — |
| `B03-12` | `owning_competencies` | 60–60 | 7 | 0 | `pending` | — |
| `B03-13` | `owning_competencies` | 43–44 | 15 | 0 | `pending` | — |
| `B03-14` | `owning_competencies` | 59–60 | 9 | 0 | `pending` | — |

---
## Part `B03-01` — AN owning: Anatomical terminology (1 row)

- **Data file**: [`parts/B03-01.json`](parts/B03-01.json)
- **PDF pages**: 43–43 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#1 Anatomical terminology (p.43)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anatomical terminology** (AN1.1) — evaluate Interactive 3D overlay + click-to-mark quiz. Record reuse, draft or hold for each code.
- [ ] For AN1.1 inspect the existing planes lesson, `learning/anatomy.py` and `frontend/atlas.js`. Draft a plane-identification exercise with a three-choice check in the assessment pass, explained retry and keyboard-only text route. Confirm Nursing results remain separate.
- **Codes**: `AN1.1` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-01.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-01` (keep status=`draft`)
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
## Part `B03-02` — AN owning: General features of the cardiovascular system … (+2 topic(s)) (19 rows)

- **Data file**: [`parts/B03-02.json`](parts/B03-02.json)
- **PDF pages**: 44–45 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#5 General features of the cardiovascular system (p.44); AN#6 General Features of lymphatic system (p.44); AN#7 Introduction to the nervous system (p.45)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **General features of the cardiovascular system** (AN5.1, AN5.2, AN5.3, AN5.4, AN5.5, AN5.6, AN5.7, AN5.8) — evaluate Comparison table + spaced-repetition MCQ / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **General Features of lymphatic system** (AN6.1, AN6.2, AN6.3) — evaluate Micro-lesson + retrieval-practice MCQ / Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Introduction to the nervous system** (AN7.1, AN7.2, AN7.3, AN7.4, AN7.5, AN7.6, AN7.7, AN7.8) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN5.1`, `AN5.2`, `AN5.3`, `AN5.4`, `AN5.5`, `AN5.6`, `AN5.7`, `AN5.8`, `AN6.1`, `AN6.2`, `AN6.3`, `AN7.1`, `AN7.2`, `AN7.3`, `AN7.4`, `AN7.5`, `AN7.6`, `AN7.7`, `AN7.8` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-02.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-02` (keep status=`draft`)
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
## Part `B03-03` — AN owning: Features of individual bones (Upper Limb) … (+1 topic(s)) (9 rows)

- **Data file**: [`parts/B03-03.json`](parts/B03-03.json)
- **PDF pages**: 45–46 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#8 Features of individual bones (Upper Limb) (p.45); AN#9 Pectoral region (p.46)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Features of individual bones (Upper Limb)** (AN8.1, AN8.2, AN8.3, AN8.4, AN8.5, AN8.6) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Pectoral region** (AN9.1, AN9.2, AN9.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN8.1`, `AN8.2`, `AN8.3`, `AN8.4`, `AN8.5`, `AN8.6`, `AN9.1`, `AN9.2`, `AN9.3` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-03.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-03` (keep status=`draft`)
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
## Part `B03-04` — AN owning: Axilla, Shoulder and Scapular region … (+1 topic(s)) (19 rows)

- **Data file**: [`parts/B03-04.json`](parts/B03-04.json)
- **PDF pages**: 46–48 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#10 Axilla, Shoulder and Scapular region (p.46); AN#11 Arm & Cubital fossa (p.47)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Axilla, Shoulder and Scapular region** (AN10.1, AN10.2, AN10.3, AN10.4, AN10.5, AN10.6, AN10.7, AN10.8, AN10.9, AN10.10, AN10.11, AN10.12, AN10.13) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Arm & Cubital fossa** (AN11.1, AN11.2, AN11.3, AN11.4, AN11.5, AN11.6) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN10.1`, `AN10.2`, `AN10.3`, `AN10.4`, `AN10.5`, `AN10.6`, `AN10.7`, `AN10.8`, `AN10.9`, `AN10.10`, `AN10.11`, `AN10.12`, `AN10.13`, `AN11.1`, `AN11.2`, `AN11.3`, `AN11.4`, `AN11.5`, `AN11.6` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-04.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-04` (keep status=`draft`)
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
## Part `B03-05` — AN owning: Forearm & hand (15 rows)

- **Data file**: [`parts/B03-05.json`](parts/B03-05.json)
- **PDF pages**: 48–50 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#12 Forearm & hand (p.48)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Forearm & hand** (AN12.1, AN12.2, AN12.3, AN12.4, AN12.5, AN12.6, AN12.7, AN12.8, AN12.9, AN12.10, AN12.11, AN12.12, AN12.13, AN12.14, AN12.15) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN12.1`, `AN12.2`, `AN12.3`, `AN12.4`, `AN12.5`, `AN12.6`, `AN12.7`, `AN12.8`, `AN12.9`, `AN12.10`, `AN12.11`, `AN12.12`, `AN12.13`, `AN12.14`, `AN12.15` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-05.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-05` (keep status=`draft`)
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
## Part `B03-06` — AN owning: General Features, Joints, radiographs & surface marking … (+2 topic(s)) (17 rows)

- **Data file**: [`parts/B03-06.json`](parts/B03-06.json)
- **PDF pages**: 50–52 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#13 General Features, Joints, radiographs & surface marking (p.50); AN#14 Features of individual bones (Lower Limb) (p.51); AN#15 Front & Medial side of thigh (p.51)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **General Features, Joints, radiographs & surface marking** (AN13.1, AN13.2, AN13.3, AN13.4, AN13.5, AN13.6, AN13.7, AN13.8) — evaluate Interactive 3D bone task + hotspot quiz / Image spotter + plane-correlated explanation / Interactive 3D overlay + click-to-mark quiz. Record reuse, draft or hold for each code.
- [ ] **Features of individual bones (Lower Limb)** (AN14.1, AN14.2, AN14.3, AN14.4) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Front & Medial side of thigh** (AN15.1, AN15.2, AN15.3, AN15.4, AN15.5) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN13.1`, `AN13.2`, `AN13.3`, `AN13.4`, `AN13.5`, `AN13.6`, `AN13.7`, `AN13.8`, `AN14.1`, `AN14.2`, `AN14.3`, `AN14.4`, `AN15.1`, `AN15.2`, `AN15.3`, `AN15.4`, `AN15.5` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-06.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-06` (keep status=`draft`)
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
## Part `B03-07` — AN owning: Gluteal region & back of thigh … (+2 topic(s)) (16 rows)

- **Data file**: [`parts/B03-07.json`](parts/B03-07.json)
- **PDF pages**: 52–53 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#16 Gluteal region & back of thigh (p.52); AN#17 Hip Joint (p.52); AN#18 Knee joint, Anterolateral compartment of leg & dorsum of foot (p.53)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Gluteal region & back of thigh** (AN16.1, AN16.2, AN16.3, AN16.4, AN16.5, AN16.6) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Hip Joint** (AN17.1, AN17.2, AN17.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Knee joint, Anterolateral compartment of leg & dorsum of foot** (AN18.1, AN18.2, AN18.3, AN18.4, AN18.5, AN18.6, AN18.7) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN16.1`, `AN16.2`, `AN16.3`, `AN16.4`, `AN16.5`, `AN16.6`, `AN17.1`, `AN17.2`, `AN17.3`, `AN18.1`, `AN18.2`, `AN18.3`, `AN18.4`, `AN18.5`, `AN18.6`, `AN18.7` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-07.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-07` (keep status=`draft`)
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
## Part `B03-08` — AN owning: Back of Leg & Sole … (+1 topic(s)) (17 rows)

- **Data file**: [`parts/B03-08.json`](parts/B03-08.json)
- **PDF pages**: 53–55 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#19 Back of Leg & Sole (p.53); AN#20 General Features, Joints, radiographs & surface marking (p.54)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Back of Leg & Sole** (AN19.1, AN19.2, AN19.3, AN19.4, AN19.5, AN19.6, AN19.7) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **General Features, Joints, radiographs & surface marking** (AN20.1, AN20.2, AN20.3, AN20.4, AN20.5, AN20.6, AN20.7, AN20.8, AN20.9, AN20.10) — evaluate Interactive 3D bone task + hotspot quiz / Interactive 3D overlay + click-to-mark quiz / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `AN19.1`, `AN19.2`, `AN19.3`, `AN19.4`, `AN19.5`, `AN19.6`, `AN19.7`, `AN20.1`, `AN20.2`, `AN20.3`, `AN20.4`, `AN20.5`, `AN20.6`, `AN20.7`, `AN20.8`, `AN20.9`, `AN20.10` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-08.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-08` (keep status=`draft`)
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
## Part `B03-09` — AN owning: Thoracic cage … (+1 topic(s)) (18 rows)

- **Data file**: [`parts/B03-09.json`](parts/B03-09.json)
- **PDF pages**: 55–57 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#21 Thoracic cage (p.55); AN#22 Heart & Pericardium (p.56)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Thoracic cage** (AN21.1, AN21.2, AN21.3, AN21.4, AN21.5, AN21.6, AN21.7, AN21.8, AN21.9, AN21.10, AN21.11) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Heart & Pericardium** (AN22.1, AN22.2, AN22.3, AN22.4, AN22.5, AN22.6, AN22.7) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN21.1`, `AN21.2`, `AN21.3`, `AN21.4`, `AN21.5`, `AN21.6`, `AN21.7`, `AN21.8`, `AN21.9`, `AN21.10`, `AN21.11`, `AN22.1`, `AN22.2`, `AN22.3`, `AN22.4`, `AN22.5`, `AN22.6`, `AN22.7` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-09.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-09` (keep status=`draft`)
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
## Part `B03-10` — AN owning: Mediastinum … (+1 topic(s)) (13 rows)

- **Data file**: [`parts/B03-10.json`](parts/B03-10.json)
- **PDF pages**: 57–58 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#23 Mediastinum (p.57); AN#24 Lungs & Trachea (p.58)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Mediastinum** (AN23.1, AN23.2, AN23.3, AN23.4, AN23.5, AN23.6, AN23.7) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Lungs & Trachea** (AN24.1, AN24.2, AN24.3, AN24.4, AN24.5, AN24.6) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN23.1`, `AN23.2`, `AN23.3`, `AN23.4`, `AN23.5`, `AN23.6`, `AN23.7`, `AN24.1`, `AN24.2`, `AN24.3`, `AN24.4`, `AN24.5`, `AN24.6` (13 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-10.json` owning rows (13) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-10` (keep status=`draft`)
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
## Part `B03-11` — AN owning: Thorax (9 rows)

- **Data file**: [`parts/B03-11.json`](parts/B03-11.json)
- **PDF pages**: 58–59 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-11, F-15, F-19, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Embryology Developmental Sequence Animations (Weeks 1–8 & Organs); Histology Virtual Slide Collection (Normal — Phase I); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Review / defect flags**: `CERT_COL_H`, `CERT_WITH_NON_P_LEVEL`
- **Topic starts**: AN#25 Thorax (p.58)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Thorax** (AN25.1, AN25.2, AN25.3, AN25.4, AN25.5, AN25.6, AN25.7, AN25.8, AN25.9) — evaluate Pre-lab brief + supervised logbook entry / Interactive 3D bone task + hotspot quiz / Animated visual lesson + MCQ/SAQ / 3D guided study + MCQ/SAQ / Image spotter + plane-correlated explanation / Interactive 3D overlay + click-to-mark quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN25.1`, `AN25.2`, `AN25.3`, `AN25.4`, `AN25.5`, `AN25.6`, `AN25.7`, `AN25.8`, `AN25.9` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-11.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-11` (keep status=`draft`)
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
## Part `B03-12` — AN owning: Face & parotid region (7 rows)

- **Data file**: [`parts/B03-12.json`](parts/B03-12.json)
- **PDF pages**: 60–60 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Same topics in other batches** B04. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#28 Face & parotid region (p.60)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Face & parotid region** (AN28.1, AN28.2, AN28.3, AN28.4, AN28.5, AN28.6, AN28.7) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN28.1`, `AN28.2`, `AN28.3`, `AN28.4`, `AN28.5`, `AN28.6`, `AN28.7` (7 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-12.json` owning rows (7) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-12` (keep status=`draft`)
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
## Part `B03-13` — AN owning: Anatomical terminology … (+3 topic(s)) (15 rows)

- **Data file**: [`parts/B03-13.json`](parts/B03-13.json)
- **PDF pages**: 43–44 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#2 General features of bones & Joints (p.43); AN#3 General features of Muscle (p.43); AN#4 General features of skin and fascia (p.43)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anatomical terminology** (AN1.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **General features of bones & Joints** (AN2.1, AN2.2, AN2.3, AN2.4, AN2.5, AN2.6) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **General features of Muscle** (AN3.1, AN3.2, AN3.3) — evaluate 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **General features of skin and fascia** (AN4.1, AN4.2, AN4.3, AN4.4, AN4.5) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN1.2`, `AN2.1`, `AN2.2`, `AN2.3`, `AN2.4`, `AN2.5`, `AN2.6`, `AN3.1`, `AN3.2`, `AN3.3`, `AN4.1`, `AN4.2`, `AN4.3`, `AN4.4`, `AN4.5` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-13.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-13` (keep status=`draft`)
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
## Part `B03-14` — AN owning: Skull osteology … (+1 topic(s)) (9 rows)

- **Data file**: [`parts/B03-14.json`](parts/B03-14.json)
- **PDF pages**: 59–60 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#26 Skull osteology (p.59); AN#27 Scalp (p.60)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Skull osteology** (AN26.1, AN26.2, AN26.3, AN26.4, AN26.5, AN26.6, AN26.7) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Scalp** (AN27.1, AN27.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN26.1`, `AN26.2`, `AN26.3`, `AN26.4`, `AN26.5`, `AN26.6`, `AN26.7`, `AN27.1`, `AN27.2` (9 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B03-14.json` owning rows (9) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B03-14` (keep status=`draft`)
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
