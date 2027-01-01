# How MEDVED will use the MBBS curriculum

**Planning only.** The first future session is [MBBS-004, the baseline](prompts/00_baseline.md). The [35 source batches](batches/README.md) organise evidence by page. Implementation follows dependencies. Opening a batch does not start development.

## What a student will experience

A learner opens the existing Kerala library, selects MBBS and follows a clearly labelled **2018 CBME reference** link. The existing KUHS 2023 view stays available. The learner searches for `AN1.1`, opens the objective on PDF page 43 and sees an accessible planes exercise with feedback. If 3D is unavailable the same objective has a keyboard-accessible text or diagram exercise. A learner with no accessible materials sees the objective and an empty state. Enrolment, permissions and the current programme selection stay unchanged.

Faculty can link a lesson to a competency, preview it and inspect coverage by subject. Draft material stays private. Approved materials remain subject to the original course permissions. The learner sees practice progress separately from any supervised skill decision.

## Delivery order

| Step | Scope in MEDVED | Evidence before moving on |
| --- | --- | --- |
| 1. Capture the starting point | [Baseline](prompts/00_baseline.md) for MBBS-004. Track CI, offline regression and any authorised media housekeeping separately under 001–003. | Observed tests, routes and migration leaf. Keep the working database and media untouched. |
| 2. Resolve source decisions | [Academic review](prompts/00b_academic_review.md) for 005–009, alongside schema design. Use B01 and B02 for source context. B14, B15 and B27 document repeated sections. | Track exact exceptions, missing documents, permitted use and edition applicability. MBBS-015 depends on 006 and 011. Schema work can proceed before academic review finishes. |
| 3. Add the catalogue | [Foundation](prompts/01_stage_01_03_04_foundation_and_import.md) for 010–014. Add programme, edition, optional phase, subject, topic, competency, cross-link and attribution data to Django. | Forward and reverse migrations on disposable SQLite and PostgreSQL fixtures. Original unit links, URLs and attempts survive. |
| 4. Import once | 015–018 in the same foundation guide. A management command validates the pinned JSON, previews counts and applies an atomic, repeatable import. | 23 subjects, 412 topic starts, 2,947 owning records. Reconcile 2,001 cross-listings as 1,996 link candidates, four holds and one audit duplicate. Dry run writes nothing. A second apply adds nothing and preserves reviews. |
| 5. Make the catalogue browsable | [Explorer](prompts/02_stage_05_06_navigation_and_dashboard.md) for 019–027. Add routes in `config/urls.py`, proposed `learning/views/mbbs.py` and templates. Link from the existing library. Keep optional dashboard preferences separate from `UserProfile.study_period`. | Search by code and wording, filter, paginate and check permissions and edition labels as guest, student, faculty and admin. Integration parts test both directions without creating owners. |
| 6. Prove one learner journey | [Anatomy pilot](prompts/03_stage_07_anatomy_pilot.md) for 028–032. Approve the scope, then open [B03-01](batches/pages-041-060/PROMPT.md) for AN1.1 only. Follow with the other six pilot parts. | Verify the existing planes lesson or draft a replacement, a three-choice question, feedback, retry, text fallback and a faculty preview. Test draft invisibility and preserve Nursing results. Log real usability evidence before closing 032. |
| 7. Extend reusable tools | 033–040 cover [3D](prompts/04_stage_08a_3d_planes_and_hotspots.md) and [2D](prompts/05_stage_08b_non3d_interactive_widgets.md). 041–048 cover [assessment and progress](prompts/06_stage_09_10_assessments_and_progress.md). 049–052 add [faculty and admin tools](prompts/07_stage_11_faculty_console_and_admin.md). | Verify asset rights, device fallback, historical answers, department restrictions and denial tests. Only enable question types supported by the deployed schema. |
| 8. Expand content | Follow [Stage 12](batches/STAGE12.md), 053–057. Use one named part at a time. Build [simulations](prompts/08_stage_13_clinical_simulations.md) and [logbook](prompts/09_stage_14_digital_logbook.md) under 058–064 when their dependencies are ready. | Reconcile 2,902 expansion rows across 196 parts. Record missing assets, unresolved wording and faculty holds per code. Defer activities that require an unavailable widget or supervised workflow. |
| 9. Verify release readiness | [Analytics and release checks](prompts/10_stage_15_16_analytics_and_readiness.md) for 065–071. | Verify cohort access, query budgets, offline account separation, keyboard access, backup restoration and academic approval for each published item. No automatic deployment. |

## Design decisions for the first build

- **Identity.** Keep `learning/curriculum.py` and `learning/kerala.py` as the existing KUHS catalogue. Use `cbme-2018` as a separate edition. Retain raw and normalized codes, PDF page, source revision, topic sequence and defect flags. Do not make a suggested professional phase mandatory. Use edition plus normalized code for ownership and keep individual occurrences for cross-listings.
- **Links.** The current `CurriculumLink.unit` is required. Its uniqueness constraints pair the unit with each material type. When adding an optional competency FK in `learning/models.py`, preserve existing unit keys and use a distinct stable key such as `cbme-2018:AN1.1` for each competency link. Enforce consistency in one service, guard against duplicate competency–material pairs and retain the one-material constraint. Test that a single lesson can serve two competencies without duplicating the lesson, an enrolment or an attempt.
- **Access.** Extend `learning/services/curriculum.py` and use `learning/services/access.py`. Existing `visible_links` allows both samples and reviewed links. Keep new MBBS drafts out of that path and require explicit release for samples. Check direct URLs, search, offline payloads and dashboard cards as well as the list page.
- **Practice.** Reuse `learning/management/commands/seed_kerala.py` as a pattern for idempotency. Start with existing three-option MCQs and structured questions. Use `frontend/atlas.js` and `frontend/viewer.js` for optional interaction. A model click cannot complete a skill. Use synthetic fixtures and keep historical `Attempt.answers` snapshots unchanged.
- **Recovery.** Test data changes only on disposable databases first. Use import IDs and stable keys to withdraw only affected draft links. Preserve completed attempts, historic imports and faculty edits. Do not delete records by PDF page range.

## How every curriculum element becomes part of MEDVED

| Platform concern | Existing capability | Future development |
| --- | --- | --- |
| Curriculum data ingestion | `seed_kerala.py` establishes atomic, idempotent, `--dry-run` management command patterns | `import_mbbs_curriculum` command (`MBBS-015`–`018`) reading pinned JSON with SHA-256 checksum verification, holding 4 unresolved refs and 1 audit dup |
| Programme & edition selection | `learning/curriculum.py` holds `nursing` (`2021`), `mbbs` (`2023`), `bpt` (`2024`), `mlt` (`2024`) | `Programme` + `CurriculumEdition` models (`cbme-2018` separate from `kuhs-mbbs-2023`); optional `UserProfile.curriculum_edition` keeping `study_period` intact |
| Subjects, competencies & navigation | `/library/kerala/<programme>/<period>/` (`learning/kerala.py`) | `/curriculum/mbbs/<edition>/...` routes (`learning/views/mbbs.py`) with search, filters, pagination, Harden integration panel & edition warning banners |
| Lessons & competency links | `Lesson`, `CourseResource`, `Simulation`, `CurriculumLink` (required `unit` key) | Nullable `CurriculumLink.competency` FK (`PROTECT`) with stable key e.g. `cbme-2018:AN1.1`; `access.py` enforces permissions; drafts stay private |
| 3D anatomy & new assets | `frontend/viewer.js`, `atlas.js`, `organ.js` (2,234 BodyParts3D meshes + `VH_F_Uterus.glb`) | Three.js `clippingPlanes` slicer & hotspot quiz (`MBBS-033`–`034`); `spotter.js`, `microscopy.js`, `charts.js`, `pathway.js`, `calculators.js` (`MBBS-035`–`039`); `AssetAttribution` licence tracking (`MBBS-013`) |
| Quizzes & clinical simulations | 3-option MCQs (`A`–`C`), structured SAQs, immutable `Attempt.answers`, DAG-scored `Simulation` | Optional `option_d`/`option_e`, image/hotspot JSON, `Competency` M2M, `RubricCriterion`, OSCE station mode (`MBBS-041`–`045`); tabbed patient chart (`MBBS-058`–`060`) |
| Student progress tracking | `LessonProgress` (`last_viewed`, `completed`) & `OfflineSyncEvent` | 6-state `CompetencyProgress` service (`MBBS-046`) separating *Viewed → Done → Assessed → Sim → Observed → Certified* plus Leitner revision queue (`MBBS-047`) |
| Faculty review & publishing | `/dashboard/faculty/curriculum/` (`learning/views/curriculum.py`), `is_faculty_user`, `RoleAuditEntry` | Edition selector, defect queue, department scoping (`Course.curriculum_subject`), bulk CSV MCQ import, `/dashboard/admin/curriculum/` (`MBBS-049`–`052`) |
| Practical skills & logbook | None (digital completion only) | `LogbookEntry` + append-only `CompetencySignOff` (`MBBS-061`–`064`) with explicit non-official disclaimer and print countersignature export |
| Subject-by-subject rollout | Nursing `ANAT 105` (10 units) already live as template | Anatomy pilot (45 records, `MBBS-028`–`032`) → Stage 12 Waves (`MBBS-053`–`057`, 196 parts, 2,902 records) |
| Stage verification & safety | 56 Django tests, `IsolatedMediaTestRunner`, CI matrix | Run `manage.py check`, `makemigrations --check`, focused + regression tests, SQLite + Postgres migrations, `assertNumQueries` & WCAG 2.1 AA checks at each stage gate |

## End-to-end walkthrough: `AN1.1` (Anatomical planes)

| Step | Concrete `AN1.1` journey | Status in MEDVED today |
| --- | --- | --- |
| 1. Original curriculum source | `notes/pages-041-060.md` PDF p. 43 (printed p. 41), rev `ba81f3b47e5b18d52f650210091ea06283251d2e` — anatomical position, planes, relations, and movement objective (`K/S`, `SH`, Core `Y`; verbatim wording omitted on this public-safe branch — see `PUBLICATION_NOTICE.md`) | **Exists (extracted source; local only)** |
| 2. Competency record | `batches/pages-041-060/parts/B03-01.json` (1 owning record, `AN1.1` only; `is_pilot_slice: true`) and `analysis/core_competencies_full.json` | **Exists (planning data)** |
| 3. Database mapping | `Competency(edition=cbme-2018, subject=AN, code='AN1.1')` linked via `CurriculumLink(unit='cbme-2018:AN1.1', competency=..., lesson=..., status='draft')`; Nursing `unit='nursing-2021-p01-anat105-u01'` untouched | **Future (`MBBS-010`–`018`)** |
| 4. Subject navigation | `/library/kerala/mbbs/1/` links with explicit edition label to `/curriculum/mbbs/cbme-2018/AN/` → Topic 1 *Anatomical terminology* → `/curriculum/mbbs/cbme-2018/AN/AN1.1/` | **Future (`MBBS-019`–`023`)** |
| 5. Learning objective | Objective page displays official `AN1.1` wording, `K/S`, `SH`, Core `Y` badge, source PDF p. 43 citation, CBME 2018 disclaimer and any accessible linked materials (or honest empty state) | **Future (`MBBS-020`, `MBBS-022`)** |
| 6. Anatomical planes lesson | Reuse/adapt existing *Read the body in three planes* lesson (`learning/anatomy.py` Study 1, `kuhs-anat105-01-v1`, `planes_diagram=True`, `learning/templates/learning/planes.html`) via a draft `CurriculumLink` without duplicating the lesson or breaking Nursing | **Lesson exists; MBBS link future (`MBBS-029`, `MBBS-031`)** |
| 7. Interactive 3D / fallback | Existing Three.js `atlas.js` (`spine`/`body`/`ribs` orientation) + `planes.html` non-WebGL diagram; upgraded later with interactive `clippingPlanes` (`Sagittal`/`Coronal`/`Transverse`) and keyboard-accessible 2D SVG fallback | **Viewer & diagram exist; clipping slicer future (`MBBS-033`)** |
| 8. Formative assessment | Start with existing 3-option MCQs (`A`–`C`) and structured SAQ on `Question` (e.g. front-view right/left reversal, frontal vs sagittal vs transverse cut). Expand to 4-option MCQs/hotspot tagging only after `MBBS-041` | **3-opt engine exists; `AN1.1` tags future (`MBBS-030`, `MBBS-041`)** |
| 9. Feedback & retry | `Attempt` stores immutable `answers` JSON snapshot with per-question explanations; learner may retry freely without altering past attempts | **Exists (`learning/models.py`, `views/assessments.py`)** |
| 10. Student progress | `LessonProgress` records *Viewed* / *Lesson Completed* today; future `CompetencyProgress` adds *Knowledge Assessed* while keeping *Observed* and *Certified* strictly separate from digital clicks | **Lesson progress exists; 6-state service future (`MBBS-046`)** |
| 11. Faculty coverage review | Faculty opens `/dashboard/faculty/curriculum/`, inspects `cbme-2018:AN1.1`, verifies draft link & content accuracy, and promotes `draft` → `reviewed` (or keeps unpublished); course permissions still gate learner access | **KUHS coverage UI exists; MBBS console/dept scoping future (`MBBS-049`–`050`)** |

## How to resume later

Use [TASK_MAP.csv](batches/TASK_MAP.csv) to find the prompt, the [task backlog](IMPLEMENTATION_TASKS.csv) for dependencies and acceptance criteria, and [STATE.json](batches/STATE.json) for evidence. The shared stage register groups task IDs. Check the individual dependencies before choosing one. The [batch audit](batches/VALIDATION.md) describes the evidence and limitations.

For a future **planning review**, use this prompt.

> Review one requested MEDVED task or batch part against DELIVERY_PLAN.md, the applicable checklist and current code. Explain the learner or faculty flow, the exact files to reuse or add, dependencies, tests, rollback and open decisions. Report mismatches and stop before changing the application or database.

For a future **implementation session**, use this prompt only after choosing a task.

> Work on the single requested task or part in docs/mbbs-implementation. Check its dependencies and live evidence first. Use its mapped prompt and only the relevant JSON part. If blocked, identify the missing evidence. Otherwise implement the scoped change, verify it with isolated tests and record the results and outstanding reviews. Stop after that unit. Do not publish, commit, push or begin another task.
