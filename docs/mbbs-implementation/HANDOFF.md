# MBBS team handoff

[Read the five-page project status and remaining work report](../../output/pdf/MEDVED-status-2027-01-02.pdf) · 2 January 2027

The application snapshot is [main at 65175fe](https://github.com/jestin-16/medved/commit/65175fe8023f9a2aca85249973132e2f4544cf2d). This planning checkout includes that revision and the public roadmap. Start new application branches from the latest `origin/main`. Keep private source extracts and review records outside public Git.

## Changes since the previous handoff

- [PR #1](https://github.com/jestin-16/medved/pull/1) added timed formative practical stations, versioned checklists, faculty feedback, dashboard access and revision fixes. The activities award no clinical certification.
- [PR #2](https://github.com/jestin-16/medved/pull/2) added the organ viewer, asset validator and development preview. The existing uterus study remains available. Ovary and placenta candidates await clearance.
- [PR #3](https://github.com/jestin-16/medved/pull/3) integrated ranked search, subject filters, themed selectors and a CSV validator. Writes are limited to synthetic exercises. Official ingestion remains disabled.
- [PR #4](https://github.com/jestin-16/medved/pull/4) integrated student shortcuts, sidebar links and keyboard focus for themed profile selectors.

## Get started

From a clean development checkout, follow [the project setup](../../README.md#local-use). For an existing development database, back up the database and media before applying migrations through `0019_practical_station_edit_revision`. Reversing 0018 drops station records. The demo commands populate the existing learning flows. Official MBBS competencies await academic review and import.

For a working demonstration, follow [the browser test instructions](../../README.md#development-and-verification). The end-to-end test creates temporary synthetic data for a faculty author and learners. The standalone preview serves [five widgets](../../docs/WIDGETS.md) on localhost. Both work without the local curriculum package.

## What is ready

| Area | Delivered | Remaining work |
| --- | --- | --- |
| Catalogue | Programme, edition, phase, subject, topic, competency, cross-links, attribution and profile preferences | Faculty errata decisions before importing the edition |
| Assessment | Versioned written assignments with manual faculty feedback, three to five choices, structured answers, image hotspots and preserved results | Further authoring, content review and accessibility testing |
| Learner tools | Searchable bookmarks, timed practice sets, progress summaries and a revision queue | Full curriculum navigation and large-catalogue usability |
| Widgets | Spotter, seven chart modes, five calculation exercises, pathway and microscopy previews | Verify reference datasets, teaching assets and academic accuracy |
| Simulation | Optional step charts, teaching links, competency tags and a [fictional worksheet](../../docs/simulation-template.json) | Author and review cases for MBBS-059 and 060. MBBS-060 depends on 005. |
| Infrastructure | Migration checks, offline tests, both database engines and frontend build | Staging host persistence verification |

## Pick an independent task

- **Infrastructure** can finish MBBS-001 on an authorised staging host. Keep staging evidence distinct from the [main CI run](https://github.com/jestin-16/medved/actions/runs/53271401884).
- **Faculty and frontend** can review the synthetic chart and calculator previews for MBBS-036 and 039. Verify reuse terms before supplying reference curves.
- **Clinical faculty** can use the simulation worksheet for MBBS-059. Keep drafts unpublished until reviewed. Use fictional records only.
- **Curriculum reviewers** can address MBBS-005 through 009 using authorised materials. MBBS-015 remains blocked on MBBS-006. Record real decisions and keep private review materials outside public Git.

Coordinate ownership using the [checklist](13_MASTER_TASK_CHECKLIST.md), [task dependencies](IMPLEMENTATION_TASKS.csv) and [current status](batches/STATE.json). A partial task has some working code with an outstanding acceptance check. The original design and baseline reports describe earlier snapshots. The [publication notice](PUBLICATION_NOTICE.md) explains which data and checks require separate local access.

## Verification at handoff

[Main CI run 53271401884](https://github.com/jestin-16/medved/actions/runs/53271401884) passed 179 Django tests on SQLite, 179 on PostgreSQL 15 and 19 JavaScript tests, plus the frontend build. The final integration also passed local Chromium checks for competency search, profile focus, dashboard navigation, revision and station workflows.

The [task tracker](batches/STATE.json) records 16 complete, 8 partial, 46 pending and 1 explicitly blocked task. This is a task inventory. The tasks differ in size and several depend on the blocked importer. Prioritise academic source decisions and staging persistence evidence. The [checklist](13_MASTER_TASK_CHECKLIST.md) identifies the outstanding work.
