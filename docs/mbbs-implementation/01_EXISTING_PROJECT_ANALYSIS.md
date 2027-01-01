# 01 — Existing MEDVED Project Analysis

> Verified directly against the `main` checkout (`e7c4434`) and read-only SQLite database inspection.

## 1. Technology Stack

- **Backend**: Python 3.12, **Django 5.2.20** (`requirements.txt`), Gunicorn 27.0.1, WhiteNoise 6.12.0, `psycopg` 3.3.11 (SQLite default locally; PostgreSQL 15 in CI/Docker Compose).
- **Frontend**: Server-rendered Django templates + vanilla CSS (`site.css`, `platform.css`, `kerala.css`, `landing.css`, `organ.css`) + **esbuild 0.25.11** bundling **Three.js 0.180.0** (`atlas.bundle.js`, `specimen.bundle.js`, `organ.bundle.js`, hashed `viewer.shared-*.js`).
- **Offline / PWA**: Service worker (`sw.js`, `medved-shell-v3`), manifest, account-scoped Cache API & `localStorage` (`learning/static/learning/offline.js`), idempotent 50-item batch sync (`learning/services/offline.py`).
- **AI / RAG**: Pure-Python BM25 retrieval + optional local Ollama HTTP endpoint (`learning/assistant.py`), grounded strictly in `accessible_lessons_qs`, `accessible_resources_qs(approved_for_ai=True)`, `accessible_simulations_qs`, and `TOPICS`.
- **Testing & CI**: 56 test methods across 9 modules (`test_accounts`, `test_atlas`, `test_curriculum_pilot`, `test_dashboards`, `test_home`, `test_kerala`, `test_modules`, `tests`, `test_stabilization`), `config/test_runner.py` (`IsolatedMediaTestRunner`), `.github/workflows/ci.yml` (SQLite + Postgres 15 + esbuild).

## 2. Database Models (`learning/models.py`, Migrations `0001`–`0008`)

| Model | Key Fields / Constraints | Live DB Count | MBBS Reuse Assessment |
|---|---|---:|---|
| `Course` | `title`, `discipline`, `subject`, `open_enrolment`, `instructor` (PROTECT), `students` (M2M) | 3 | **Extend**: add optional FK to `Subject` / `CurriculumEdition` |
| `Lesson` | `sample_key` (unique nullable), `course`, `title`, `body`, `atlas_topic`, `published`, `public_sample`, `source_url`, `planes_diagram` | 15 (11 public) | **Reuse directly**; link via `CurriculumLink` |
| `Question` | `lesson`, `question_type` (`mcq`/`structured`), `objective`, `prompt`, `option_a/b/c`, `correct`, `expected_keywords`, `model_answer`, `explanation` | 44 (43 MCQ, 1 SAQ) | **Extend**: add optional `option_d/e`, `image_ref`, `hotspot_json`, M2M `Competency` |
| `Attempt` | `student`, `lesson` (PROTECT), `created`, `score`, `answers` (JSON snapshot) | — | **Reuse directly** — immutable snapshot design is gold standard |
| `Bookmark` | `student`, `key` (atlas key), unique `(student, key)` | — | **Keep intact**; add `CompetencyBookmark` or generalized type |
| `PracticeRun` | `student`, `created`, `answers` (JSON), `score` | — | **Reuse/extend** for 3D hotspot quizzes |
| `UserProfile` | `study_period` (max 60), `user` (1:1), `full_name`, `institution`, `department`, `updated` | — | **Extend**: add optional `curriculum_edition` / `current_phase` |
| `FacultyApplication` | `applicant`, `institution`, `department`, `status`, unique pending constraint | — | **Reuse directly** |
| `RoleAuditEntry` | `target`, `actor`, `action`, `note`, `created` | — | **Reuse directly** for logbook/curriculum audits |
| `LessonProgress` | `student`, `lesson`, `last_viewed`, `completed`, `completed_at`, `client_updated_at` | — | **Reuse directly** (tracks *Viewed* & *Completed* only) |
| `OfflineSyncEvent` | `user`, `client_event_id`, `lesson`, `completed`, `status`, unique `(user, client_event_id)` | — | **Reuse directly** |
| `CourseResource` | `course`, `lesson`, `atlas_topic`, `resource_type`, `visibility` (`enrolled`/`public`), `file`, `external_url`, `approved_for_ai`, `clean()` | 3 | **Reuse directly** (note: allowlist excludes SVG/HTML/ZIP) |
| `Simulation` | `course`, `title`, `discipline`, `mode`, `atlas_topic`, `overview`, `patient_context`, `learning_objectives`, `published`, `public_sample`, `is_archived`, `content_version` | 3 | **Extend**: add optional Competency M2M & case-tab metadata |
| `SimulationStep` | `simulation`, `step_order`, `title`, `prompt`, `clinical_vitals` (JSON), `is_terminal` | 9 | **Extend**: optional `section_tabs` / `media_ref` |
| `SimulationChoice` | `step`, `label`, `next_step`, `is_optimal`, `points`, `feedback` | 10 | **Reuse directly** |
| `SimulationAttempt` | `student`, `simulation` (PROTECT), `simulation_title_snapshot`, `content_version`, `current_step`, `history` (JSON), `score`, `max_score`, `completed`, `is_abandoned` | — | **Reuse directly** |
| `TutorSession` / `TutorMessage` | User RAG conversation & citations JSON | — | **Reuse directly** |
| `CurriculumLink` | `unit` (string key, indexed), XOR(`lesson`, `resource`, `simulation`), `status` (`draft`/`reviewed`/`retired`/`sample`), `reviewed_by`, `reviewed_at` | 10 | **Extend**: add nullable `competency` FK & update check/unique constraints carefully |

## 3. Service Layer (`learning/services/`) & Key Modules

- **`access.py`**: Single source of truth for visibility (`accessible_lessons_qs`, `accessible_resources_qs`, `accessible_simulations_qs`, `faculty_*_or_404`). **Critical invariant**: `CurriculumLink` never grants access!
- **`curriculum.py`**: `related_links()`, `visible_links()`, `owned_links()`, `owned_materials()`, `next_study()`.
- **`scoring.py`**: BFS reachability + 3-color DFS cycle detection + reverse reachability + memoized DAG path DP for exact `max_score`. **Reusable immediately for MBBS clinical simulations.**
- **`simulations.py`**: Row-locked (`select_for_update(of=("self",))` — Postgres safe!), duplicate-submit-proof progression, guest/auth parity, archiving without history loss.
- **`analytics.py`**: O(1) query-count cohort-accurate completion metrics separating active vs former students (`first_attempt_stats`, `compute_faculty_analytics`).
- **`resources.py`**: Safe extension allowlist, 10 MiB default upload limit, course/lesson ownership checks, `nosniff`.
- **`offline.py`**: 50-item batching, `client_event_id` dedup, stale timestamp guard, `quiz_required` enforcement.
- **`learning/roles.py`**: `Faculty` group provisioning, `is_admin_user`, `is_faculty_user`, `user_can_access_next`, `last_active_admin_guard`, audit-logged approve/decline/revoke.
- **`learning/curriculum.py` + `learning/kerala.py` + `learning/anatomy.py`**: Hardcoded KUHS catalogue (`NURSING` 2021, `MBBS` 2023, `BPT` 2024–25, `MLT` 2024–25), 10 `ANAT 105` guided studies, period keys like `nursing-2021-p01-anat105-u02`.

## 4. Existing 3D Viewer & Asset Capabilities

- **`frontend/viewer.js`**: `OrthographicCamera`, `OrbitControls`, `HemisphereLight` + 3 `DirectionalLight`s, binary packet loader with browser `DecompressionStream("gzip")`, `.ao` vertex shading, raycast mesh picking, `point(id)` concave-mesh label anchor, `highlight(id)`, `fit()`, `orient(direction)`, `toggleSpin()`.
- **`frontend/atlas.js`**: Full search across 16 `TOPICS`, 2,234 meshes (`FJ*`), 3,432 concepts (`FMA*`), 15 display groups, layer checkboxes, `/api/atlas/resources/` dynamic injection, bookmarking, WebGL fallback posters, mobile tab UI.
- **`frontend/organ.js`**: Dedicated `GLTFLoader` viewer for HuBMAP `VH_F_Uterus.glb` (889 KB, `crosswalk.csv`, ontology-ID assertion, keyboard orbit/zoom, isolate/restore, faculty-only draft notes).
- **Bundle total in `learning/static/learning/models/`**: ~34 MB across `.bin.gz` + `.ao` + `atlas.json` + `hra/VH_F_Uterus.glb` (largest pack: `muscular.bin.gz` 11 MB).

## 5. Technical Debt, Limitations & Compatibility Constraints

1. **Hardcoded Python curriculum catalogue**: `learning/curriculum.py` cannot cleanly represent 2,947 competencies, 2,001 integration links, or versioned errata.
2. **3-option MCQ ceiling**: `Question` has hardcoded `option_a`, `option_b`, `option_c` (`choices=[(k,k) for k in "ABC"]`). Indian MBBS/NEXT-style MCQs expect **4 options** (`A`–`D`).
3. **No department-level faculty scoping**: `is_faculty_user` + `course.instructor` checks work per course, not per department/subject (needed for MBBS multi-faculty collaboration).
4. **No image-based or clipping-plane tooling**: `viewer.js` has no `renderer.localClippingEnabled` / `THREE.Plane`; no zoomable image/microscopy/ECG/pathway widgets exist.
5. **No clinical logbook or separation of certification states**: Only `LessonProgress.completed` exists.
6. **Environment note from `STABILIZATION_REPORT.md`**: `npm`, Docker daemon, and local PostgreSQL server were unavailable during earlier local checks — verify via `.github/workflows/ci.yml` and staging host.
7. **Compatibility contract**: Do NOT change existing URL names (`home`, `atlas`, `kerala_map`, `kerala_stage`, `organ_study`, `curriculum_coverage`, etc.), `sample_key` values (`kuhs-airway-v1`, `kuhs-anat105-*-v1`), existing `Attempt.answers` JSON shape, or existing `CurriculumLink.unit` strings.
