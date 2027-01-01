# B03 — Implementation Prompt (`notes/pages-041-060.md`, PDF pp. 41–60)

> Future implementation only. Use the requested part ID. A planning or review request never starts implementation.

```text
You are working on MEDVED MBBS batch B03 (pages-041-060, PDF pp. 41–60).
Source revision: ba81f3b47e5b18d52f650210091ea06283251d2e (origin/curriculum-analysis).
Subjects in this batch: `AN` (Human Anatomy)
Batch totals: 184 owning rows, 0 cross-listings, 14 part(s).

Part | Work | Deliverable | Required evidence
B03-01 | Pilot | AN owning: Anatomical terminology (1 row) | S4-IMPORT, S5-NAV, MBBS-028
B03-02 | Expansion | AN owning: General features of the cardiovascular system … (+2 topic(s)) (19 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-03 | Expansion | AN owning: Features of individual bones (Upper Limb) … (+1 topic(s)) (9 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-04 | Expansion | AN owning: Axilla, Shoulder and Scapular region … (+1 topic(s)) (19 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-05 | Expansion | AN owning: Forearm & hand (15 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-06 | Expansion | AN owning: General Features, Joints, radiographs & surface marking … (+2 topic(s)) (17 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-07 | Expansion | AN owning: Gluteal region & back of thigh … (+2 topic(s)) (16 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-08 | Expansion | AN owning: Back of Leg & Sole … (+1 topic(s)) (17 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-09 | Pilot | AN owning: Thoracic cage … (+1 topic(s)) (18 rows) | S4-IMPORT, S5-NAV, MBBS-028
B03-10 | Pilot | AN owning: Mediastinum … (+1 topic(s)) (13 rows) | S4-IMPORT, S5-NAV, MBBS-028
B03-11 | Pilot | AN owning: Thorax (9 rows) | S4-IMPORT, S5-NAV, MBBS-028
B03-12 | Expansion | AN owning: Face & parotid region (7 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-13 | Expansion | AN owning: Anatomical terminology … (+3 topic(s)) (15 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033
B03-14 | Expansion | AN owning: Skull osteology … (+1 topic(s)) (9 rows) | S4-IMPORT, S5-NAV, S11-FACULTY, S7-AN-PILOT, MBBS-033

1. Check git status and read only the matching entries in batches/STATE.json under
   docs/mbbs-implementation/. Respect local edits. Use the requested part or, if
   unspecified, the first pending part in the requested track with verified gates.
   Never substitute a different part for a blocked explicit ID. If no part is
   ready, report the missing evidence. No edits in review mode.
2. Read ONLY:
   - docs/mbbs-implementation/batches/pages-041-060/parts/<PART_ID>.json
   - That part's section in docs/mbbs-implementation/batches/pages-041-060/EXECUTION.md
   - docs/mbbs-implementation/batches/SHARED.md (only to verify listed prerequisite IDs against the live repo)
   - The specific target code/templates listed for that part
   - Optional short source check via: git show ba81f3b47e5b18d52f650210091ea06283251d2e:notes/pages-041-060.md (only if verifying wording)
   DO NOT load other batches, the full 690-page curriculum, or global dumps
   (do not read competencies.csv, COMPETENCY_MAPPING.csv, or analysis/core_competencies_full.json).
3. Before making ANY edit, verify prerequisites exist and pass in the live workspace.
   If a prerequisite is missing, STOP immediately and report:
   - Blocked part ID
   - Missing stage (SHARED.md), exact task (TASK_MAP.csv), or upstream part and owner
   - Exact command/prompt needed to unblock it
4. Execute ONLY that single part when requested. Use the exact JSON row list, never
   a numeric code range. Keep existing data and use isolated test fixtures.
   - For pilot work follow docs/mbbs-implementation/prompts/03_stage_07_anatomy_pilot.md. Respect the requested pass (029 lesson, 030 assessment, 031 seed checks). Never close all passes from one.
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
