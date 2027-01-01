# MBBS team handoff

The application is on `main` at [32ac29b](https://github.com/jestin-16/medved/commit/32ac29b6a28d5b80f7b02e0e12a9674ee331b0c3). Start new feature branches from the latest `origin/main`. This public planning branch also includes that application revision. Keep planning-only documents out of application pull requests.

## Get started

From a clean development checkout, follow [the project setup](../../README.md#local-use). For an existing development database, back it up and apply migrations through `0015_assessment_and_practice_extensions`. The demo commands populate the existing learning flows. Official MBBS competencies await academic review and import.

For a working demonstration, follow [the browser test instructions](../../README.md#development-and-verification). The end-to-end test creates temporary synthetic data for a faculty author and learners. The standalone preview serves four widgets on localhost. Both work without the local curriculum package.

## What is ready

| Area | Delivered | Remaining work |
| --- | --- | --- |
| Catalogue | Programme, edition, phase, subject, topic, competency, cross-links, attribution and profile preferences | Faculty errata decisions before importing the edition |
| Assessment | Three to five choices, structured answers, image hotspots, competency tags and preserved historical results | Further authoring, content review and accessibility testing |
| Learner tools | Bookmarks, practice sets, progress summaries and a revision queue | Full curriculum navigation and large-catalogue usability |
| Widgets | Spotter, chart, pathway and microscopy previews tested with synthetic fixtures | Reviewed assets and the remaining chart modes |
| Infrastructure | Migration checks, offline tests, both database engines and frontend build | Staging host persistence verification |

## Pick an independent task

- **Infrastructure** can finish MBBS-001 on an authorised staging host. Keep staging evidence distinct from the [main CI run](https://github.com/jestin-16/medved/actions/runs/53118862547).
- **Frontend** can finish the missing MBBS-036 chart modes and improve keyboard and mobile interaction using synthetic examples.
- **Assessment** can review MBBS-043 rubric requirements and authorisation boundaries using synthetic fixtures. Separate digital feedback from supervised certification.
- **Curriculum reviewers** can address MBBS-005 through 009 using authorised materials. MBBS-015 remains blocked on MBBS-006. Record real decisions and keep private review materials outside public Git.

Coordinate ownership using the [checklist](13_MASTER_TASK_CHECKLIST.md), [task dependencies](IMPLEMENTATION_TASKS.csv) and [current status](batches/STATE.json). A partial task has some working code with an outstanding acceptance check. The original design and baseline reports describe earlier snapshots. The [publication notice](PUBLICATION_NOTICE.md) explains which data and checks require separate local access.

## Verification at handoff

- 120 Django tests passed on SQLite and another 120 on PostgreSQL 15. Both passed Django checks and migration drift checks. Disposable databases migrated to 0015, rolled back to 0008 and migrated forward again.
- 10 JavaScript tests passed. A clean build reproduced the tracked static assets. Chromium verified the widgets at 390, 768 and 1440 pixels, offline account isolation, the assessment and revision flow, and access denial for another learner.
- The practice builder rejects stale or malformed filters, retains the edition for a topic-only filter and respects the learner's explanation preference.
- These results cover synthetic application behaviour. Academic approval, staging verification and an import into a live database remain separate.
