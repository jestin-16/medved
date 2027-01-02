# 13 — Master Implementation Task Checklist (`MBBS-001`–`MBBS-071`)

> Full structured metadata (dependencies, parallel flags, effort estimates, target files, acceptance criteria) lives in [IMPLEMENTATION_TASKS.csv](IMPLEMENTATION_TASKS.csv).

## Stage 1 — Existing System Stabilisation (P0)
- [ ] MBBS-001 — Verify CI matrix (SQLite + Postgres 15) and Docker media volume persistence on staging host *Main CI run 53271401884 passed SQLite, PostgreSQL 15 and frontend checks. Staging media persistence still needs a witnessed test.*
- [ ] MBBS-002 — Audit & clean/archive 9 legacy test fixture files in `media/course_resources/2026/12/` after owner sign-off
- [x] MBBS-003 — Add automated offline reconnection & multi-account purge smoke test in CI
- [x] MBBS-004 — Document baseline MEDVED regression snapshot (current tests, routes, DB schema) as rollback anchor

## Stage 2 — Curriculum Data Validation (P0)
- [ ] MBBS-005 — Obtain original 2018 GMR / Table 11 / AETCOM booklets or record formal institutional waiver
- [ ] MBBS-006 — Create faculty-verified errata YAML for `PS5.2`/`PS19.2` truncations, `PA22.3`/`SU26.2` gaps, `IM6.13` dup, and 8 malformed codes
- [ ] MBBS-007 — Confirm Core/Non-Core/Assessment values for 3 blank-Core, 2 weird-Core, 2 blank-TL, and 20 blank-Assess rows (esp. `RD1.1–1.13`)
- [ ] MBBS-008 — Reconcile 18 Level-`P`-without-Col-H rows and 4 `SH`-with-Col-H rows (+ `PE1.7` Core=`N`) with MEU
- [ ] MBBS-009 — Tag statutory & national-programme competencies needing 2024–2027 updates (`FM` BNS/BNSS, `CT` NTEP, `CM` NIS/NACO)

## Stage 3 — Database Architecture (P0)
- [x] MBBS-010 — Design & add `Programme`, `CurriculumEdition`, `ProfessionalPhase`, `Subject`, `Topic` models (next additive migration)
- [x] MBBS-011 — Add `Competency` and `CompetencyIntegration` (M2M through) models with stable slugs, source provenance & defect flags
- [x] MBBS-012 — Extend `CurriculumLink` to optionally target `Competency` (backward-compatible with existing `unit` keys)
- [x] MBBS-013 — Add `AssetAttribution` model for licensing/consent tracking across 3D/microscopy/radiology/derm assets
- [x] MBBS-014 — Add database indexes for edition/subject/topic/core/level/domain filters and competency search

## Stage 4 — Curriculum Import System (P0)
- [ ] MBBS-015 — Build idempotent `import_mbbs_curriculum` command reading validated 10-col JSON with `--dry-run` and SHA-256 checksum *PR #3 added CSV validation and synthetic-only writes. Official ingestion remains disabled pending faculty errata decisions under MBBS-006 and a verified import path.*
- [ ] MBBS-016 — Support importing all 2,001 integration rows with duplicate-host guard (flag `IM6.13` without crashing)
- [ ] MBBS-017 — Seed KUHS 2023 / Nursing 2021 / BPT 2024 / MLT 2024 metadata alongside CBME 2018 edition cleanly
- [ ] MBBS-018 — Write unit tests for importer (idempotency, dry-run, malformed code normalization, rollback on bad row)

## Stage 5 — MBBS Curriculum Navigation (P0/P1)
- [ ] MBBS-019 — Add URL routes & views for `/curriculum/mbbs/<edition>/`, phase, subject, topic, and competency detail pages
- [ ] MBBS-020 — Build responsive templates with search & filters (`Core`, `Domain`, `Level`, `Cert`, `AETCOM`, `3D`, `Defect`)
- [ ] MBBS-021 — Add Cross-Subject Integration panel (inbound/outbound Harden links) on Subject & Competency detail pages
- [ ] MBBS-022 — Add edition-warning banners on CBME 2018 pages and `edition_check` rows (`FM`, `CT`, `CM`, `PS`)
- [ ] MBBS-023 — Keep existing `/library/kerala/mbbs/1/` linked cleanly to new CBME 2018 explorer with explicit edition distinction

## Stage 6 — Student Dashboard Integration (P1)
- [x] MBBS-024 — Extend `UserProfile` with optional curriculum edition/phase preference (keep existing `study_period` intact)
- [ ] MBBS-025 — Add MBBS Subject Progress & Competency Coverage cards to `/dashboard/student/`
- [x] MBBS-026 — Add competency-level bookmarks & personal study-queue / weak-area filter *4476d08 adds search and pagination for active competencies and saved items. Verified beyond the old 100 and 200 item limits with a 213-record fixture and per-user missed filtering.*
- [ ] MBBS-027 — Add global search entry across 2,947 competencies, lessons, sims, and 3D atlas concepts

## Stage 7 — First Complete Subject Pilot (`AN`) (P1)
- [ ] MBBS-028 — Scope Anatomy pilot slice: Anatomical Planes & Orientation + Thorax (45 competencies (38 core, 7 non-core))
- [ ] MBBS-029 — Author 15–20 micro-lessons for Anatomy pilot slice with clinical correlates & references
- [ ] MBBS-030 — Author 60–80 MCQs + 15 structured SAQs tagged directly to pilot `AN` competency codes
- [ ] MBBS-031 — Seed idempotent `seed_mbbs_an_pilot` command (`--dry-run`, preserves faculty edits)
- [ ] MBBS-032 — Run 5-student + 1-faculty usability test on Anatomy pilot and log fixes

## Stage 8 — Interactive Learning Components (P1/P2)
- [ ] MBBS-033 — Add Three.js `clippingPlanes` slicer (sagittal, coronal, transverse, `T8`, `T10`, `L1`) to `frontend/viewer.js` + 2D SVG fallback
- [ ] MBBS-034 — Add interactive 3D surface-marking & part-level raycast hotspot quiz mode (mobile touch targets ≥44 px)
- [ ] MBBS-035 — Build reusable 2D Annotated Image Viewer & OSPE Hotspot Spotter (`frontend/spotter.js`) *Synthetic spotter verified. Teaching assets await review.*
- [ ] MBBS-036 — Build reusable Physiology Curve/Waveform Widget (`frontend/charts.js`: ECG, spirometry, PV loop, Wiggers, O2-Hb) *374b1b6 adds pressure–volume, Wiggers, action potential and 12-lead modes and completes the flow–volume loop. Seven synthetic modes passed browser checks at three widths. Faculty validation remains open.*
- [ ] MBBS-037 — Build Virtual Microscopy Viewer for histology/pathology/microbiology slides (`frontend/microscopy.js`) *Synthetic microscopy comparison verified. Real slide review is pending.*
- [ ] MBBS-038 — Build Interactive Metabolic Pathway SVG Explorer (`frontend/pathway.js`) *Synthetic pathway verified. Teaching content awaits review.*
- [ ] MBBS-039 — Build WHO/IAP Growth Chart, Partograph, Audiogram & 2×2 Epi Calculator widgets (`frontend/calculators.js`) *d94cfd7 adds five editable calculation and plotting exercises, with browser and formula tests. WHO/IAP reference data, permission and faculty verification are pending.*
- [ ] MBBS-040 — Evaluate & integrate verified HuBMAP female pelvic organs (ovary/placenta) alongside uterus GLB *PR #2 added the reusable organ viewer, eligibility checks, asset validator and synthetic preview. Ovary and placenta studies remain unpublished pending asset and academic review.*

## Stage 9 — Assessment Integration (P1/P2)
- [x] MBBS-041 — Extend `Question` model for 4/5-option MCQs, image attachments, hotspot JSON & M2M `Competency` tags
- [x] MBBS-042 — Add `PracticeSet` / Quiz builder to drill by Subject, Topic, Competency, or `Core=Y` *3016385 adds a session countdown, stale submission handling and late formative feedback. 4476d08 removes the 200-item practice filter limit. No official grade changes.*
- [x] MBBS-043 — Add `RubricCriterion` & `RubricSubmission` for prescription audits (`PH3.1–3.5`), `FM14.1` reports & AETCOM reflections *cb6ed7a adds versioned written assignments, criteria and final manual reviews in migration 0016. Verified authoring, feedback, privacy, stale forms, no self-review and no automatic grades or certification.*
- [ ] MBBS-044 — Add OSCE/OSPE station practice mode (multi-part checklist + timing + debrief) *PR #1 added timed formative OSCE/OSPE stations, self-assessment and separate faculty feedback. Teaching-asset acceptance and academic review remain open.*
- [x] MBBS-045 — Ensure `Attempt` JSON snapshots remain immutable when questions/rubrics are edited

## Stage 10 — Student Progress Tracking (P1/P2)
- [x] MBBS-046 — Build `CompetencyProgress` summary service separating 6 states (Viewed/Done/Assessed/Sim/Observed/Certified)
- [x] MBBS-047 — Add lightweight spaced-repetition revision queue (Leitner boxes) from missed `Attempt` objectives
- [ ] MBBS-048 — Add personal study-plan builder (target phase/subject, weekly hours, Core-first prioritization)

## Stage 11 — Faculty Curriculum Management (P1/P2)
- [ ] MBBS-049 — Upgrade `/dashboard/faculty/curriculum/` with edition selector, search, bulk filter & defect queue
- [ ] MBBS-050 — Add Department role scoping (faculty edit/review only assigned subject/course competencies)
- [ ] MBBS-051 — Add bulk CSV import UI (dry-run preview!) for faculty-authored MCQs & SAQs
- [ ] MBBS-052 — Add Admin Edition & Asset Attribution Console (`/dashboard/admin/curriculum/`)

## Stage 12 — Additional Subject Expansion (P1–P3)
- [ ] MBBS-053 — Complete remaining Anatomy regions (`AN1.2` plus remaining `AN2`–`AN82`: UL, LL, Abdomen, Pelvis, H&N, Neuro, Histology, Embryology)
- [ ] MBBS-054 — Launch Physiology (`PY`) & Biochemistry (`BI`) Phase I packs using curve & pathway widgets
- [ ] MBBS-055 — Launch Phase II packs: Pathology (`PA`), Pharmacology (`PH`), Microbiology (`MI`)
- [ ] MBBS-056 — Launch high-yield Phase III packs: `IM`, `PE`, `SU`, `OG`, `CM`, `CT`, `OR`, `OP`, `DR`
- [ ] MBBS-057 — Launch compact/later packs: `FM`, `PS`, `EN`, `AS`, `PM`, `RD`, `RT`, `DE`

## Stage 13 — Clinical Simulations (P2/P3)
- [x] MBBS-058 — Extend `SimulationStep` with optional tabbed patient chart (`History`/`Exam`/`Labs`/`Imaging`) & Competency M2M *2054e80 adds optional chart tabs, HTTPS media and simulation competency tags in migration 0017. Mobile keyboard checks passed. The three seeded graphs retained their scores. The template is synthetic and unpublished.*
- [ ] MBBS-059 — Author 20 flagship virtual patient cases across `IM`, `PE`, `SU`, `OG`, `CT` & `PH` (zero real PHI)
- [ ] MBBS-060 — Author 15 AETCOM / ethics / counselling branching scenarios covering the 84 AETCOM-linked rows

## Stage 14 — Practical & Logbook Support (P2)
- [ ] MBBS-061 — Add `LogbookEntry` & `CompetencySignOff` models with immutable audit trail, required count N & status workflow
- [ ] MBBS-062 — Build student digital logbook UI showing progress counts with explicit non-official disclaimer
- [ ] MBBS-063 — Build faculty logbook verification queue (approve/remediate/reject with mandatory comment)
- [ ] MBBS-064 — Add printable/PDF-exportable logbook summary for physical department countersignature

## Stage 15 — Analytics & Reporting (P2)
- [ ] MBBS-065 — Extend `learning/services/analytics.py` with O(1) subject/topic/competency/domain/level mastery aggregations
- [ ] MBBS-066 — Build Department Coverage & Gap Heatmap dashboard + safe CSV export for MEU/NMC prep
- [ ] MBBS-067 — Extend AI RAG assistant (`learning/assistant.py`) with edition/competency tags & statutory-disclaimer injection

## Stage 16 — Performance & Production Readiness (P1)
- [ ] MBBS-068 — Optimize search, pagination & query counts across 2,947 competencies / 2,001 integration links (Postgres `EXPLAIN`)
- [ ] MBBS-069 — Configure offline storage budgets, selective subject packs & asset compression (WebP/gzip check)
- [ ] MBBS-070 — Security, privacy, accessibility (WCAG 2.1 AA) & zero-PHI audit across all new endpoints & templates
- [ ] MBBS-071 — Run full backup/restore rehearsal (Postgres + `/app/media`) and publish institutional rollout runbook
