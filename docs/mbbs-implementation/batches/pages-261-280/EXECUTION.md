# B14 — Execution Checklist (`notes/pages-261-280.md`, PDF pp. 261–280)

- **Source**: `notes/pages-261-280.md` at commit `ba81f3b47e5b18d52f650210091ea06283251d2e`
- **Subjects**: None (front matter / repeated / experts)
- **Totals**: **0** owning rows | **0** cross-listings | **1** executable part(s)
- **Adjacent batches**: prev=B13, next=B15
- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.

## Progress Summary (Fill During Future Implementation)

| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |
|---|---|---|---:|---:|---|---|
| `B14-01` | `repeated_and_experts` | 261–280 | 0 | 0 | `pending` | — |

---
## Part `B14-01` — Vol I contributing subject experts (pp. 261–263) & Vol II cover/front matter dup check (pp. 264–280)

- **Data file**: [`parts/B14-01.json`](parts/B14-01.json)
- **PDF pages**: 261–280 | **Subjects**: —
- **Parent MBBS task IDs**: `MBBS-004`
- **Prerequisites**: `B01-01` (see [`../SHARED.md`](../SHARED.md))
- **Feature / Asset IDs**: F-02

- **Action**: Confirm pp. 265–280 duplicate Vol I pp. 2–17 (no new competencies/rules to import). Record Vol I experts tail (pp. 261–263) and Vol II cover divider (p. 264) in provenance metadata only.
- **Deliverable**: Provenance confirmation — zero duplicate Edition/Competency rows imported.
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
