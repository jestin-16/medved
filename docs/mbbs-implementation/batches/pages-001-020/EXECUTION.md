# B01 — Execution Checklist (`notes/pages-001-020.md`, PDF pp. 1–20)

- **Source**: `notes/pages-001-020.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: None (front matter / repeated / experts)
- **Totals**: **0** owning rows | **0** cross-listings | **2** executable part(s)
- **Adjacent batches**: prev=None, next=B02
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B01-01` | `policy_reference` | 1–11 | 0 | 0 | `pending` | — |
| `B01-02` | `policy_reference` | 12–20 | 0 | 0 | `pending` | — |

---
## Part `B01-01` — Vol I cover, title, foreword, contributors, copyright & contents (pp. 1–11)

- **Data file**: [`parts/B01-01.json`](parts/B01-01.json)
- **PDF pages**: 1–11 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-005`, `MBBS-013`
- **Prerequisites**: `MBBS-004` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-24

- **Action**: Verify edition metadata (2018, Reg No L-63913/2016, BoG/MCI), copyright notice, and Vol I/II/III table of contents for CurriculumEdition seed record.
- **Deliverable**: Verified edition metadata block & provenance note for `cbme-2018`.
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
## Part `B01-02` — Preamble & GMR 2018 global IMG competencies (Clauses 2–3.3.3, pp. 12–20)

- **Data file**: [`parts/B01-02.json`](parts/B01-02.json)
- **PDF pages**: 12–20 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-005`, `MBBS-009`
- **Prerequisites**: `B01-01` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-01, F-24

- **Action**: Review IMG Roles (Clinician, Leader, Communicator, Lifelong Learner, Professional), AETCOM/Foundation Course/Electives references, and Table 11 external-document gap.
- **Deliverable**: Global-role reference note + external-document gap checklist (Table 11, AETCOM, GMR 1997).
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
