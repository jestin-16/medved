# B07 — Execution Checklist (`notes/pages-121-140.md`, PDF pp. 121–140)

- **Source**: `notes/pages-121-140.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `BI`, `PH`
- **Totals**: **100** owning rows | **82** cross-listings | **10** executable part(s)
- **Adjacent batches**: prev=B06, next=B08
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B07-01` | `owning_competencies` | 122–123 | 18 | 0 | `pending` | — |
| `B07-02` | `owning_competencies` | 123–124 | 12 | 0 | `pending` | — |
| `B07-03` | `owning_competencies` | 125–126 | 15 | 0 | `pending` | — |
| `B07-04` | `owning_competencies` | 126–128 | 20 | 0 | `pending` | — |
| `B07-05` | `owning_competencies` | 128–130 | 20 | 0 | `pending` | — |
| `B07-06` | `owning_competencies` | 131–131 | 4 | 0 | `pending` | — |
| `B07-07` | `owning_competencies` | 140–140 | 11 | 0 | `pending` | — |
| `B07-08` | `integration_cross_listings` | 131–134 | 0 | 30 | `pending` | — |
| `B07-09` | `integration_cross_listings` | 134–137 | 0 | 30 | `pending` | — |
| `B07-10` | `integration_cross_listings` | 137–138 | 0 | 22 | `pending` | — |

---
## Part `B07-01` — BI owning: Basic Biochemistry … (+2 topic(s)) (18 rows)

- **Data file**: [`parts/B07-01.json`](parts/B07-01.json)
- **PDF pages**: 122–123 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-20, F-24 | Assets: Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Topic starts**: BI#1 Basic Biochemistry (p.122); BI#2 Enzyme (p.122); BI#3 Chemistry and Metabolism of Carbohydrates (p.122)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Basic Biochemistry** (BI1.1) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Enzyme** (BI2.1, BI2.2, BI2.3, BI2.4, BI2.5, BI2.6, BI2.7) — evaluate Clickable pathway diagram + vignette quiz. Record reuse, draft or hold for each code.
- [ ] **Chemistry and Metabolism of Carbohydrates** (BI3.1, BI3.2, BI3.3, BI3.4, BI3.5, BI3.6, BI3.7, BI3.8, BI3.9, BI3.10) — evaluate Clickable pathway diagram + vignette quiz. Record reuse, draft or hold for each code.
- **Codes**: `BI1.1`, `BI2.1`, `BI2.2`, `BI2.3`, `BI2.4`, `BI2.5`, `BI2.6`, `BI2.7`, `BI3.1`, `BI3.2`, `BI3.3`, `BI3.4`, `BI3.5`, `BI3.6`, `BI3.7`, `BI3.8`, `BI3.9`, `BI3.10` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-01.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-01` (keep status=`draft`)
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
## Part `B07-02` — BI owning: Chemistry and Metabolism of Lipids … (+1 topic(s)) (12 rows)

- **Data file**: [`parts/B07-02.json`](parts/B07-02.json)
- **PDF pages**: 123–124 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-20, F-24 | Assets: Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Topic starts**: BI#4 Chemistry and Metabolism of Lipids (p.123); BI#5 Chemistry and Metabolism of Proteins (p.124)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Chemistry and Metabolism of Lipids** (BI4.1, BI4.2, BI4.3, BI4.4, BI4.5, BI4.6, BI4.7) — evaluate Clickable pathway diagram + vignette quiz. Record reuse, draft or hold for each code.
- [ ] **Chemistry and Metabolism of Proteins** (BI5.1, BI5.2, BI5.3, BI5.4, BI5.5) — evaluate Clickable pathway diagram + vignette quiz. Record reuse, draft or hold for each code.
- **Codes**: `BI4.1`, `BI4.2`, `BI4.3`, `BI4.4`, `BI4.5`, `BI4.6`, `BI4.7`, `BI5.1`, `BI5.2`, `BI5.3`, `BI5.4`, `BI5.5` (12 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-02.json` owning rows (12) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-02` (keep status=`draft`)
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
## Part `B07-03` — BI owning: Metabolism and homeostasis (15 rows)

- **Data file**: [`parts/B07-03.json`](parts/B07-03.json)
- **PDF pages**: 125–126 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-20, F-24 | Assets: Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Topic starts**: BI#6 Metabolism and homeostasis (p.124)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Metabolism and homeostasis** (BI6.1, BI6.2, BI6.3, BI6.4, BI6.5, BI6.6, BI6.7, BI6.8, BI6.9, BI6.10, BI6.11, BI6.12, BI6.13, BI6.14, BI6.15) — evaluate Clickable pathway diagram + vignette quiz / Interactive graph exercise + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `BI6.1`, `BI6.2`, `BI6.3`, `BI6.4`, `BI6.5`, `BI6.6`, `BI6.7`, `BI6.8`, `BI6.9`, `BI6.10`, `BI6.11`, `BI6.12`, `BI6.13`, `BI6.14`, `BI6.15` (15 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-03.json` owning rows (15) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-03` (keep status=`draft`)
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
## Part `B07-04` — BI owning: Molecular biology … (+3 topic(s)) (20 rows)

- **Data file**: [`parts/B07-04.json`](parts/B07-04.json)
- **PDF pages**: 126–128 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-20, F-24 | Assets: Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Topic starts**: BI#7 Molecular biology (p.126); BI#8 Nutrition (p.127); BI#9 Extracellular Matrix (p.127); BI#10 Oncogenesis and immunity (p.127)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Molecular biology** (BI7.1, BI7.2, BI7.3, BI7.4, BI7.5, BI7.6, BI7.7) — evaluate Clickable pathway diagram + vignette quiz / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Nutrition** (BI8.1, BI8.2, BI8.3, BI8.4, BI8.5) — evaluate Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Extracellular Matrix** (BI9.1, BI9.2, BI9.3) — evaluate Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Oncogenesis and immunity** (BI10.1, BI10.2, BI10.3, BI10.4, BI10.5) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `BI7.1`, `BI7.2`, `BI7.3`, `BI7.4`, `BI7.5`, `BI7.6`, `BI7.7`, `BI8.1`, `BI8.2`, `BI8.3`, `BI8.4`, `BI8.5`, `BI9.1`, `BI9.2`, `BI9.3`, `BI10.1`, `BI10.2`, `BI10.3`, `BI10.4`, `BI10.5` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-04.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-04` (keep status=`draft`)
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
## Part `B07-05` — BI owning: Biochemical Laboratory Tests (20 rows)

- **Data file**: [`parts/B07-05.json`](parts/B07-05.json)
- **PDF pages**: 128–130 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Review / defect flags**: `CERT_COL_H`, `CERT_WITH_NON_P_LEVEL`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: BI#11 Biochemical Laboratory Tests (p.128)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Biochemical Laboratory Tests** (BI11.1, BI11.2, BI11.3, BI11.4, BI11.5, BI11.6, BI11.7, BI11.8, BI11.9, BI11.10, BI11.11, BI11.12, BI11.13, BI11.14, BI11.15, BI11.16, BI11.17, BI11.18, BI11.19, BI11.20) — evaluate Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Pre-lab brief + supervised logbook entry / Interactive graph exercise + MCQ/SAQ / Structured lesson + SAQ + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `BI11.1`, `BI11.2`, `BI11.3`, `BI11.4`, `BI11.5`, `BI11.6`, `BI11.7`, `BI11.8`, `BI11.9`, `BI11.10`, `BI11.11`, `BI11.12`, `BI11.13`, `BI11.14`, `BI11.15`, `BI11.16`, `BI11.17`, `BI11.18`, `BI11.19`, `BI11.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-05.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-05` (keep status=`draft`)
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
## Part `B07-06` — BI owning: Biochemical Laboratory Tests (4 rows) [cont.]

- **Data file**: [`parts/B07-06.json`](parts/B07-06.json)
- **PDF pages**: 131–131 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-054`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-036`, `MBBS-038` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-13, F-15, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Metabolic & Molecular Pathway Interactive Diagrams
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Review / defect flags**: `CERT_COL_H`, `CERT_WITH_NON_P_LEVEL`
- **Continuation**: from=`B07-05` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Biochemical Laboratory Tests** (BI11.21, BI11.22, BI11.23, BI11.24) — evaluate Pre-lab brief + supervised logbook entry / Case-linked lab worksheet + MCQ/SAQ / Worked example + numeric/plot check / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `BI11.21`, `BI11.22`, `BI11.23`, `BI11.24` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-06.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-06` (keep status=`draft`)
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
## Part `B07-07` — PH owning: Pharmacology (11 rows)

- **Data file**: [`parts/B07-07.json`](parts/B07-07.json)
- **PDF pages**: 140–140 | **Subjects**: PH
- **Parent MBBS task IDs**: `MBBS-055`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-037`, `MBBS-043` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Same topics in other batches** B08. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/04_PH_pharmacology.md`](../../subjects/04_PH_pharmacology.md)
- **Topic starts**: PH#1 KNOWLEDGE: Topic: Pharmacology (p.140)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Pharmacology** (PH1.1, PH1.2, PH1.3, PH1.4, PH1.5, PH1.6, PH1.7, PH1.8, PH1.9, PH1.10, PH1.11) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Drug table + rubric-checked exercise. Record reuse, draft or hold for each code.
- **Codes**: `PH1.1`, `PH1.2`, `PH1.3`, `PH1.4`, `PH1.5`, `PH1.6`, `PH1.7`, `PH1.8`, `PH1.9`, `PH1.10`, `PH1.11` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B07-07.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B07-07` (keep status=`draft`)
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
## Part `B07-08` — BI integration links (30 cross-listings, pp. 131–134)

- **Data file**: [`parts/B07-08.json`](parts/B07-08.json)
- **PDF pages**: 131–134 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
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
## Part `B07-09` — BI integration links (30 cross-listings, pp. 134–137)

- **Data file**: [`parts/B07-09.json`](parts/B07-09.json)
- **PDF pages**: 134–137 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Continuation**: from=`B07-08` | continues_next=`True`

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
## Part `B07-10` — BI integration links (22 cross-listings, pp. 137–138)

- **Data file**: [`parts/B07-10.json`](parts/B07-10.json)
- **PDF pages**: 137–138 | **Subjects**: BI
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/03_BI_biochemistry.md`](../../subjects/03_BI_biochemistry.md)
- **Continuation**: from=`B07-09` | continues_next=`False`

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
