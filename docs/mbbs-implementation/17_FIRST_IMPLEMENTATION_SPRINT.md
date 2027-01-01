# First implementation sprint · Establish the catalogue

**Future work.** Start with [MBBS-004](prompts/00_baseline.md) only when implementation is requested. Use [the delivery plan](DELIVERY_PLAN.md) for the end-to-end learner journey. This sprint ends with a tested catalogue in an isolated environment. It does not release a student feature.

| Order | Requested unit | Deliverable and stopping point |
| --- | --- | --- |
| 1 | 004 | Record the actual regression baseline. Stop if the working environment cannot be isolated. |
| 2 | 001 and 003 | Verify CI, media persistence and offline regression coverage. Track 002 separately, preserving user media. |
| 3 | 005–009 | Run the [source review](prompts/00b_academic_review.md) in parallel with schema work. Record any missing authority or unresolved exception. |
| 4 | 010–014 | Follow the [foundation guide](prompts/01_stage_01_03_04_foundation_and_import.md) one task at a time. Check the current migration leaf, record the actual migration names and test reversibility on fresh fixtures. |
| 5 | 015–018 | Require recorded 006 and 011 evidence before 015. If academic review is pending, stop at the schema and record the outstanding review. Test import, retry, invalid rows, holds and rollback. |

## Exit checks

- [ ] The baseline, new checks and any skipped or failed tests are recorded with the actual commit.
- [ ] No change to Nursing unit keys, active links, attempts, preferences, KUHS routes or access rules.
- [ ] A dry run reports 23 subjects, 412 topics, 2,947 owning records and 2,001 raw cross-listings without writes.
- [ ] The 1,996 candidate relationships, four unresolved references and one audit duplicate reconcile with the import log.
- [ ] Two test imports produce identical effective data and retain instructor edits. Both SQLite and PostgreSQL evidence is recorded.
- [ ] The next proposed task is 019. Wait for a new implementation request before starting it.
