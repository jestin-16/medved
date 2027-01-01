# B32 — Execution Checklist (`notes/pages-621-640.md`, PDF pp. 621–640)

- **Source**: `notes/pages-621-640.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `OG`
- **Totals**: **92** owning rows | **73** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B31, next=B33
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B32-01` | `owning_competencies` | 621–623 | 17 | 0 | `pending` | — |
| `B32-02` | `owning_competencies` | 623–626 | 20 | 0 | `pending` | — |
| `B32-03` | `owning_competencies` | 626–628 | 20 | 0 | `pending` | — |
| `B32-04` | `owning_competencies` | 629–629 | 4 | 0 | `pending` | — |
| `B32-05` | `owning_competencies` | 629–631 | 20 | 0 | `pending` | — |
| `B32-06` | `owning_competencies` | 631–632 | 11 | 0 | `pending` | — |
| `B32-07` | `integration_cross_listings` | 633–635 | 0 | 30 | `pending` | — |
| `B32-08` | `integration_cross_listings` | 635–639 | 0 | 30 | `pending` | — |
| `B32-09` | `integration_cross_listings` | 639–640 | 0 | 13 | `pending` | — |

---
## Part `B32-01` — OG owning: Labour … (+4 topic(s)) (17 rows)

- **Data file**: [`parts/B32-01.json`](parts/B32-01.json)
- **PDF pages**: 621–623 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv); WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `CERT_COL_H`
- **Topic starts**: OG#13 Labour (p.621); OG#14 Abnormal Lie and Presentation; Maternal Pelvis (p.621); OG#15 Operative obstetrics (p.622); OG#16 Complications of the third stage (p.622); OG#17 Lactation (p.623)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Labour** (OG13.1, OG13.2, OG13.3, OG13.4, OG13.5) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- [ ] **Abnormal Lie and Presentation; Maternal Pelvis** (OG14.1, OG14.2, OG14.3, OG14.4) — evaluate Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Operative obstetrics** (OG15.1, OG15.2) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Complications of the third stage** (OG16.1, OG16.2, OG16.3) — evaluate Case-based branching simulation + MCQ / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- [ ] **Lactation** (OG17.1, OG17.2, OG17.3) — evaluate Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OG13.1`, `OG13.2`, `OG13.3`, `OG13.4`, `OG13.5`, `OG14.1`, `OG14.2`, `OG14.3`, `OG14.4`, `OG15.1`, `OG15.2`, `OG16.1`, `OG16.2`, `OG16.3`, `OG17.1`, `OG17.2`, `OG17.3` (17 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-01.json` owning rows (17) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-01` (keep status=`draft`)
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
## Part `B32-02` — OG owning: Care of the new born … (+7 topic(s)) (20 rows)

- **Data file**: [`parts/B32-02.json`](parts/B32-02.json)
- **PDF pages**: 623–626 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: OG#18 Care of the new born (p.623); OG#19 Normal and abnormal puerperium. (p.624); OG#20 Medical termination of pregnancy (p.624); OG#21 Contraception (p.625); OG#22 Vaginal discharge (p.625); OG#23 Normal and abnormal puberty (p.625); OG#24 Abnormal uterine bleeding (p.626); OG#25 Amenorrhea (p.626)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Care of the new born** (OG18.1, OG18.2, OG18.3, OG18.4) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Normal and abnormal puerperium.** (OG19.1, OG19.2, OG19.3, OG19.4) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Medical termination of pregnancy** (OG20.1, OG20.2, OG20.3) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- [ ] **Contraception** (OG21.1, OG21.2) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Vaginal discharge** (OG22.1, OG22.2) — evaluate Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Normal and abnormal puberty** (OG23.1, OG23.2, OG23.3) — evaluate Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Abnormal uterine bleeding** (OG24.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Amenorrhea** (OG25.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `OG18.1`, `OG18.2`, `OG18.3`, `OG18.4`, `OG19.1`, `OG19.2`, `OG19.3`, `OG19.4`, `OG20.1`, `OG20.2`, `OG20.3`, `OG21.1`, `OG21.2`, `OG22.1`, `OG22.2`, `OG23.1`, `OG23.2`, `OG23.3`, `OG24.1`, `OG25.1` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-02.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-02` (keep status=`draft`)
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
## Part `B32-03` — OG owning: Genital injuries and fistulae … (+7 topic(s)) (20 rows)

- **Data file**: [`parts/B32-03.json`](parts/B32-03.json)
- **PDF pages**: 626–628 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `BLANK_TL`
- **Topic starts**: OG#26 Genital injuries and fistulae (p.626); OG#27 Genital infections (p.626); OG#28 Infertility (p.627); OG#29 Uterine fibroids (p.627); OG#30 PCOS and hirsutism (p.627); OG#31 Uterine prolapse (p.628); OG#32 Menopause (p.628); OG#33 Benign, Pre-malignant (CIN) and Malignant Lesions of the Cervix (p.628)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Genital injuries and fistulae** (OG26.1, OG26.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Genital infections** (OG27.1, OG27.2, OG27.3, OG27.4) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Infertility** (OG28.1, OG28.2, OG28.3, OG28.4) — evaluate Case-based branching simulation + MCQ / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Uterine fibroids** (OG29.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **PCOS and hirsutism** (OG30.1, OG30.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Uterine prolapse** (OG31.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Menopause** (OG32.1, OG32.2) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Benign, Pre-malignant (CIN) and Malignant Lesions of the Cervix** (OG33.1, OG33.2, OG33.3, OG33.4) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `OG26.1`, `OG26.2`, `OG27.1`, `OG27.2`, `OG27.3`, `OG27.4`, `OG28.1`, `OG28.2`, `OG28.3`, `OG28.4`, `OG29.1`, `OG30.1`, `OG30.2`, `OG31.1`, `OG32.1`, `OG32.2`, `OG33.1`, `OG33.2`, `OG33.3`, `OG33.4` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-03` (keep status=`draft`)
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
## Part `B32-04` — OG owning: Benign and malignant diseases of the uterus and the ovaries (4 rows)

- **Data file**: [`parts/B32-04.json`](parts/B32-04.json)
- **PDF pages**: 629–629 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Topic starts**: OG#34 Benign and malignant diseases of the uterus and the ovaries (p.629)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Benign and malignant diseases of the uterus and the ovaries** (OG34.1, OG34.2, OG34.3, OG34.4) — evaluate Case-based branching simulation + MCQ / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `OG34.1`, `OG34.2`, `OG34.3`, `OG34.4` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-04.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-04` (keep status=`draft`)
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
## Part `B32-05` — OG owning: Obstetrics & Gynecological skills - I … (+1 topic(s)) (20 rows)

- **Data file**: [`parts/B32-05.json`](parts/B32-05.json)
- **PDF pages**: 629–631 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: OG#35 Obstetrics & Gynecological skills - I (p.629); OG#36 Obstetrics & Gynecological skills - II (p.631)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Obstetrics & Gynecological skills - I** (OG35.1, OG35.2, OG35.3, OG35.4, OG35.5, OG35.6, OG35.7, OG35.8, OG35.9, OG35.10, OG35.11, OG35.12, OG35.13, OG35.14, OG35.15, OG35.16, OG35.17) — evaluate Step-by-step demo + simulation prep / Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- [ ] **Obstetrics & Gynecological skills - II** (OG36.1, OG36.2, OG36.3) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Guided annotated slide + OSPE spotter. Record reuse, draft or hold for each code.
- **Codes**: `OG35.1`, `OG35.2`, `OG35.3`, `OG35.4`, `OG35.5`, `OG35.6`, `OG35.7`, `OG35.8`, `OG35.9`, `OG35.10`, `OG35.11`, `OG35.12`, `OG35.13`, `OG35.14`, `OG35.15`, `OG35.16`, `OG35.17`, `OG36.1`, `OG36.2`, `OG36.3` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-05.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-05` (keep status=`draft`)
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
## Part `B32-06` — OG owning: Obstetrics & Gynecological skills - III … (+1 topic(s)) (11 rows)

- **Data file**: [`parts/B32-06.json`](parts/B32-06.json)
- **PDF pages**: 631–632 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-07, F-08, F-09, F-14, F-15, F-17, F-20, F-24 | Assets: HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv); WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Topic starts**: OG#37 Obstetrics & Gynecological skills - III (p.631); OG#38 Should observe (p.632)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Obstetrics & Gynecological skills - III** (OG37.1, OG37.2, OG37.3, OG37.4, OG37.5, OG37.6, OG37.7) — evaluate Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Should observe** (OG38.1, OG38.2, OG38.3, OG38.4) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `OG37.1`, `OG37.2`, `OG37.3`, `OG37.4`, `OG37.5`, `OG37.6`, `OG37.7`, `OG38.1`, `OG38.2`, `OG38.3`, `OG38.4` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B32-06.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B32-06` (keep status=`draft`)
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
## Part `B32-07` — OG integration links (30 cross-listings, pp. 633–635)

- **Data file**: [`parts/B32-07.json`](parts/B32-07.json)
- **PDF pages**: 633–635 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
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
## Part `B32-08` — OG integration links (30 cross-listings, pp. 635–639)

- **Data file**: [`parts/B32-08.json`](parts/B32-08.json)
- **PDF pages**: 635–639 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Continuation**: from=`B32-07` | continues_next=`True`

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
## Part `B32-09` — OG integration links (13 cross-listings, pp. 639–640)

- **Data file**: [`parts/B32-09.json`](parts/B32-09.json)
- **PDF pages**: 639–640 | **Subjects**: OG
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/18_OG_obstetrics_gynaecology.md`](../../subjects/18_OG_obstetrics_gynaecology.md)
- **Continuation**: from=`B32-08` | continues_next=`False`

- **Expected results** 13 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 13 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
