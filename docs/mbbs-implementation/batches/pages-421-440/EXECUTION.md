# B22 — Execution Checklist (`notes/pages-421-440.md`, PDF pp. 421–440)

- **Source**: `notes/pages-421-440.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `PE`
- **Totals**: **203** owning rows | **0** cross-listings | **12** executable part(s)
- **Adjacent batches**: prev=B21, next=B23
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B22-01` | `owning_competencies` | 421–422 | 20 | 0 | `pending` | — |
| `B22-02` | `owning_competencies` | 422–424 | 16 | 0 | `pending` | — |
| `B22-03` | `owning_competencies` | 424–426 | 19 | 0 | `pending` | — |
| `B22-04` | `owning_competencies` | 426–428 | 20 | 0 | `pending` | — |
| `B22-05` | `owning_competencies` | 428–428 | 1 | 0 | `pending` | — |
| `B22-06` | `owning_competencies` | 428–430 | 19 | 0 | `pending` | — |
| `B22-07` | `owning_competencies` | 430–432 | 20 | 0 | `pending` | — |
| `B22-08` | `owning_competencies` | 432–433 | 16 | 0 | `pending` | — |
| `B22-09` | `owning_competencies` | 434–435 | 20 | 0 | `pending` | — |
| `B22-10` | `owning_competencies` | 436–437 | 20 | 0 | `pending` | — |
| `B22-11` | `owning_competencies` | 437–439 | 18 | 0 | `pending` | — |
| `B22-12` | `owning_competencies` | 439–440 | 14 | 0 | `pending` | — |

---
## Part `B22-01` — PE owning: Common problems related to behavior … (+1 topic(s)) (20 rows)

- **Data file**: [`parts/B22-01.json`](parts/B22-01.json)
- **PDF pages**: 421–422 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams; WHO/IAP Growth Chart & Partograph Interactive Templates
- **Same topics in other batches** B21. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Topic starts**: PE#6 Adolescent Health & common problems related to Adolescent Health (p.421)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Common problems related to behavior** (PE5.5, PE5.6, PE5.7, PE5.8, PE5.9, PE5.10, PE5.11) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **Adolescent Health & common problems related to Adolescent Health** (PE6.1, PE6.2, PE6.3, PE6.4, PE6.5, PE6.6, PE6.7, PE6.8, PE6.9, PE6.10, PE6.11, PE6.12, PE6.13) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario / Worked example + numeric/plot check / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE5.5`, `PE5.6`, `PE5.7`, `PE5.8`, `PE5.9`, `PE5.10`, `PE5.11`, `PE6.1`, `PE6.2`, `PE6.3`, `PE6.4`, `PE6.5`, `PE6.6`, `PE6.7`, `PE6.8`, `PE6.9`, `PE6.10`, `PE6.11`, `PE6.12`, `PE6.13` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-01.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-01` (keep status=`draft`)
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
## Part `B22-02` — PE owning: To promote and support optimal Breast feeding for Infants … (+1 topic(s)) (16 rows)

- **Data file**: [`parts/B22-02.json`](parts/B22-02.json)
- **PDF pages**: 422–424 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`
- **Topic starts**: PE#7 To promote and support optimal Breast feeding for Infants Number of competencies: (11) Number of procedures that require certification: (01) (p.422); PE#8 Complementary Feeding (p.423)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **To promote and support optimal Breast feeding for Infants** (PE7.1, PE7.2, PE7.3, PE7.4, PE7.5, PE7.6, PE7.7, PE7.8, PE7.9, PE7.10, PE7.11) — evaluate Text lesson + visual + formative quiz / Structured lesson + SAQ + MCQ / Pre-lab brief + supervised logbook entry / Micro-lesson + retrieval-practice MCQ / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Complementary Feeding** (PE8.1, PE8.2, PE8.3, PE8.4, PE8.5) — evaluate Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE7.1`, `PE7.2`, `PE7.3`, `PE7.4`, `PE7.5`, `PE7.6`, `PE7.7`, `PE7.8`, `PE7.9`, `PE7.10`, `PE7.11`, `PE8.1`, `PE8.2`, `PE8.3`, `PE8.4`, `PE8.5` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-02.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-02` (keep status=`draft`)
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
## Part `B22-03` — PE owning: Normal nutrition, assessment and monitoring … (+2 topic(s)) (19 rows)

- **Data file**: [`parts/B22-03.json`](parts/B22-03.json)
- **PDF pages**: 424–426 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams; WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: PE#9 Normal nutrition, assessment and monitoring Numbcompetencies : (07) Number of procedures that require certification: (NIL) (p.424); PE#10 Provide nutritional support , assessment and monitoring for common nutritional problems (p.425); PE#11 Obesity in children (p.425)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Normal nutrition, assessment and monitoring** (PE9.1, PE9.2, PE9.3, PE9.4, PE9.5, PE9.6, PE9.7) — evaluate Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Worked example + numeric/plot check / Comparison table + spaced-repetition MCQ. Record reuse, draft or hold for each code.
- [ ] **Provide nutritional support , assessment and monitoring for common nutritional problems** (PE10.1, PE10.2, PE10.3, PE10.4, PE10.5, PE10.6) — evaluate Case-based branching simulation + MCQ / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Obesity in children** (PE11.1, PE11.2, PE11.3, PE11.4, PE11.5, PE11.6) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Worked example + numeric/plot check / Pre-lab brief + supervised logbook entry. Record reuse, draft or hold for each code.
- **Codes**: `PE9.1`, `PE9.2`, `PE9.3`, `PE9.4`, `PE9.5`, `PE9.6`, `PE9.7`, `PE10.1`, `PE10.2`, `PE10.3`, `PE10.4`, `PE10.5`, `PE10.6`, `PE11.1`, `PE11.2`, `PE11.3`, `PE11.4`, `PE11.5`, `PE11.6` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-03.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-03` (keep status=`draft`)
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
## Part `B22-04` — PE owning: Micronutrients in Health and disease-1 (Vitamins ADEK, B Complex and C) (20 rows)

- **Data file**: [`parts/B22-04.json`](parts/B22-04.json)
- **PDF pages**: 426–428 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Topic starts**: PE#12 Micronutrients in Health and disease-1 (Vitamins ADEK, B Complex and C) (p.426)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Micronutrients in Health and disease-1 (Vitamins ADEK, B Complex and C)** (PE12.1, PE12.2, PE12.3, PE12.4, PE12.5, PE12.6, PE12.7, PE12.8, PE12.9, PE12.10, PE12.11, PE12.12, PE12.13, PE12.14, PE12.15, PE12.16, PE12.17, PE12.18, PE12.19, PE12.20) — evaluate Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE12.1`, `PE12.2`, `PE12.3`, `PE12.4`, `PE12.5`, `PE12.6`, `PE12.7`, `PE12.8`, `PE12.9`, `PE12.10`, `PE12.11`, `PE12.12`, `PE12.13`, `PE12.14`, `PE12.15`, `PE12.16`, `PE12.17`, `PE12.18`, `PE12.19`, `PE12.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-04.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-04` (keep status=`draft`)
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
## Part `B22-05` — PE owning: Micronutrients in Health and disease-1 (Vitamins ADEK, B Complex and C) (1 row) [cont.]

- **Data file**: [`parts/B22-05.json`](parts/B22-05.json)
- **PDF pages**: 428–428 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Continuation**: from=`B22-04` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Micronutrients in Health and disease-1 (Vitamins ADEK, B Complex and C)** (PE12.21) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE12.21` (1 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-05.json` owning rows (1) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-05` (keep status=`draft`)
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
## Part `B22-06` — PE owning: Micronutrients in Health and disease -2: Iron, Iodine, Calcium, Magnesium … (+1 topic(s)) (19 rows)

- **Data file**: [`parts/B22-06.json`](parts/B22-06.json)
- **PDF pages**: 428–430 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PE#13 Micronutrients in Health and disease -2: Iron, Iodine, Calcium, Magnesium (p.428); PE#14 Toxic elements and free radicals and oxygen toxicity (p.429)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Micronutrients in Health and disease -2: Iron, Iodine, Calcium, Magnesium** (PE13.1, PE13.2, PE13.3, PE13.4, PE13.5, PE13.6, PE13.7, PE13.8, PE13.9, PE13.10, PE13.11, PE13.12, PE13.13, PE13.14) — evaluate Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- [ ] **Toxic elements and free radicals and oxygen toxicity** (PE14.1, PE14.2, PE14.3, PE14.4, PE14.5) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE13.1`, `PE13.2`, `PE13.3`, `PE13.4`, `PE13.5`, `PE13.6`, `PE13.7`, `PE13.8`, `PE13.9`, `PE13.10`, `PE13.11`, `PE13.12`, `PE13.13`, `PE13.14`, `PE14.1`, `PE14.2`, `PE14.3`, `PE14.4`, `PE14.5` (19 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-06.json` owning rows (19) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-06` (keep status=`draft`)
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
## Part `B22-07` — PE owning: Fluid and electrolyte balance … (+3 topic(s)) (20 rows)

- **Data file**: [`parts/B22-07.json`](parts/B22-07.json)
- **PDF pages**: 430–432 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Topic starts**: PE#15 Fluid and electrolyte balance (p.430); PE#16 Integrated Management of Neonatal and Childhood Illnesses (IMNCI) Guideline (p.430); PE#17 The National Health programs, NHM (p.431); PE#18 The National Health Programs: RCH (p.431)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Fluid and electrolyte balance** (PE15.1, PE15.2, PE15.3, PE15.4, PE15.5, PE15.6, PE15.7) — evaluate Structured lesson + SAQ + MCQ / Case-based branching simulation + MCQ / Worked example + numeric/plot check / Case-linked lab worksheet + MCQ/SAQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Integrated Management of Neonatal and Childhood Illnesses (IMNCI) Guideline** (PE16.1, PE16.2, PE16.3) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **The National Health programs, NHM** (PE17.1, PE17.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- [ ] **The National Health Programs: RCH** (PE18.1, PE18.2, PE18.3, PE18.4, PE18.5, PE18.6, PE18.7, PE18.8) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE15.1`, `PE15.2`, `PE15.3`, `PE15.4`, `PE15.5`, `PE15.6`, `PE15.7`, `PE16.1`, `PE16.2`, `PE16.3`, `PE17.1`, `PE17.2`, `PE18.1`, `PE18.2`, `PE18.3`, `PE18.4`, `PE18.5`, `PE18.6`, `PE18.7`, `PE18.8` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-07.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-07` (keep status=`draft`)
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
## Part `B22-08` — PE owning: National Programs, RCH - Universal Immunizations program (16 rows)

- **Data file**: [`parts/B22-08.json`](parts/B22-08.json)
- **PDF pages**: 432–433 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`, `MBBS-061`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists; Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `CERT_COL_H`, `EDITION_CHECK`
- **Topic starts**: PE#19 National Programs, RCH - Universal Immunizations program (p.432)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **National Programs, RCH - Universal Immunizations program** (PE19.1, PE19.2, PE19.3, PE19.4, PE19.5, PE19.6, PE19.7, PE19.8, PE19.9, PE19.10, PE19.11, PE19.12, PE19.13, PE19.14, PE19.15, PE19.16) — evaluate Text lesson + visual + formative quiz / Drug table + rubric-checked exercise / Micro-lesson + retrieval-practice MCQ / Structured lesson + SAQ + MCQ / Pre-lab brief + supervised logbook entry / Role-play prep script + AETCOM scenario / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- **Codes**: `PE19.1`, `PE19.2`, `PE19.3`, `PE19.4`, `PE19.5`, `PE19.6`, `PE19.7`, `PE19.8`, `PE19.9`, `PE19.10`, `PE19.11`, `PE19.12`, `PE19.13`, `PE19.14`, `PE19.15`, `PE19.16` (16 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-08.json` owning rows (16) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-08` (keep status=`draft`)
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
## Part `B22-09` — PE owning: Care of the Normal New born, and High risk New born (20 rows)

- **Data file**: [`parts/B22-09.json`](parts/B22-09.json)
- **PDF pages**: 434–435 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams; WHO/IAP Growth Chart & Partograph Interactive Templates
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PE#20 Care of the Normal New born, and High risk New born (p.433)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Care of the Normal New born, and High risk New born** (PE20.1, PE20.2, PE20.3, PE20.4, PE20.5, PE20.6, PE20.7, PE20.8, PE20.9, PE20.10, PE20.11, PE20.12, PE20.13, PE20.14, PE20.15, PE20.16, PE20.17, PE20.18, PE20.19, PE20.20) — evaluate Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Step-by-step demo + simulation prep / Role-play prep script + AETCOM scenario / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `PE20.1`, `PE20.2`, `PE20.3`, `PE20.4`, `PE20.5`, `PE20.6`, `PE20.7`, `PE20.8`, `PE20.9`, `PE20.10`, `PE20.11`, `PE20.12`, `PE20.13`, `PE20.14`, `PE20.15`, `PE20.16`, `PE20.17`, `PE20.18`, `PE20.19`, `PE20.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-09.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-09` (keep status=`draft`)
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
## Part `B22-10` — PE owning: Genito-Urinary system … (+1 topic(s)) (20 rows)

- **Data file**: [`parts/B22-10.json`](parts/B22-10.json)
- **PDF pages**: 436–437 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Topic starts**: PE#21 Genito-Urinary system (p.435); PE#22 Approach to and recognition of a child with possible Rheumatologic problem (p.437)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Genito-Urinary system** (PE21.1, PE21.2, PE21.3, PE21.4, PE21.5, PE21.6, PE21.7, PE21.8, PE21.9, PE21.10, PE21.11, PE21.12, PE21.13, PE21.14, PE21.15, PE21.16, PE21.17) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Case-linked lab worksheet + MCQ/SAQ / Image spotter + plane-correlated explanation / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- [ ] **Approach to and recognition of a child with possible Rheumatologic problem** (PE22.1, PE22.2, PE22.3) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `PE21.1`, `PE21.2`, `PE21.3`, `PE21.4`, `PE21.5`, `PE21.6`, `PE21.7`, `PE21.8`, `PE21.9`, `PE21.10`, `PE21.11`, `PE21.12`, `PE21.13`, `PE21.14`, `PE21.15`, `PE21.16`, `PE21.17`, `PE22.1`, `PE22.2`, `PE22.3` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-10.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-10` (keep status=`draft`)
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
## Part `B22-11` — PE owning: Cardiovascular system- Heart Diseases (18 rows)

- **Data file**: [`parts/B22-11.json`](parts/B22-11.json)
- **PDF pages**: 437–439 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-18, F-19, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `AETCOM_LINKED`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: PE#23 Cardiovascular system- Heart Diseases (p.437)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Cardiovascular system- Heart Diseases** (PE23.1, PE23.2, PE23.3, PE23.4, PE23.5, PE23.6, PE23.7, PE23.8, PE23.9, PE23.10, PE23.11, PE23.12, PE23.13, PE23.14, PE23.15, PE23.16, PE23.17, PE23.18) — evaluate Case-based branching simulation + MCQ / Step-by-step demo + simulation prep / Text lesson + visual + formative quiz / Drug table + rubric-checked exercise / Image spotter + plane-correlated explanation / Case-linked lab worksheet + MCQ/SAQ / ECG strip trainer + clinical vignette / Structured lesson + SAQ + MCQ / Micro-lesson + retrieval-practice MCQ / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `PE23.1`, `PE23.2`, `PE23.3`, `PE23.4`, `PE23.5`, `PE23.6`, `PE23.7`, `PE23.8`, `PE23.9`, `PE23.10`, `PE23.11`, `PE23.12`, `PE23.13`, `PE23.14`, `PE23.15`, `PE23.16`, `PE23.17`, `PE23.18` (18 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-11.json` owning rows (18) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-11` (keep status=`draft`)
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
## Part `B22-12` — PE owning: Diarrhoeal diseases and Dehydration (14 rows)

- **Data file**: [`parts/B22-12.json`](parts/B22-12.json)
- **PDF pages**: 439–440 | **Subjects**: PE
- **Parent MBBS task IDs**: `MBBS-056`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-039`, `MBBS-044` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-14, F-15, F-17, F-20, F-24 | Assets: Pediatric / Newborn Reference Organ Diagrams
- **Same topics in other batches** B23. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/11_PE_pediatrics.md`](../../subjects/11_PE_pediatrics.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: PE#24 Diarrhoeal diseases and Dehydration (p.439)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Diarrhoeal diseases and Dehydration** (PE24.1, PE24.2, PE24.3, PE24.4, PE24.5, PE24.6, PE24.7, PE24.8, PE24.9, PE24.10, PE24.11, PE24.12, PE24.13, PE24.14) — evaluate Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ. Record reuse, draft or hold for each code.
- **Codes**: `PE24.1`, `PE24.2`, `PE24.3`, `PE24.4`, `PE24.5`, `PE24.6`, `PE24.7`, `PE24.8`, `PE24.9`, `PE24.10`, `PE24.11`, `PE24.12`, `PE24.13`, `PE24.14` (14 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B22-12.json` owning rows (14) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B22-12` (keep status=`draft`)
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
