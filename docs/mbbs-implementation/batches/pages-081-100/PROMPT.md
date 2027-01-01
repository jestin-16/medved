# B05 — Implementation Prompt (`notes/pages-081-100.md`, PDF pp. 81–100)

> Future implementation only. Use the requested part ID. A planning or review request never starts implementation.

```text
You are working on MEDVED MBBS batch B05 (pages-081-100, PDF pp. 81–100).
Source revision: ba81f3b47e5b18d52f650210091ea06283251d2e (origin/curriculum-analysis).
Subjects in this batch: `AN` (Human Anatomy), `PY` (Physiology)
Batch totals: 102 owning rows, 85 cross-listings, 11 part(s).

Part | Work | Deliverable | Required evidence
B05-01 | Expansion | AN owning: Gametogenesis and fertilization … (+3 topic(s)) (20 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B05-02 | Expansion | AN owning: Prenatal Diagnosis … (+1 topic(s)) (4 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B05-03 | Expansion | PY owning: General Physiology (9 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-04 | Expansion | PY owning: Haematology (13 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-05 | Expansion | PY owning: Nerve and Muscle Physiology (18 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-06 | Expansion | PY owning: Gastro-intestinal Physiology (10 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-07 | Expansion | PY owning: Cardiovascular Physiology (CVS) (16 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-08 | Expansion | PY owning: Respiratory Physiology … (+1 topic(s)) (12 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, MBBS-036, MBBS-038
B05-09 | Cross-links | AN integration links (30 cross-listings, pp. 83–86) | S4-IMPORT, S5-NAV
B05-10 | Cross-links | AN integration links (30 cross-listings, pp. 86–89) | S4-IMPORT, S5-NAV
B05-11 | Cross-links | AN integration links (25 cross-listings, pp. 90–92) | S4-IMPORT, S5-NAV

1. Check git status and read only the matching entries in batches/STATE.json under
   docs/mbbs-implementation/. Respect local edits. Use the requested part or, if
   unspecified, the first pending part in the requested track with verified gates.
   Never substitute a different part for a blocked explicit ID. If no part is
   ready, report the missing evidence. No edits in review mode.
2. Read ONLY:
   - docs/mbbs-implementation/batches/pages-081-100/parts/<PART_ID>.json
   - That part's section in docs/mbbs-implementation/batches/pages-081-100/EXECUTION.md
   - docs/mbbs-implementation/batches/SHARED.md (only to verify listed prerequisite IDs against the live repo)
   - The specific target code/templates listed for that part
   - Optional short source check via: git show ba81f3b47e5b18d52f650210091ea06283251d2e:notes/pages-081-100.md (only if verifying wording)
   DO NOT load other batches, the full 690-page curriculum, or global dumps
   (do not read competencies.csv, COMPETENCY_MAPPING.csv, or analysis/core_competencies_full.json).
3. Before making ANY edit, verify prerequisites exist and pass in the live workspace.
   If a prerequisite is missing, STOP immediately and report:
   - Blocked part ID
   - Missing stage (SHARED.md), exact task (TASK_MAP.csv), or upstream part and owner
   - Exact command/prompt needed to unblock it
4. Execute ONLY that single part when requested. Use the exact JSON row list, never
   a numeric code range. Keep existing data and use isolated test fixtures.
   - Check part prerequisites individually. A batch-level status does not prove a part is ready.
   - Owning rows: inspect existing_content_reference and confirm access and relevance.
     Draft content by topic, tie each activity to codes and pages, explain feedback
     and supply a text alternative. Log non-core and held items individually.
   - Cross-links: test imported links against owner_location, preserving raw rows.
     Reference-only parts require documentation evidence and no application edits.
   - Treat asset and feature lists as candidates. Do not rebuild shared services,
     publish drafts, grant approvals or modify a live database in a batch.
   - Preserve programme/edition boundaries (cbme-2018 vs kuhs-mbbs-2023 / nursing-2021 / bpt-2024 / mlt-2024).
   - Never treat digital completion as clinical certification or university credit.
   - Never guess or overwrite unresolved source codes (IM6.13 dup, BI1.26–BI1.28, AN541., PS5.2, PS19.2).
   - Distinguish engineering changes, content authoring drafts, and faculty approval (faculty approval stays unchecked until SME review).
5. Record commands, outcomes, unresolved codes and changed files in the part's
   EXECUTION.md section and summary. Update its STATE.json entry and next_action.
   Only mark implementation complete after checks pass. Leave review pending until
   documented by faculty. An incomplete dependency or failed check stays visible.
6. STOP after that one part and report:
   - Part ID completed (or blocked)
   - Files changed
   - Checks/tests run and exact results
   - Open questions / faculty review items
   - Exact next ready part ID and copy-paste command
```
