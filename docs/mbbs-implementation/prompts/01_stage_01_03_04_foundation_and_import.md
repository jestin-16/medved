# Foundation · Stabilisation, catalogue and importer

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

Use [the baseline prompt](00_baseline.md) for 004 and the [academic review prompt](00b_academic_review.md) for 005–009. Follow one requested row only. Read the relevant section of [the database design](../06_DATABASE_DESIGN.md). Keep existing KUHS edition keys and routes.

| Task | Scope and evidence |
| --- | --- |
| MBBS-001 | Inspect CI and Compose. Record SQLite and PostgreSQL test evidence and media persistence in a disposable environment. Report unavailable staging evidence. |
| MBBS-002 | Inventory suspected test artifacts. No changes to user media without an explicit owner decision and recovery plan. |
| MBBS-003 | Exercise offline reconnection and cross-account isolation with synthetic users. Demonstrate the test fails on a broken guard. |
| MBBS-010 | After 004, inspect the current migration leaf. Add programme, edition, optional phase, subject and topic records. Enforce edition keys and subject-scoped topic sequences. |
| MBBS-011 | Add competency ownership, raw provenance, integration links and import audit data. Reject cross-edition relationships. Distinguish ownership from the raw core flag. |
| MBBS-012 | Inspect `learning/models.py`, `learning/services/curriculum.py` and `learning/services/access.py`. Preserve the one-material constraint and required unit keys. Add an optional protected competency FK and a stable unit key for each new mapping. Test two competencies sharing one lesson and existing Nursing links. |
| MBBS-013 | Add attribution and licensing metadata with an explicit unverified state. Test that incomplete attribution cannot enable publication. |
| MBBS-014 | Add measured catalogue indexes. Show query plans for subject/topic, edition, core and level filters. |
| MBBS-015 | Require evidence for 006 and 011. Use the `seed_kerala.py` transaction pattern for proposed `learning/management/commands/import_mbbs_curriculum.py`. Validate edition, checksum and keys before writes. Parse the three full analysis JSONs in code. Join review flags by normalized code from the mapping CSV. Keep contested data on hold. |
| MBBS-016 | Record all 2,001 occurrences. Resolve by edition and normalized code. Store 1,996 candidate links, four unresolved holds and one duplicate for audit. Keep both IM6.13 occurrences. Test the duplicate, malformed codes and a missing owner. |
| MBBS-017 | Register edition metadata for existing programmes without moving links, changing preferences or inferring enrolment. |
| MBBS-018 | Add `learning/test_curriculum_import.py`. Verify zero writes including logs on dry-run, atomic rollback on malformed input, idempotency, preservation of faculty edits and compatibility with Nursing records. |

For schema work use the next available additive migration. Rehearse forward, reverse and reapply only on disposable test databases. Compare existing constraints, links and attempts before and after. Run Django checks, migration drift detection and focused tests. At importer completion run two fixture imports on SQLite and PostgreSQL where available. Expect 23 subjects, 412 topic starts and 2,947 owners. Record unrun checks separately. Stop before any user database migration or student UI work.
