# Prompt 09 — Stage 14: Digital Logbook & Strict Faculty Sign-Off Workflow (`MBBS-061`–`MBBS-064`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Implement the **Digital Logbook** supporting the **54 Col H certifiable rows**, **18 `P`-without-Col-H rows**, **4 `SH`-with-Col-H rows**, **84 AETCOM-linked rows**, and community field visits — with an **unbreakable architectural barrier** preventing digital self-certification.

## Required Context Files
- `docs/mbbs-implementation/06_DATABASE_DESIGN.md` (`LogbookEntry`, `CompetencySignOff`)
- `docs/mbbs-implementation/10_ASSESSMENT_AND_PROGRESS.md`
- `docs/mbbs-implementation/03_DATA_VALIDATION_REPORT.md`

## Existing Code to Inspect
- `learning/roles.py`, `learning/services/access.py`, `learning/models.py` (`RoleAuditEntry` audit pattern)

## Exact Requirements
1. Additive migration adding `LogbookEntry` (student, competency PROTECT, entry_date, setting, role_performed, non-PHI reflection, status) and immutable append-only `CompetencySignOff` (entry/competency, reviewer PROTECT, decision, mandatory comment, decided_at).
2. Build `learning/views/logbook.py`:
   - Student UI (`/logbook/`): submit non-PHI evidence, progress ratio vs verified count (or *"Pending institutional verification"* for the 18+4+1 ambiguous rows!).
   - Faculty queue (`/dashboard/faculty/logbook/`): approve `Observed`/`Certified`, request `Remediation`, or `Reject` with mandatory comment. Scoped strictly to assigned department/subject!
   - Printable summary (`/logbook/print/`): clean print CSS with explicit *"Unofficial practice/evidence log — requires institutional countersignature"* footer.
3. Explicitly warn learners NEVER to enter real patient names, MRNs, or identifying details.

Require evidence of MBBS-050 before 061. Test repeated approval, revoked reviewers, conflicting submissions, audit history and institutional verification. Keep digital practice separate from supervised outcomes.

## Acceptance Criteria
- Student POST attempting to self-approve/certify returns 403/400.
- Wrong-department faculty returns 403/404.
- Revoking faculty preserves every historical `CompetencySignOff` record intact.
