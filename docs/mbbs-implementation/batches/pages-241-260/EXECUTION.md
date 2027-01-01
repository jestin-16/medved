# B13 — Execution Checklist (`notes/pages-241-260.md`, PDF pp. 241–260)

- **Source**: `notes/pages-241-260.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: `FM`
- **Totals**: **107** owning rows | **24** cross-listings | **9** executable part(s)
- **Adjacent batches**: prev=B12, next=B14
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B13-01` | `owning_competencies` | 241–243 | 20 | 0 | `pending` | — |
| `B13-02` | `owning_competencies` | 243–243 | 4 | 0 | `pending` | — |
| `B13-03` | `owning_competencies` | 244–245 | 20 | 0 | `pending` | — |
| `B13-04` | `owning_competencies` | 246–246 | 10 | 0 | `pending` | — |
| `B13-05` | `owning_competencies` | 246–249 | 20 | 0 | `pending` | — |
| `B13-06` | `owning_competencies` | 249–251 | 11 | 0 | `pending` | — |
| `B13-07` | `owning_competencies` | 252–254 | 20 | 0 | `pending` | — |
| `B13-08` | `owning_competencies` | 254–254 | 2 | 0 | `pending` | — |
| `B13-09` | `integration_cross_listings` | 254–257 | 0 | 24 | `pending` | — |

---
## Part `B13-01` — FM owning: Clinical Forensic Medicine (20 rows)

- **Data file**: [`parts/B13-01.json`](parts/B13-01.json)
- **PDF pages**: 241–243 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Same topics in other batches** B12. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Clinical Forensic Medicine** (FM3.10, FM3.11, FM3.12, FM3.13, FM3.14, FM3.15, FM3.16, FM3.17, FM3.18, FM3.19, FM3.20, FM3.21, FM3.22, FM3.23, FM3.24, FM3.25, FM3.26, FM3.27, FM3.28, FM3.29) — evaluate Case-linked lab worksheet + MCQ/SAQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ / Structured lesson + SAQ + MCQ / Role-play prep script + AETCOM scenario / Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- **Codes**: `FM3.10`, `FM3.11`, `FM3.12`, `FM3.13`, `FM3.14`, `FM3.15`, `FM3.16`, `FM3.17`, `FM3.18`, `FM3.19`, `FM3.20`, `FM3.21`, `FM3.22`, `FM3.23`, `FM3.24`, `FM3.25`, `FM3.26`, `FM3.27`, `FM3.28`, `FM3.29` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-01.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-01` (keep status=`draft`)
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
## Part `B13-02` — FM owning: Clinical Forensic Medicine (4 rows) [cont.]

- **Data file**: [`parts/B13-02.json`](parts/B13-02.json)
- **PDF pages**: 243–243 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Same topics in other batches** B12. Reuse topic IDs and keep this part scoped to its own rows.
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Continuation**: from=`B13-01` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Clinical Forensic Medicine** (FM3.30, FM3.31, FM3.32, FM3.33) — evaluate Case-based branching simulation + MCQ / Text lesson + visual + formative quiz / Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `FM3.30`, `FM3.31`, `FM3.32`, `FM3.33` (4 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-02.json` owning rows (4) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-02` (keep status=`draft`)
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
## Part `B13-03` — FM owning: Medical Jurisprudence (Medical Law and ethics) (20 rows)

- **Data file**: [`parts/B13-03.json`](parts/B13-03.json)
- **PDF pages**: 244–245 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`, `EDITION_CHECK`
- **Topic starts**: FM#4 Medical Jurisprudence (Medical Law and ethics) (p.244)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Medical Jurisprudence (Medical Law and ethics)** (FM4.1, FM4.2, FM4.3, FM4.4, FM4.5, FM4.6, FM4.7, FM4.8, FM4.9, FM4.10, FM4.11, FM4.12, FM4.13, FM4.14, FM4.15, FM4.16, FM4.17, FM4.18, FM4.19, FM4.20) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `FM4.1`, `FM4.2`, `FM4.3`, `FM4.4`, `FM4.5`, `FM4.6`, `FM4.7`, `FM4.8`, `FM4.9`, `FM4.10`, `FM4.11`, `FM4.12`, `FM4.13`, `FM4.14`, `FM4.15`, `FM4.16`, `FM4.17`, `FM4.18`, `FM4.19`, `FM4.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-03.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-03` (keep status=`draft`)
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
## Part `B13-04` — FM owning: Medical Jurisprudence (Medical Law and ethics) (10 rows) [cont.]

- **Data file**: [`parts/B13-04.json`](parts/B13-04.json)
- **PDF pages**: 246–246 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`, `MBBS-060`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-19, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `AETCOM_LINKED`
- **Continuation**: from=`B13-03` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Medical Jurisprudence (Medical Law and ethics)** (FM4.21, FM4.22, FM4.23, FM4.24, FM4.25, FM4.26, FM4.27, FM4.28, FM4.29, FM4.30) — evaluate Role-play prep script + AETCOM scenario. Record reuse, draft or hold for each code.
- **Codes**: `FM4.21`, `FM4.22`, `FM4.23`, `FM4.24`, `FM4.25`, `FM4.26`, `FM4.27`, `FM4.28`, `FM4.29`, `FM4.30` (10 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-04.json` owning rows (10) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-04` (keep status=`draft`)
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
## Part `B13-05` — FM owning: Forensic Psychiatry … (+3 topic(s)) (20 rows)

- **Data file**: [`parts/B13-05.json`](parts/B13-05.json)
- **PDF pages**: 246–249 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: FM#5 Forensic Psychiatry (p.246); FM#6 Forensic Laboratory investigation in medical legal practice (p.247); FM#7 Emerging technologies in Forensic Medicine (p.248); FM#8 Toxicology: General Toxicology (p.248)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Forensic Psychiatry** (FM5.1, FM5.2, FM5.3, FM5.4, FM5.5, FM5.6) — evaluate Comparison table + spaced-repetition MCQ / Micro-lesson + retrieval-practice MCQ / Text lesson + visual + formative quiz / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Forensic Laboratory investigation in medical legal practice** (FM6.1, FM6.2, FM6.3) — evaluate Guided annotated slide + OSPE spotter / Case-linked lab worksheet + MCQ/SAQ / Step-by-step demo + simulation prep. Record reuse, draft or hold for each code.
- [ ] **Emerging technologies in Forensic Medicine** (FM7.1) — evaluate Micro-lesson + retrieval-practice MCQ. Record reuse, draft or hold for each code.
- [ ] **Toxicology: General Toxicology** (FM8.1, FM8.2, FM8.3, FM8.4, FM8.5, FM8.6, FM8.7, FM8.8, FM8.9, FM8.10) — evaluate Text lesson + visual + formative quiz / Micro-lesson + retrieval-practice MCQ / Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- **Codes**: `FM5.1`, `FM5.2`, `FM5.3`, `FM5.4`, `FM5.5`, `FM5.6`, `FM6.1`, `FM6.2`, `FM6.3`, `FM7.1`, `FM8.1`, `FM8.2`, `FM8.3`, `FM8.4`, `FM8.5`, `FM8.6`, `FM8.7`, `FM8.8`, `FM8.9`, `FM8.10` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-05.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-05` (keep status=`draft`)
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
## Part `B13-06` — FM owning: Toxicology : Chemical Toxicology … (+4 topic(s)) (11 rows)

- **Data file**: [`parts/B13-06.json`](parts/B13-06.json)
- **PDF pages**: 249–251 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`
- **Topic starts**: FM#9 Toxicology : Chemical Toxicology (p.249); FM#10 Toxicology : Pharmaceutical Toxicology (p.250); FM#11 Toxicology : Biotoxicology (p.251); FM#12 Toxicology : Sociomedical Toxicology (p.251); FM#13 Toxicology : Environmental Toxicology (p.251)

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Toxicology : Chemical Toxicology** (FM9.1, FM9.2, FM9.3, FM9.4, FM9.5, FM9.6) — evaluate Case-based branching simulation + MCQ / Image spotter + plane-correlated explanation. Record reuse, draft or hold for each code.
- [ ] **Toxicology : Pharmaceutical Toxicology** (FM10.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Toxicology : Biotoxicology** (FM11.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Toxicology : Sociomedical Toxicology** (FM12.1) — evaluate Case-based branching simulation + MCQ. Record reuse, draft or hold for each code.
- [ ] **Toxicology : Environmental Toxicology** (FM13.1, FM13.2) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `FM9.1`, `FM9.2`, `FM9.3`, `FM9.4`, `FM9.5`, `FM9.6`, `FM10.1`, `FM11.1`, `FM12.1`, `FM13.1`, `FM13.2` (11 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-06.json` owning rows (11) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-06` (keep status=`draft`)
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
## Part `B13-07` — FM owning: Skills in Forensic Medicine & Toxicology (20 rows)

- **Data file**: [`parts/B13-07.json`](parts/B13-07.json)
- **PDF pages**: 252–254 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Review / defect flags**: `EDITION_CHECK`, `LEVEL_P_NO_CERT_COUNT`
- **Topic starts**: FM#14 Skills in Forensic Medicine & Toxicology (p.252)
- **Continuation**: from=`None` | continues_next=`True`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Skills in Forensic Medicine & Toxicology** (FM14.1, FM14.2, FM14.3, FM14.4, FM14.5, FM14.6, FM14.7, FM14.8, FM14.9, FM14.10, FM14.11, FM14.12, FM14.13, FM14.14, FM14.15, FM14.16, FM14.17, FM14.18, FM14.19, FM14.20) — evaluate Pre-lab brief + supervised logbook entry / Step-by-step demo + simulation prep / Case-linked lab worksheet + MCQ/SAQ / Guided annotated slide + OSPE spotter / Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `FM14.1`, `FM14.2`, `FM14.3`, `FM14.4`, `FM14.5`, `FM14.6`, `FM14.7`, `FM14.8`, `FM14.9`, `FM14.10`, `FM14.11`, `FM14.12`, `FM14.13`, `FM14.14`, `FM14.15`, `FM14.16`, `FM14.17`, `FM14.18`, `FM14.19`, `FM14.20` (20 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-07.json` owning rows (20) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-07` (keep status=`draft`)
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
## Part `B13-08` — FM owning: Skills in Forensic Medicine & Toxicology (2 rows) [cont.]

- **Data file**: [`parts/B13-08.json`](parts/B13-08.json)
- **PDF pages**: 254–254 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-057`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV`, `S11-FACULTY`, `MBBS-056` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-02, F-04, F-05, F-06, F-15, F-17, F-18, F-20, F-24
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)
- **Continuation**: from=`B13-07` | continues_next=`False`

- **Scope** Stage 12 expansion. Verify these candidates before linking. Use existing course permissions.
- [ ] **Skills in Forensic Medicine & Toxicology** (FM14.21, FM14.22) — evaluate Text lesson + visual + formative quiz. Record reuse, draft or hold for each code.
- **Codes**: `FM14.21`, `FM14.22` (2 owning row(s))
- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`

**Engineering**
- [ ] Confirm `parts/B13-08.json` owning rows (2) exist in DB under `cbme-2018` with exact page provenance & defect flags
- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.
- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.

**Content Authoring**
- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `B13-08` (keep status=`draft`)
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
## Part `B13-09` — FM integration links (24 cross-listings, pp. 254–257)

- **Data file**: [`parts/B13-09.json`](parts/B13-09.json)
- **PDF pages**: 254–257 | **Subjects**: FM
- **Parent MBBS task IDs**: `MBBS-016`, `MBBS-021`
- **Prerequisites**: `S4-IMPORT`, `S5-NAV` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05
- **Subject blueprint**: [`../../subjects/07_FM_forensic_medicine.md`](../../subjects/07_FM_forensic_medicine.md)

- **Expected results** 24 link candidates, 0 held, 0 duplicate occurrences retained for audit.
- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`

**Engineering**
- [ ] Verify all 24 raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page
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
