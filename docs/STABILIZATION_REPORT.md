# MEDVED Phase 1 — Stabilization, Data Integrity & Pilot Readiness Report

**Date:** 2026-12-30<br>
**Branch:** `main` (baseline commit `ae41399`, changes kept local and uncommitted)<br>
**Database backup:** `tmp/backup_20261230_214507/db.sqlite3` (consistent SQLite backup API)<br>
**Source backup:** `tmp/backup_20261230_214507/source.tar.gz`

---

## 1. Problems Identified

1. **Simulation deletion destroyed student learning history:** `SimulationAttempt.simulation` used `on_delete=CASCADE`, and `faculty_simulation_delete` unconditionally deleted simulations even when completed attempts existed.
2. **Inaccurate simulation scoring and unvalidated graphs:** Maximum score summed the highest choice points across *every* step (double-counting mutually exclusive branches and unreachable steps). Cycles, missing destinations, missing choices, and missing outcomes were not validated before publishing.
3. **Broken previous-decision feedback in simulation play:** `learning/templates/learning/simulation_play.html` referenced `history.last` on a Python list of dicts, silently suppressing previous-step feedback.
4. **Course completion analytics could exceed 100% and executed N+1 queries:** `faculty_analytics` counted completed `LessonProgress` records from removed (former) students against the active student denominator and queried `c.students.count()` and `sim.attempts.filter(completed=True)` inside loops.
5. **Cross-course resource linkage, inconsistent visibility, and unchecked uploads:** Resource creation and `views.lesson` did not consistently enforce course/lesson ownership or visibility across lessons, downloads, atlas API, and AI RAG retrieval. File uploads had no extension allowlist or size limit, and served files lacked `X-Content-Type-Options: nosniff`.
6. **Shared offline caches and silent sync data loss:** `offline.js` used unscoped `localStorage` keys and a shared `medved-offline-lessons-v1` Cache API bucket across accounts, cached full authenticated lesson HTML, did not purge private caches on sign-out, and cleared the entire queue on any `resp.ok` (including HTML login redirects from `@login_required` on expired sessions!).
7. **Monolithic views & test media pollution:** `learning/views.py` (936 lines) and `learning/modules_views.py` (1,096 lines) mixed all domains and duplicated permission checks. Test runs wrote fixture files directly into the real `media/` directory.
8. **Deployment gaps:** `compose.yaml` lacked a persistent `/app/media` volume, non-root ownership setup, `.env.example`, configurable SMTP/Ollama/upload limits, a health endpoint (`/healthz/`), and GitHub Actions CI.

---

## 2. Changes Implemented

### Simulation History Protection & Archiving
- Added `is_archived`, `archived_at`, `archived_by`, and `content_version` to `Simulation`.
- Changed `SimulationAttempt.simulation` FK to `on_delete=PROTECT` and added `simulation_title_snapshot`, `content_version`, `is_abandoned`, and `abandoned_at`.
- Added archive/restore endpoints (`faculty_simulation_archive`, `faculty_simulation_restore`) with attempt-count confirmation warnings and preserved historical records across student dashboards, debriefs, and faculty analytics.
- Blocked permanent deletion whenever any student attempt exists (both in view logic and ORM `ProtectedError`), while permitting permanent deletion of unused simulations/drafts.
- Incremented `content_version` on step/choice edits/deletions and added safe recovery banners when an in-progress attempt's current step is deleted or modified.
- Marked superseded active attempts as `is_abandoned=True` on restart so abandoned attempts are never accidentally resumed.

### Simulation Graph Validation & Path-Based Scoring
- Created `learning/services/scoring.py` implementing BFS reachability, 3-color DFS cycle detection, reverse reachability to terminal outcomes, missing-choice and missing/cross-simulation destination detection, and memoized path DP scoring strictly across valid acyclic paths.
- Excluded unreachable steps from maximum score computation and blocked publishing invalid or incomplete simulations while allowing drafts to be saved.
- Added row-locked (`select_for_update`) duplicate-submission guards (`attempt_id` / `attempt_token`, `expected_step_id`, `expected_seq`) and unified scoring semantics for guests and authenticated students.
- Added faculty preview mode (`?preview=1`) that never writes student `SimulationAttempt` records.
- Fixed `history.last` → `history|last` in `simulation_play.html`.
- Upgraded the simulation builder UI with status/validity pills, step/choice/max-score/attempt/in-progress stats, validation error banners, authoring notices, preview button, archive/restore controls, and disabled delete button when attempts exist.

### Cohort-Accurate Faculty Analytics & Reporting
- Created `learning/services/analytics.py` computing completion strictly from `(active_student_id, published_lesson_id)` pairs, clamped to `0–100%`.
- Preserved and reported former students' records separately (`former_students`, `historical_completed_pairs`, active vs all-time quiz averages, and cohort status badges in `/reports/<id>/`).
- Added simulation completion rates, in-progress vs abandoned counts, active completions, average scores, and archived badges.
- Eliminated N+1 queries; verified constant O(1) query count across growing courses/simulations (`11` queries with 0 sims, `12` with 1 or 2+ sims).
- Also eliminated a redundant `auth_group` query in `learning/context_processors.py`.
- Expanded analytics tables to full width and switched course completion bars to crisp CSS `.progress-bar` elements.

### Course Resource Integrity, Visibility & Safe Uploads
- Added `CourseResource.visibility` (`enrolled` default, `public` optional) and `CourseResource.clean()`.
- Created `learning/services/resources.py` enforcing extension allowlist (`.pdf`, `.txt`, `.md`, `.csv`, `.doc/.docx`, `.ppt/.pptx`, `.xls/.xlsx`, `.png/.jpg/.jpeg/.webp`; rejecting `.html`, `.svg`, `.js`, etc.), configurable upload size limit (`MAX_RESOURCE_UPLOAD_BYTES`, default 10 MiB), and course/lesson/visibility rules (preventing unpublished or non-public-sample lesson resources from being marked public).
- Fixed a file validation check during implementation to use `isinstance(uploaded, UploadedFile)` so newly uploaded files are always validated.
- Added `/api/faculty/lessons/?course_id=<id>` and live JS filtering of the lesson dropdown when selecting a course in the resource creation form.
- Centralized `accessible_resources_qs(user)` in `learning/services/access.py` and applied it uniformly across lesson pages, downloads, `/api/atlas/resources/`, and RAG retrieval (`learning/assistant.py`).
- Added `X-Content-Type-Options: nosniff`, `Cache-Control: private, no-store` for enrolled-only downloads, and `as_attachment=True` for non-inline-safe extensions.

### Account-Isolated Offline Mode & Batched Sync
- Added `OfflineSyncEvent` (unique `(user, client_event_id)`) and `LessonProgress.client_updated_at`.
- Added `/lessons/<id>/offline-content/` returning stripped lesson content without account header, dashboard links, grades, or CSRF token while enforcing lesson permissions.
- Rewrote `learning/static/learning/offline.js` with strict per-account storage keys (`medved_saved_offline:<scope>`, `medved_sync_queue:<scope>`, `medved_sync_meta:<scope>`) and Cache API buckets (`medved-offline-lessons-v2:<scope>`), automatic legacy cache/key cleanup, sign-out purge (`CLEAR_PRIVATE_CACHE`), and scope-transition cleanup (`medved_last_user_scope`).
- Updated `/sw.js` to `medved-shell-v3`, account-scoped cache lookups, `/lessons/<id>/` → `/lessons/<id>/offline-content/` mapping within the active scope, and private prefix exclusions.
- Returned JSON `401` (`auth_required`) from `/api/offline-sync/` instead of redirecting to HTML `/login/`, preventing silent queue loss on expired sessions.
- Implemented 50-item batching with selective acknowledgement (only removing IDs in `synced` or terminal `skipped` arrays), duplicate-event protection, stale-timestamp comparison against `client_updated_at`/`completed_at` (not passive `last_viewed`), and quiz-gate enforcement (`quiz_required`).
- Upgraded `/offline/` with online/offline badge, pending count, last successful sync timestamp, storage scope indicator, manual sync/retry button, remove/clear saved copy controls, and error/status banners.

### Maintainable Structure
- Added `learning/services/` (`access.py`, `scoring.py`, `simulations.py`, `analytics.py`, `resources.py`, `offline.py`).
- Split monolithic `learning/views.py` and `learning/modules_views.py` into `learning/views/` (`accounts.py`, `dashboards.py`, `courses.py`, `assessments.py`, `simulations.py`, `resources.py`, `assistant.py`, `offline.py`, `__init__.py`), removed shadowed `learning/views.py`, and retained `learning/modules_views.py` and `learning/study.py` re-exports for compatibility.

### Deployment, Testing Isolation & CI
- Added `/healthz/` checking database connectivity.
- Updated `config/settings.py` with `CSRF_TRUSTED_ORIGINS`, `EMAIL_USE_SSL`, `OLLAMA_TIMEOUT_SECONDS`, `MAX_RESOURCE_UPLOAD_BYTES`, security headers (`SECURE_CONTENT_TYPE_NOSNIFF`, `SECURE_REFERRER_POLICY`, `SESSION_COOKIE_HTTPONLY`, `X_FRAME_OPTIONS`), and `IsolatedMediaTestRunner`.
- Added `config/test_runner.py` so every test run uses an isolated temporary `MEDIA_ROOT`.
- Updated `Dockerfile` (non-root user `medved` UID `10001`, writable `/app/media` and `/app/staticfiles`, `HEALTHCHECK`).
- Updated `compose.yaml` (persistent `media` named volume, env passthrough for SMTP/Ollama/CSRF/upload limits, `web` healthcheck, `restart: unless-stopped`).
- Created `.env.example` (no real secrets) and `.github/workflows/ci.yml` (SQLite tests, PostgreSQL 15 tests, migration consistency, and frontend build).

---

## 3. Database Migrations

- **`learning/migrations/0007_stabilization_models.py`** (additive, backward-compatible, applied to local `db.sqlite3`):
  - Added `CourseResource.visibility` (default `'enrolled'`, indexed).
  - Added `LessonProgress.client_updated_at` (nullable).
  - Added `Simulation.archived_at`, `archived_by`, `content_version` (default `1`), `is_archived` (default `False`, indexed).
  - Added `SimulationAttempt.abandoned_at`, `content_version` (default `1`), `is_abandoned` (default `False`, indexed), `simulation_title_snapshot` (blank default).
  - Altered `SimulationAttempt.simulation` `on_delete` from `CASCADE` to `PROTECT`.
  - Created `OfflineSyncEvent` with unique constraint `unique_offline_event_per_user`.
  - Included forward `RunPython` backfill populating `simulation_title_snapshot` from `simulation.title` (noop reverse).

---

## 4. Key New and Modified Files

**New:**
- `config/test_runner.py`
- `learning/migrations/0007_stabilization_models.py`
- `learning/services/{__init__,access,scoring,simulations,analytics,resources,offline}.py`
- `learning/views/{__init__,accounts,dashboards,courses,assessments,simulations,resources,assistant,offline}.py`
- `learning/templates/learning/lesson_offline.html`
- `learning/test_stabilization.py`
- `.env.example`
- `.github/workflows/ci.yml`
- `docs/STABILIZATION_REPORT.md`

**Removed:**
- `learning/views.py` (replaced by `learning/views/` package)

**Modified:**
- `config/settings.py`, `config/urls.py`
- `learning/models.py`, `learning/forms.py`, `learning/assistant.py`, `learning/roles.py`, `learning/admin.py`, `learning/context_processors.py`, `learning/study.py`, `learning/modules_views.py`
- `learning/static/learning/offline.js`, `learning/static/learning/platform.css`
- `learning/templates/learning/{base,offline,lesson,dashboard_student,dashboard_faculty,faculty_simulation_edit,simulation_detail,simulation_play,simulation_result,faculty_analytics,report,faculty_resources,faculty_resource_edit}.html`
- `learning/test_modules.py`
- `Dockerfile`, `compose.yaml`, `README.md`

---

## 5. Automated Test & Build Results

- `.venv/bin/python manage.py check` — `System check identified no issues (0 silenced).`
- `.venv/bin/python manage.py makemigrations --check --dry-run` — `No changes detected`
- `.venv/bin/python manage.py migrate` — applied `learning.0007_stabilization_models` cleanly to local `db.sqlite3`.
- `.venv/bin/python manage.py test` — **41 / 41 tests passed** (32 baseline + 9 new stabilization regression test methods covering archiving, scoring, branching, cycles, analytics cohort math, query counts, resource validation/visibility, upload filtering, offline 401/batching/dedup/stale/quiz-gate, and `/healthz/`).
- Isolated test media verified: `media/` file count remained unchanged at `9` across repeated test runs (pre-existing files untouched).
- `manage.py check --deploy` (with `DJANGO_DEBUG=0`, `DJANGO_HTTPS=1`, placeholder secret & host) — exited `0` with only 2 intentional host-specific warnings:
  - `security.W005` (`SECURE_HSTS_INCLUDE_SUBDOMAINS=False` by default; opt-in via env once all subdomains use HTTPS).
  - `security.W021` (`SECURE_HSTS_PRELOAD=False`; opt-in after verifying long-term HTTPS policy).
- Frontend bundle build via `./node_modules/.bin/esbuild` (matching `package.json` `scripts.build`) — succeeded in `96ms` (`viewer.shared.js`, `atlas.bundle.js`, `specimen.bundle.js`).
- JS syntax checks via `node --check` passed on both `learning/static/learning/offline.js` and rendered `/sw.js`.
- `docker compose config -q` — passed (`compose_config=OK`).
- Existing live database content validated: all 3 seeded simulations report `valid=True` (max scores `4`, `4`, `2`) and all 3 seeded resources have `same_course=True`.

---

## 6. Browser Verification Results

Verified in real headless **Chromium 159** (`tmp/browser_verify.mjs`) against an isolated SQLite copy (`tmp/verify.sqlite3`, leaving `db.sqlite3` untouched) at desktop (`1440×900`) and mobile (`390×844`) viewports:

**22 / 22 checks passed**, **0 console errors**, **0 failed HTTP responses (≥400)**.

| Check | Result |
| --- | --- |
| Homepage desktop & mobile (no horizontal overflow, no `atlas.bundle.js`) | PASS |
| 3D Atlas heart loads WebGL canvas cleanly (SwiftShader) | PASS |
| Student registration routes to `/dashboard/student/` with `user:<id>` scope | PASS |
| Open course enrolment updates dashboard | PASS |
| Offline lesson saves stripped `/offline-content/` into account-scoped Cache API | PASS |
| `/offline/` UI renders Online badge, pending count, saved rows, sync button | PASS |
| Quiz submission & retake save results | PASS |
| Simulation play step 2 renders `Previous decision feedback` (`history\|last` fix) | PASS |
| Simulation completes to saved debrief | PASS |
| AI Assistant returns grounded study response | PASS |
| Logout purges private offline cache and saved metadata | PASS |
| Second student sees isolated empty offline list (`rows=0`) | PASS |
| Faculty login, dashboard, simulation builder metrics/preview | PASS |
| Faculty analytics desktop & mobile (no overflow, full-width tables) | PASS |
| Faculty resources dynamic course→lesson dropdown filtering | PASS |
| Administrator dashboard governance console (no overflow) | PASS |

Screenshots were captured under `tmp/verify_screenshots/` and visually reviewed. Visual review caught and led to fixing: (1) `Step order` number input width, (2) analytics table horizontal clipping in 2-column grid, and (3) `Delete draft` label/banner wording on already-published unused simulations.

---

## 7. Known Limitations & Blocked Environment Verifications

- **`npm` binary not installed on PATH in this environment:** Frontend bundles were rebuilt directly with `./node_modules/.bin/esbuild` using the exact flags from `package.json` `scripts.build`. `npm ci` / `npm run build` are configured in `.github/workflows/ci.yml`.
- **Docker daemon unavailable locally:** `docker compose config -q` passed, while `docker compose build` / runtime container recreation could not be executed in this environment because the Docker daemon is not running.
- **PostgreSQL server not running locally:** PostgreSQL compatibility is preserved (pure Django ORM, `psycopg` 3.3.11) and verified in `.github/workflows/ci.yml` with `postgres:15-alpine`, but live PostgreSQL migration execution was not run locally.
- **Ollama not running locally:** Grounded BM25 synthesis runs cleanly by default; `OLLAMA_BASE_URL` / `OLLAMA_MODEL` / `OLLAMA_TIMEOUT_SECONDS` remain configurable.
- **Legacy pre-existing test artifacts in `media/`:** Nine `ecg*.txt` files created by earlier test runs prior to `IsolatedMediaTestRunner` were preserved intact in `media/course_resources/2026/12/` and can be reviewed/removed manually by the project owner if undesired.
- **Pre-existing `Offline` queue retention on sign-out:** Signing out deletes private cached lesson HTML and the saved-lessons list while keeping any unsynced progress queue strictly scoped to `user:<id>` so another account cannot access it and the original user can sync upon signing back in.

---

## 8. Deployment Instructions

See the **Docker and PostgreSQL**, **Backup and restore**, and **Production deployment checklist** sections in [README.md](../README.md) and template configuration in [`.env.example`](../.env.example).

---

## 9. Remaining Recommendations

1. Run the GitHub Actions CI matrix (SQLite, PostgreSQL 15, frontend `npm ci && npm run build`) and test `docker compose build && up -d` plus volume recreation persistence in a staging host with Docker running.
2. Add faculty-facing audit views for simulation archive/restore events if required by institutional governance.
3. Evaluate adding CSRF-safe automated offline Playwright/browser tests simulating `navigator.onLine = false` reconnection and 50+ item queue flushing in CI.
4. Remove the 9 pre-existing `ecg*.txt` files from `media/course_resources/2026/12/` after confirming none are needed.
5. Conduct a small institutional pilot (5 students + 1 faculty reviewer) following `docs/proposal.md` before broader rollout.
