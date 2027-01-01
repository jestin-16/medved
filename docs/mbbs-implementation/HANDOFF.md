# MBBS team handoff

The application is on `main` at [2054e80](https://github.com/jestin-16/medved/commit/2054e80e0893f62d770b5cc0099f7996dc26443e). Start new feature branches from the latest `origin/main`. This public planning branch also includes that application revision. Keep planning-only documents out of application pull requests.

## Get started

From a clean development checkout, follow [the project setup](../../README.md#local-use). For an existing development database, back it up and apply migrations through `0017_simulation_charts`. The demo commands populate the existing learning flows. Official MBBS competencies await academic review and import.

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

- **Infrastructure** can finish MBBS-001 on an authorised staging host. Keep staging evidence distinct from the [main CI run](https://github.com/jestin-16/medved/actions/runs/53149703449).
- **Faculty and frontend** can review the synthetic chart and calculator previews for MBBS-036 and 039. Verify reuse terms before supplying reference curves.
- **Clinical faculty** can use the simulation worksheet for MBBS-059. Keep drafts unpublished until reviewed. Use fictional records only.
- **Curriculum reviewers** can address MBBS-005 through 009 using authorised materials. MBBS-015 remains blocked on MBBS-006. Record real decisions and keep private review materials outside public Git.

Coordinate ownership using the [checklist](13_MASTER_TASK_CHECKLIST.md), [task dependencies](IMPLEMENTATION_TASKS.csv) and [current status](batches/STATE.json). A partial task has some working code with an outstanding acceptance check. The original design and baseline reports describe earlier snapshots. The [publication notice](PUBLICATION_NOTICE.md) explains which data and checks require separate local access.

## Verification at handoff

- 132 Django tests passed on SQLite and another 132 on PostgreSQL 15. Migration drift checks passed. A disposable PostgreSQL database migrated to 0017, rolled back to 0015 and migrated forward again.
- 17 JavaScript tests passed. A clean build reproduced the tracked static assets. Chromium verified the widgets at 390, 768 and 1440 pixels, offline account isolation, the assessment and revision flow, manual assignment review, keyboard navigation in simulation charts and access denial for another learner.
- The practice builder rejects stale or malformed filters, retains the edition for a topic-only filter and respects the learner's explanation preference.
- These results cover synthetic application behaviour. Academic approval, staging verification and an import into a live database remain separate.
