# Prompt 10 — Stages 15 & 16: Analytics, RAG Tags & Production Readiness (`MBBS-065`–`MBBS-071`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Extend cohort-accurate analytics to competency/subject/domain/level mastery, tag the grounded RAG assistant with edition/competency provenance & disclaimers, optimize Postgres/offline budgets, and execute the final WCAG 2.1 AA, security, and backup/restore readiness pass.

## Required Context Files
- `docs/mbbs-implementation/05_SYSTEM_ARCHITECTURE.md`
- `docs/mbbs-implementation/14_TESTING_STRATEGY.md`
- `docs/mbbs-implementation/15_RISKS_AND_LIMITATIONS.md`

## Existing Code to Inspect
- `learning/services/analytics.py`, `learning/assistant.py`, `learning/static/learning/offline.js`, `README.md`, `compose.yaml`

## Exact Requirements
1. Extend `learning/services/analytics.py` with O(1) query-count subject/topic/competency/domain/level mastery roll-ups separating active vs former cohorts and first attempts vs retakes. Add safe CSV export (no PII leakage across departments).
2. Update `learning/assistant.py` so retrieved passages display competency codes, edition tags, and `edition_check` / drug-safety disclaimers while retaining `PATIENT_ADVICE_RE`.
3. Tune indexes & pagination using Postgres `EXPLAIN ANALYZE` targeting <300 ms p95; add opt-in offline media toggle + 25 MB soft cap warning in `offline.js`.
4. Run full security, zero-PHI, WCAG 2.1 AA keyboard/contrast audit and rehearse Postgres + `/app/media` backup/restore in a clean container.

For 071 use isolated synthetic backup data and a fresh restore target. Compare row counts, relationships, timestamps and media hashes. Never restore over a live volume or contact external systems during the rehearsal.

## Acceptance Criteria
- Constant query counts verified via `assertNumQueries`.
- Quota-exceeded offline UX degrades gracefully.
- Clean backup/restore matches record counts & attempts 100%.
