# B02 — Execution Checklist (`notes/pages-021-040.md`, PDF pp. 21–40)

- **Source**: `notes/pages-021-040.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: None (front matter / repeated / experts)
- **Totals**: **0** owning rows | **0** cross-listings | **3** executable part(s)
- **Adjacent batches**: prev=B01, next=B03
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B02-01` | `policy_reference` | 21–25 | 0 | 0 | `pending` | — |
| `B02-02` | `policy_reference` | 26–37 | 0 | 0 | `pending` | — |
| `B02-03` | `policy_reference` | 38–40 | 0 | 0 | `pending` | — |

---
## Part `B02-01` — End of IMG competencies & Section 2 subject-wise count tables (pp. 21–25)

- **Data file**: [`parts/B02-01.json`](parts/B02-01.json)
- **PDF pages**: 21–25 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-005`, `MBBS-015`
- **Prerequisites**: `B01-02` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05

- **Action**: Verify stated totals (412 topics, 2,949 outcomes: Pre/Para 167/1118, Med & Allied 129/1299, Surg & Allied 116/532) against importer dry-run assertions (−2 genuine gaps PA22.3, SU26.2).
- **Deliverable**: Importer checksum/count assertion table matching PDF pp. 23–25.
- **Current/Proposed paths**: `docs/mbbs-implementation/OPEN_QUESTIONS.md`, `learning/management/commands/import_mbbs_curriculum.py` (metadata only)

**Verification / Documentation**
- [ ] Inspect listed pages via `git show`; record disposition (reference / repeated / expert / skip) in this execution record
- [ ] Confirm **0** duplicate `Competency` or `CurriculumEdition` records are created from these pages
- [ ] Update `OPEN_QUESTIONS.md` if any external document status changes

**Acceptance Criteria**
- [ ] Disposition logged clearly with pinned commit SHA and actual reviewer identity if available

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B02-02` — Section 3 alignment, integration diagrams & Harden Figure 1 (pp. 26–37)

- **Data file**: [`parts/B02-02.json`](parts/B02-02.json)
- **PDF pages**: 26–37 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-005`, `MBBS-021`
- **Prerequisites**: `B02-01` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05

- **Action**: Verify Competency table schema (Cols A–J), ABCD objective derivation, and Harden integration rules (alignment default; Share/Correlate ≤20% of curriculum; subject-based assessment).
- **Deliverable**: Integration policy note for `CompetencyIntegration` UI wording and external `document on integration` gap.
- **Current/Proposed paths**: `docs/mbbs-implementation/OPEN_QUESTIONS.md`, `learning/management/commands/import_mbbs_curriculum.py` (metadata only)

**Verification / Documentation**
- [ ] Inspect listed pages via `git show`; record disposition (reference / repeated / expert / skip) in this execution record
- [ ] Confirm **0** duplicate `Competency` or `CurriculumEdition` records are created from these pages
- [ ] Update `OPEN_QUESTIONS.md` if any external document status changes

**Acceptance Criteria**
- [ ] Disposition logged clearly with pinned commit SHA and actual reviewer identity if available

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.

---
## Part `B02-03` — Definitions, action verbs, DOAP, Core/Non-Core & Miller levels (pp. 38–40)

- **Data file**: [`parts/B02-03.json`](parts/B02-03.json)
- **PDF pages**: 38–40 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-008`, `MBBS-010`
- **Prerequisites**: `B02-02` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02, F-05

- **Action**: Lock canonical domain (`K/S/A/C`), level (`K/KH/S/SH/P`), Core (`Y/N`), DOAP, and certification-semantics glossary for UI tooltips and `CompetencyProgress` disclaimers.
- **Deliverable**: Glossary config/constants + UI tooltip text noting verbatim `P` wording quirk on pp. 30 & 40.
- **Current/Proposed paths**: `docs/mbbs-implementation/OPEN_QUESTIONS.md`, `learning/management/commands/import_mbbs_curriculum.py` (metadata only)

**Verification / Documentation**
- [ ] Inspect listed pages via `git show`; record disposition (reference / repeated / expert / skip) in this execution record
- [ ] Confirm **0** duplicate `Competency` or `CurriculumEdition` records are created from these pages
- [ ] Update `OPEN_QUESTIONS.md` if any external document status changes

**Acceptance Criteria**
- [ ] Disposition logged clearly with pinned commit SHA and actual reviewer identity if available

**Execution Record**
- Status: `pending`
- Changed files: _(none yet)_
- Tests/checks run: _(none yet)_
- Open questions: _(none yet)_
- Resume note: Start with this part only after listed prerequisites pass.
