# Stage 7 · Anatomy pilot

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

The pilot contains 45 records across seven parts. The source identifies 38 as core and seven as non-core. The remaining 364 Anatomy records belong to [Stage 12](../batches/STAGE12.md).

| Batch | Part IDs | Learner activity to design |
| --- | --- | --- |
| [B03](../batches/pages-041-060/PROMPT.md) | B03-01 | AN1.1 only. Identify a plane, answer a formative question and retry with feedback. |
| [B03](../batches/pages-041-060/PROMPT.md) | B03-09, B03-10, B03-11 | Thorax topics AN21 through AN25. Check the objectives individually. AN25.1 requires a slide exercise and separate faculty verification. |
| [B04](../batches/pages-061-080/PROMPT.md) | B04-05, B04-07, B04-08 | AN44.1, AN51.1, AN51.2, AN55.1. Plan abdominal landmarks and sections, including a separate pelvic reference. Verify asset suitability before reuse. |

1. **MBBS-028** follows 020. Review these seven parts using a script to extract code, page and core flag. Record a proposed syllabus and any unresolved source issues. Require actual academic approval before marking it signed off.
2. **MBBS-029** follows 028 and the explorer gates. Draft one part per session. Consult `learning/anatomy.py`, `learning/atlas.py` and accessible existing lessons. Target 15–20 short lessons across the entire pilot. Include explanations, reliable sources, text fallback and a review trail. Record decisions for non-core objectives.
3. **MBBS-030** follows 029. Draft and check formative items per part. Target 60–80 MCQs and 15 structured questions across the pilot. Use existing A–C choices until 041. Keep code-to-item links in the content manifest until direct question tagging is available.
4. **MBBS-031** follows 029 and 030. Create one shared idempotent `seed_mbbs_an_pilot` command with dry-run, stable keys, isolated ownership and draft links. Test a rerun, instructor edits, denied access, failed asset load and unchanged Nursing progress. Use fixtures only. Never auto-publish or auto-review.
5. **MBBS-032** follows 031. Prepare a usability script for five students and one faculty member. Only real, authorised session evidence closes this task. Do not invent feedback or contact participants.

For 029 and 030, record progress by task within the part's notes. Do not close the part after the first pass. Each core record needs an accessible learning activity and a formative item. Record held or optional outcomes explicitly and keep faculty review separate.
