# B04 — Execution Checklist (`notes/pages-061-080.md`, PDF pp. 61–80)

- **Source**: `notes/pages-061-080.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `AN`
- **Totals**: **201** owning rows | **0** cross-listings | **15** executable part(s)
- **Adjacent batches**: prev=B03, next=B05
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B04-01` | `owning_competencies` | 61–62 | 19 | 0 | `pending` | — |
| `B04-02` | `owning_competencies` | 62–64 | 17 | 0 | `pending` | — |
| `B04-03` | `owning_competencies` | 64–66 | 18 | 0 | `pending` | — |
| `B04-04` | `owning_competencies` | 66–67 | 15 | 0 | `pending` | — |
| `B04-05` | `owning_competencies` | 67–67 | 1 | 0 | `pending` | — |
| `B04-06` | `owning_competencies` | 69–70 | 14 | 0 | `pending` | — |
| `B04-07` | `owning_competencies` | 72–72 | 2 | 0 | `pending` | — |
| `B04-08` | `owning_competencies` | 74–74 | 1 | 0 | `pending` | — |
| `B04-09` | `owning_competencies` | 74–76 | 18 | 0 | `pending` | — |
| `B04-10` | `owning_competencies` | 76–78 | 18 | 0 | `pending` | — |
| `B04-11` | `owning_competencies` | 78–79 | 18 | 0 | `pending` | — |
| `B04-12` | `owning_competencies` | 80–80 | 11 | 0 | `pending` | — |
| `B04-13` | `owning_competencies` | 67–69 | 14 | 0 | `pending` | — |
| `B04-14` | `owning_competencies` | 70–72 | 17 | 0 | `pending` | — |
| `B04-15` | `owning_competencies` | 72–74 | 18 | 0 | `pending` | — |

---
## Part `B04-01` — AN owning: Face & parotid region … (+4 topic(s)) (19 rows)

- **Data file**: [`parts/B04-01.json`](parts/B04-01.json)
- **PDF pages**: 61–62 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Same topics in other batches** B03. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#29 Posterior triangle of neck (p.61); AN#30 Cranial cavity (p.61); AN#31 Orbit (p.62); AN#32 Anterior Triangle (p.62)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Face & parotid region** (AN28.8, AN28.9, AN28.10) — evaluate Text lesson + visual + formative quiz / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Posterior triangle of neck** (AN29.1, AN29.2, AN29.3, AN29.4) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Cranial cavity** (AN30.1, AN30.2, AN30.3, AN30.4, AN30.5) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Orbit** (AN31.1, AN31.2, AN31.3, AN31.4, AN31.5) — evaluate Interactive 3D bone task + hotspot quiz / Micro-lesson + retrieval-practice MCQ / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Anterior Triangle** (AN32.1, AN32.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN28.8`, `AN28.9`, `AN28.10`, `AN29.1`, `AN29.2`, `AN29.3`, `AN29.4`, `AN30.1`, `AN30.2`, `AN30.3`, `AN30.4`, `AN30.5`, `AN31.1`, `AN31.2`, `AN31.3`, `AN31.4`, `AN31.5`, `AN32.1`, `AN32.2` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-01.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-01` (keep status=`draft`)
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
## Part `B04-02` — AN owning: Temporal and Infratemporal regions … (+2 topic(s)) (17 rows)

- **Data file**: [`parts/B04-02.json`](parts/B04-02.json)
- **PDF pages**: 62–64 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#33 Temporal and Infratemporal regions (p.62); AN#34 Submandibular region (p.63); AN#35 Deep structures in the neck (p.63)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Temporal and Infratemporal regions** (AN33.1, AN33.2, AN33.3, AN33.4, AN33.5) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Submandibular region** (AN34.1, AN34.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Deep structures in the neck** (AN35.1, AN35.2, AN35.3, AN35.4, AN35.5, AN35.6, AN35.7, AN35.8, AN35.9, AN35.10) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN33.1`, `AN33.2`, `AN33.3`, `AN33.4`, `AN33.5`, `AN34.1`, `AN34.2`, `AN35.1`, `AN35.2`, `AN35.3`, `AN35.4`, `AN35.5`, `AN35.6`, `AN35.7`, `AN35.8`, `AN35.9`, `AN35.10` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-02.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-02` (keep status=`draft`)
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
## Part `B04-03` — AN owning: Mouth, Pharynx & Palate … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B04-03.json`](parts/B04-03.json)
- **PDF pages**: 64–66 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Embryology Developmental Sequence Animations (Weeks 1–8 & Organs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#36 Mouth, Pharynx & Palate (p.64); AN#37 Cavity of Nose (p.64); AN#38 Larynx (p.65); AN#39 Tongue (p.65); AN#40 Organs of hearing and equilibrium (p.65)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Mouth, Pharynx & Palate** (AN36.1, AN36.2, AN36.3, AN36.4, AN36.5) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Cavity of Nose** (AN37.1, AN37.2, AN37.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Larynx** (AN38.1, AN38.2, AN38.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Tongue** (AN39.1, AN39.2) — evaluate Animated visual lesson + MCQ/SAQ / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Organs of hearing and equilibrium** (AN40.1, AN40.2, AN40.3, AN40.4, AN40.5) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `AN36.1`, `AN36.2`, `AN36.3`, `AN36.4`, `AN36.5`, `AN37.1`, `AN37.2`, `AN37.3`, `AN38.1`, `AN38.2`, `AN38.3`, `AN39.1`, `AN39.2`, `AN40.1`, `AN40.2`, `AN40.3`, `AN40.4`, `AN40.5` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-03.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-03` (keep status=`draft`)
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
## Part `B04-04` — AN owning: Eyeball … (+2 topic(s)) (15 rows)

- **Data file**: [`parts/B04-04.json`](parts/B04-04.json)
- **PDF pages**: 66–67 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-11, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Histology Virtual Slide Collection (Normal — Phase I); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: AN#41 Eyeball (p.66); AN#42 Back Region (p.66); AN#43 Head & neck Joints, Histology, Development, Radiography & Surface marking (p.66)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Eyeball** (AN41.1, AN41.2, AN41.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Back Region** (AN42.1, AN42.2, AN42.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Head & neck Joints, Histology, Development, Radiography & Surface marking** (AN43.1, AN43.2, AN43.3, AN43.4, AN43.5, AN43.6, AN43.7, AN43.8, AN43.9) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `AN41.1`, `AN41.2`, `AN41.3`, `AN42.1`, `AN42.2`, `AN42.3`, `AN43.1`, `AN43.2`, `AN43.3`, `AN43.4`, `AN43.5`, `AN43.6`, `AN43.7`, `AN43.8`, `AN43.9` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-04.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-04` (keep status=`draft`)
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
## Part `B04-05` — AN owning: Anterior abdominal wall (1 row)

- **Data file**: [`parts/B04-05.json`](parts/B04-05.json)
- **PDF pages**: 67–67 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#44 Anterior abdominal wall (p.67)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anterior abdominal wall** (AN44.1) — evaluate Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `AN44.1` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-05.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-05` (keep status=`draft`)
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
## Part `B04-06` — AN owning: Abdominal cavity (14 rows)

- **Data file**: [`parts/B04-06.json`](parts/B04-06.json)
- **PDF pages**: 69–70 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#47 Abdominal cavity (p.69)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Abdominal cavity** (AN47.1, AN47.2, AN47.3, AN47.4, AN47.5, AN47.6, AN47.7, AN47.8, AN47.9, AN47.10, AN47.11, AN47.12, AN47.13, AN47.14) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter / 3D guided study + MCQ/SAQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `AN47.1`, `AN47.2`, `AN47.3`, `AN47.4`, `AN47.5`, `AN47.6`, `AN47.7`, `AN47.8`, `AN47.9`, `AN47.10`, `AN47.11`, `AN47.12`, `AN47.13`, `AN47.14` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-06.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-06` (keep status=`draft`)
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
## Part `B04-07` — AN owning: Sectional Anatomy (2 rows)

- **Data file**: [`parts/B04-07.json`](parts/B04-07.json)
- **PDF pages**: 72–72 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Female Pelvic Assembly (Ovary, Fallopian Tube, Bladder, Rectum, Pelvis); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#51 Sectional Anatomy (p.72)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Sectional Anatomy** (AN51.1, AN51.2) — evaluate Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- **Codes**: `AN51.1`, `AN51.2` (2 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-07.json` owning rows (2) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-07` (keep status=`draft`)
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
## Part `B04-08` — AN owning: Surface marking (1 row)

- **Data file**: [`parts/B04-08.json`](parts/B04-08.json)
- **PDF pages**: 74–74 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-028`, `MBBS-029`, `MBBS-030`, `MBBS-031`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `MBBS-028` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#55 Surface marking (p.74)

- **Scope** Anatomy pilot. Verify these candidates before linking. Use existing course permissions.
- [ ] **Surface marking** (AN55.1) — evaluate Interactive 3D overlay + click-to-mark quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN55.1` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-08.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-08` (keep status=`draft`)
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
## Part `B04-09` — AN owning: Spinal Cord … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B04-09.json`](parts/B04-09.json)
- **PDF pages**: 74–76 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#57 Spinal Cord (p.74); AN#58 Medulla Oblongata (p.75); AN#59 Pons (p.75); AN#60 Cerebellum (p.75); AN#61 Midbrain (p.76)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Spinal Cord** (AN57.1, AN57.2, AN57.3, AN57.4, AN57.5) — evaluate Text lesson + visual + formative quiz / Interactive 3D bone task + hotspot quiz / Image spotter + plane-correlated explanation / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Medulla Oblongata** (AN58.1, AN58.2, AN58.3, AN58.4) — evaluate Text lesson + visual + formative quiz / Image spotter + plane-correlated explanation / 3D guided study + MCQ/SAQ / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Pons** (AN59.1, AN59.2, AN59.3) — evaluate Text lesson + visual + formative quiz / Image spotter + plane-correlated explanation / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Cerebellum** (AN60.1, AN60.2, AN60.3) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Midbrain** (AN61.1, AN61.2, AN61.3) — evaluate 3D guided study + MCQ/SAQ / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN57.1`, `AN57.2`, `AN57.3`, `AN57.4`, `AN57.5`, `AN58.1`, `AN58.2`, `AN58.3`, `AN58.4`, `AN59.1`, `AN59.2`, `AN59.3`, `AN60.1`, `AN60.2`, `AN60.3`, `AN61.1`, `AN61.2`, `AN61.3` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-09.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-09` (keep status=`draft`)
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
## Part `B04-10` — AN owning: Cranial nerve nuclei & Cerebral hemispheres … (+5 topic(s)) (18 rows)

- **Data file**: [`parts/B04-10.json`](parts/B04-10.json)
- **PDF pages**: 76–78 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-11, F-15, F-19, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Embryology Developmental Sequence Animations (Weeks 1–8 & Organs); Histology Virtual Slide Collection (Normal — Phase I)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: AN#62 Cranial nerve nuclei & Cerebral hemispheres (p.76); AN#63 Ventricular System (p.77); AN#64 Histology & Embryology (p.77); AN#65 Epithelium histology (p.77); AN#66 Connective tissue histology (p.77); AN#67 Muscle histology (p.77)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Cranial nerve nuclei & Cerebral hemispheres** (AN62.1, AN62.2, AN62.3, AN62.4, AN62.5, AN62.6) — evaluate 3D guided study + MCQ/SAQ / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Ventricular System** (AN63.1, AN63.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Histology & Embryology** (AN64.1, AN64.2, AN64.3) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Epithelium histology** (AN65.1, AN65.2) — evaluate Pre-lab brief + supervised logbook entry / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Connective tissue histology** (AN66.1, AN66.2) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Muscle histology** (AN67.1, AN67.2, AN67.3) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `AN62.1`, `AN62.2`, `AN62.3`, `AN62.4`, `AN62.5`, `AN62.6`, `AN63.1`, `AN63.2`, `AN64.1`, `AN64.2`, `AN64.3`, `AN65.1`, `AN65.2`, `AN66.1`, `AN66.2`, `AN67.1`, `AN67.2`, `AN67.3` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-10.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-10` (keep status=`draft`)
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
## Part `B04-11` — AN owning: Nervous tissue histology … (+6 topic(s)) (18 rows)

- **Data file**: [`parts/B04-11.json`](parts/B04-11.json)
- **PDF pages**: 78–79 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-11, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Histology Virtual Slide Collection (Normal — Phase I)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#68 Nervous tissue histology (p.78); AN#69 Blood Vessels (p.78); AN#70 Glands & Lymphoid tissue (p.78); AN#71 Bone & Cartilage (p.78); AN#72 Integumentary System (p.79); AN#73 Chromosomes (p.79); AN#74 Patterns of Inheritance (p.79)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Nervous tissue histology** (AN68.1, AN68.2, AN68.3) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Blood Vessels** (AN69.1, AN69.2, AN69.3) — evaluate Guided annotated slide + OSPE spotter / Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Glands & Lymphoid tissue** (AN70.1, AN70.2) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Bone & Cartilage** (AN71.1, AN71.2) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Integumentary System** (AN72.1) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Chromosomes** (AN73.1, AN73.2, AN73.3) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Patterns of Inheritance** (AN74.1, AN74.2, AN74.3, AN74.4) — evaluate Text lesson + visual + formative quiz / Structured visual lesson + labelling quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN68.1`, `AN68.2`, `AN68.3`, `AN69.1`, `AN69.2`, `AN69.3`, `AN70.1`, `AN70.2`, `AN71.1`, `AN71.2`, `AN72.1`, `AN73.1`, `AN73.2`, `AN73.3`, `AN74.1`, `AN74.2`, `AN74.3`, `AN74.4` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-11.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-11` (keep status=`draft`)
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
## Part `B04-12` — AN owning: Principle of Genetics, Chromosomal Aberrations & Clinical Genetics … (+2 topic(s)) (11 rows)

- **Data file**: [`parts/B04-12.json`](parts/B04-12.json)
- **PDF pages**: 80–80 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Embryology Developmental Sequence Animations (Weeks 1–8 & Organs)
- **Same topics in other batches** B05. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#75 Principle of Genetics, Chromosomal Aberrations & Clinical Genetics (p.80); AN#76 Introduction to embryology (p.80); AN#77 Gametogenesis and fertilization (p.80)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Principle of Genetics, Chromosomal Aberrations & Clinical Genetics** (AN75.1, AN75.2, AN75.3, AN75.4, AN75.5) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Introduction to embryology** (AN76.1, AN76.2) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Gametogenesis and fertilization** (AN77.1, AN77.2, AN77.3, AN77.4) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN75.1`, `AN75.2`, `AN75.3`, `AN75.4`, `AN75.5`, `AN76.1`, `AN76.2`, `AN77.1`, `AN77.2`, `AN77.3`, `AN77.4` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-12.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-12` (keep status=`draft`)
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
## Part `B04-13` — AN owning: Anterior abdominal wall … (+2 topic(s)) (14 rows)

- **Data file**: [`parts/B04-13.json`](parts/B04-13.json)
- **PDF pages**: 67–69 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#45 Posterior abdominal wall (p.68); AN#46 Male external genitalia (p.68)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Anterior abdominal wall** (AN44.2, AN44.3, AN44.4, AN44.5, AN44.6, AN44.7) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Posterior abdominal wall** (AN45.1, AN45.2, AN45.3) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Male external genitalia** (AN46.1, AN46.2, AN46.3, AN46.4, AN46.5) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN44.2`, `AN44.3`, `AN44.4`, `AN44.5`, `AN44.6`, `AN44.7`, `AN45.1`, `AN45.2`, `AN45.3`, `AN46.1`, `AN46.2`, `AN46.3`, `AN46.4`, `AN46.5` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-13.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-13` (keep status=`draft`)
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
## Part `B04-14` — AN owning: Pelvic wall and viscera … (+2 topic(s)) (17 rows)

- **Data file**: [`parts/B04-14.json`](parts/B04-14.json)
- **PDF pages**: 70–72 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-15, F-20, F-24 | Assets: BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Female Pelvic Assembly (Ovary, Fallopian Tube, Bladder, Rectum, Pelvis)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#48 Pelvic wall and viscera (p.70); AN#49 Perineum (p.71); AN#50 Vertebral column (p.71)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pelvic wall and viscera** (AN48.1, AN48.2, AN48.3, AN48.4, AN48.5, AN48.6, AN48.7, AN48.8) — evaluate Interactive 3D bone task + hotspot quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Perineum** (AN49.1, AN49.2, AN49.3, AN49.4, AN49.5) — evaluate Interactive 3D bone task + hotspot quiz / 3D guided study + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Vertebral column** (AN50.1, AN50.2, AN50.3, AN50.4) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN48.1`, `AN48.2`, `AN48.3`, `AN48.4`, `AN48.5`, `AN48.6`, `AN48.7`, `AN48.8`, `AN49.1`, `AN49.2`, `AN49.3`, `AN49.4`, `AN49.5`, `AN50.1`, `AN50.2`, `AN50.3`, `AN50.4` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-14.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-14` (keep status=`draft`)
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
## Part `B04-15` — AN owning: Histology & Embryology … (+4 topic(s)) (18 rows)

- **Data file**: [`parts/B04-15.json`](parts/B04-15.json)
- **PDF pages**: 72–74 | **Subjects**: AN
- **Parent MBBS task IDs**: `MBBS-053`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `S7-AN-PILOT`, `MBBS-033` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-15, F-20, F-24 | Assets: Anatomical Planes & Directional Overlay Shader/Meshes; BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts); Embryology Developmental Sequence Animations (Weeks 1–8 & Organs); Female Pelvic Assembly (Ovary, Fallopian Tube, Bladder, Rectum, Pelvis); Histology Virtual Slide Collection (Normal — Phase I); Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head); Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)
- **Subject blueprint**: [`../../subjects/01_AN_human_anatomy.md`](../../subjects/01_AN_human_anatomy.md)
- **Topic starts**: AN#52 Histology & Embryology (p.72); AN#53 Osteology (p.73); AN#54 Radiodiagnosis (p.73); AN#56 Meninges & CSF (p.74)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Histology & Embryology** (AN52.1, AN52.2, AN52.3, AN52.4, AN52.5, AN52.6, AN52.7, AN52.8) — evaluate Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Osteology** (AN53.1, AN53.2, AN53.3, AN53.4) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- [ ] **Radiodiagnosis** (AN54.1, AN54.2, AN54.3) — evaluate Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- [ ] **Surface marking** (AN55.2) — evaluate Interactive 3D overlay + click-to-mark quiz. Record reuse, draft or hold for each code.
- [ ] **Meninges & CSF** (AN56.1, AN56.2) — evaluate Interactive 3D bone task + hotspot quiz. Record reuse, draft or hold for each code.
- **Codes**: `AN52.1`, `AN52.2`, `AN52.3`, `AN52.4`, `AN52.5`, `AN52.6`, `AN52.7`, `AN52.8`, `AN53.1`, `AN53.2`, `AN53.3`, `AN53.4`, `AN54.1`, `AN54.2`, `AN54.3`, `AN55.2`, `AN56.1`, `AN56.2` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B04-15.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B04-15` (keep status=`draft`)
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
