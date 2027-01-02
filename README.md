# MEDVED

A Django learning platform with an interactive Three.js anatomy atlas, virtual clinical and procedural simulations, grounded RAG study assistant, model identification practice, graded lessons, cohort analytics, and account-isolated offline reading. The atlas includes all 2,234 meshes, 3,432 searchable concepts and 15 display groups from a pinned BodyParts3D distribution. Sixteen study views have curated descriptions, activities and links to OpenStax. See the [pilot proposal](docs/proposal.md) for the wider roadmap and the [Phase 1 stabilization report](docs/STABILIZATION_REPORT.md) for recent integrity and pilot-readiness work.

## Local use

From an existing, prepared workspace run `.venv/bin/python manage.py runserver`. A fresh checkout needs the following setup.

```bash
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo
.venv/bin/python manage.py seed_atlas
.venv/bin/python manage.py seed_curriculum
.venv/bin/python manage.py seed_kerala
.venv/bin/python manage.py runserver
```

The bundled JS, fonts, icons and model files are ready to serve. The viewer needs a modern browser with WebGL 2 and gzip stream support. The 16 study views include static previews for browsers without WebGL. The local server must stay running.

- Open [MEDVED Home](http://127.0.0.1:8000/) for three short atlas challenges and a study guide with a hand diagram. Hide the labels to practise recall, then open the hand in 3D. The full navigation is available inside the app. Legacy `/?model=<key>` links redirect to `/atlas/?model=<key>`.
- Open the [Kerala curriculum map](http://127.0.0.1:8000/library/kerala/) to browse selected KUHS programmes. B.Sc. Nursing Semester 1 includes ten ANAT 105 practice lessons with guided 3D exploration and 30 questions. Sign in and enrol to save progress. These independent samples await faculty review. See the [sources, study periods and upgrade notes](docs/KERALA_CURRICULUM.md).
- Open [3D Atlas](http://127.0.0.1:8000/atlas/). Press `/` to search names, FMA concepts or FJ mesh IDs. Drag to orbit, right-drag to pan, and scroll or pinch to zoom. Use the camera menu for standard directions. Select a mesh or label to inspect it, or choose a row in Parts to isolate it.
- Open [Full body](http://127.0.0.1:8000/atlas/?model=body) in Systems to combine layers. The initial combination shows the skeleton, heart, arteries and veins. Tick other layers to add them. Each group downloads on demand. A bookmark preserves the model or system, excluding temporary camera and layer changes.
- [Create a student account](http://127.0.0.1:8000/signup/student/) (or choose a role at `/signup/`) and join **3D anatomy foundations** in the [study library](http://127.0.0.1:8000/library/). The [student dashboard](http://127.0.0.1:8000/dashboard/student/) shows Continue learning, course progress, graded lessons, missed objectives, simulation history, 3D practice history, study recommendations and saved models. Guest bookmarks transfer to the account on this browser when signing in or signing up.
- [Virtual simulations](http://127.0.0.1:8000/simulations/) support branching case studies, procedures and practical demonstrations with graph-validated path scoring, duplicate-submit protection, faculty preview mode, and archiving that preserves historical attempts.
- [Practice](http://127.0.0.1:8000/practice/) draws five distinct models. Scores for completed rounds are saved for signed-in students. This is a self-study activity. Model identifiers are visible to the browser.
- [Offline saved lessons](http://127.0.0.1:8000/offline/) store stripped lesson copies (`/lessons/<id>/offline-content/`) isolated by account without personal dashboard details or grades. Private cached content is removed on sign-out or account change. Progress updates queue per account, sync in batches of up to 50 with idempotency keys (`client_event_id`), preserve failed items for retry, and respect required graded quizzes.

## Accounts, roles and provisioning

MEDVED uses Django authentication with server-side role routing at `/dashboard/`:

- **Student** (`/signup/student/`): Immediate learner access and personal dashboard at `/dashboard/student/`.
- **Faculty** (`/signup/faculty/` or `/account/faculty-apply/`): Collects institution and department. Applicants keep learner access while `pending` and gain `/dashboard/faculty/` teaching tools only after administrator approval.
- **Administrator** (`createsuperuser`): Routes to `/dashboard/admin/` and `/admin/`.

1. Run `.venv/bin/python manage.py createsuperuser` to create an administrator account (no administrator password is shipped).
2. In `/dashboard/admin/`, review pending faculty applications (approve or decline with audit notes), revoke active faculty access without deleting student history, search users and courses, assign instructors, toggle open/closed enrolment, manage course rosters and control `public_sample` lesson flags.
3. The `Faculty` permission group is provisioned automatically on `migrate` (via migration and `post_migrate`) so role workflows work on an empty database without demo data. Keep student accounts non-staff.
4. Approved instructors author lessons, link 3D atlas topics, create and edit multiple-choice and structured short-answer questions, manage validated branching simulations (with archive/restore and protected deletion when attempts exist), manage course resources (validated cross-course links, file types, sizes, and `enrolled`/`public` visibility), and inspect cohort-accurate analytics (`/dashboard/faculty/analytics/`) and lesson reports (`/reports/<lesson_id>/`) scoped strictly to their assigned courses.
5. Account management routes include `/login/`, `/logout/` (POST), `/account/` (profile editing), `/account/password/` (password change), and `/password-reset/` (Django token-based reset).

## Key routes

- `/` — Public homepage (`home`)
- `/healthz/` — Lightweight application and database health check (`health_check`)
- `/atlas/` — Interactive 3D Anatomy Atlas (`atlas`)
- `/simulations/`, `/simulations/<id>/`, `/simulations/<id>/play/` — Virtual medical & healthcare simulations
- `/assistant/` — Grounded RAG AI study assistant, summarizer & quiz generator (`assistant`)
- `/library/` — Multi-discipline study library and open courses
- `/practice/` — 5-model 3D identification practice
- `/offline/`, `/lessons/<id>/offline-content/`, `/manifest.webmanifest`, `/sw.js`, `/api/offline-sync/` — Account-isolated PWA offline reading and batched progress sync
- `/api/atlas/resources/`, `/api/faculty/lessons/`, `/resources/<id>/download/` — Authorized resource APIs and downloads
- `/signup/`, `/signup/student/`, `/signup/faculty/` — Registration entry points
- `/login/`, `/logout/`, `/password-reset/` — Authentication and recovery
- `/account/`, `/account/faculty-apply/`, `/account/password/` — Profile, faculty status, password change
- `/dashboard/` — Role-based redirect to `/dashboard/student/`, `/dashboard/faculty/`, or `/dashboard/admin/`
- `/dashboard/faculty/resources/`, `/dashboard/faculty/analytics/` — Faculty resource management & cohort learning analytics
- `/dashboard/faculty/simulations/new/`, `/dashboard/faculty/simulations/<id>/edit/`, `.../archive/`, `.../restore/`, `.../delete/` — Simulation authoring, validation, preview, archiving and restoration
- `/courses/`, `/lessons/<id>/`, `/lessons/<id>/quiz/`, `/results/<id>/`, `/reports/<id>/` — Courses, lessons, quizzes, saved results and instructor reports

## Code structure

Business logic and HTTP views are organized by domain:

- `learning/services/` — `access.py`, `scoring.py`, `simulations.py`, `analytics.py`, `resources.py`, `offline.py`
- `learning/views/` — `accounts.py`, `dashboards.py`, `courses.py`, `assessments.py`, `simulations.py`, `resources.py`, `assistant.py`, `offline.py` (with `learning/study.py` for public homepage, atlas, library, bookmarks and practice, and `learning/modules_views.py` kept as a compatibility re-export shim)

## Environment variables

Copy [`.env.example`](.env.example) to `.env` for Docker Compose or production configuration:

- `DJANGO_DEBUG` (`1` locally; set `0` in production)
- `DJANGO_SECRET_KEY` (required when `DJANGO_DEBUG=0`)
- `DJANGO_ALLOWED_HOSTS` (comma-separated hostnames, defaults to `localhost,127.0.0.1,[::1]`)
- `DJANGO_CSRF_TRUSTED_ORIGINS` (comma-separated origins for HTTPS reverse proxies)
- `DJANGO_HTTPS` (`1` behind a trusted TLS proxy), `DJANGO_HSTS_SECONDS` (default `3600`), `DJANGO_HSTS_INCLUDE_SUBDOMAINS` (`0` or `1`)
- `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` (optional PostgreSQL connection)
- `MAX_RESOURCE_UPLOAD_BYTES` (upload size limit in bytes; defaults to `10485760` / 10 MiB)
- `DJANGO_EMAIL_BACKEND` (defaults to `django.core.mail.backends.console.EmailBackend`; set to `django.core.mail.backends.smtp.EmailBackend` for SMTP)
- `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, `EMAIL_USE_SSL`, `DEFAULT_FROM_EMAIL`
- `OLLAMA_BASE_URL`, `OLLAMA_MODEL`, `OLLAMA_TIMEOUT_SECONDS` (optional local Ollama endpoint for grounded tutor generation; defaults to local BM25 synthesis when unset or unreachable)

## Docker and PostgreSQL

This optional stack uses its own database and does not copy local SQLite users. Copy `.env.example` to `.env` and set two independent secrets as `DJANGO_SECRET_KEY` and `POSTGRES_PASSWORD` (generate each with `openssl rand -hex 48`). Keep the same database password across restarts.

```bash
cp .env.example .env
# Edit .env to set DJANGO_SECRET_KEY and POSTGRES_PASSWORD
docker compose build web
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py seed_demo
docker compose run --rm web python manage.py seed_atlas
docker compose run --rm web python manage.py seed_curriculum
docker compose run --rm web python manage.py seed_kerala
docker compose up -d
```

Open [the containerised app](http://127.0.0.1:8010/) (health check: `http://127.0.0.1:8010/healthz/`). Gunicorn serves the app as non-root UID `10001`, WhiteNoise serves static assets, PostgreSQL persists in the `data` named volume, and uploaded course resources persist in the `media` named volume (`/app/media`). Stop with `docker compose down` (do **not** pass `-v` unless intentionally deleting persistent data).

### Backup and restore

**PostgreSQL (Docker Compose):**

```bash
# Backup database
docker compose exec -T db pg_dump -U medved -d medved -Fc > medved_backup.dump

# Restore database into a running clean database
docker compose exec -T db pg_restore -U medved -d medved --clean --if-exists < medved_backup.dump
```

**Uploaded media volume (Docker Compose):**

```bash
# Backup /app/media
docker compose exec -T web tar -czf - -C /app media > medved_media_backup.tar.gz

# Restore /app/media
docker compose exec -T web tar -xzf - -C /app < medved_media_backup.tar.gz
```

**SQLite (local development):**

```bash
.venv/bin/python -c "import sqlite3; s=sqlite3.connect('db.sqlite3'); d=sqlite3.connect('tmp/db_backup.sqlite3'); s.backup(d); d.close(); s.close()"
```

### Production deployment checklist

- Set `DJANGO_DEBUG=0` and a unique random `DJANGO_SECRET_KEY`.
- Set `DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS` to the exact institutional hostnames/origins.
- Terminate TLS at a trusted reverse proxy that overwrites `X-Forwarded-Proto`, and set `DJANGO_HTTPS=1`. Enable `DJANGO_HSTS_INCLUDE_SUBDOMAINS=1` and raise `DJANGO_HSTS_SECONDS` only once all subdomains enforce HTTPS.
- Configure SMTP variables for password-reset emails.
- Run `python manage.py migrate` before starting each updated image.
- Configure automated off-host backups for both PostgreSQL and the `/app/media` volume and test restoration periodically.
- Serve `/media/` downloads exclusively through MEDVED's authorized `/resources/<id>/download/` endpoint rather than exposing `/app/media` directly via Nginx/proxy.
- Monitor `/healthz/` and application logs; review the [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).

## Working on the MBBS features

Start new application branches from the latest `origin/main`. The [public planning branch](https://github.com/jestin-16/medved/tree/mbbs-implementation-planning-public/docs/mbbs-implementation) contains the roadmap and task tracker. A standard checkout can run the app and its tests without the local curriculum sources.

When upgrading an existing development checkout, back up your data and run `.venv/bin/python manage.py migrate` before launching Django. Migrations 0009–0019 add the catalogue, competency links, profile preferences, practice records, written assignments, simulation charts, and formative OSCE/OSPE practical stations (with monotonic edit-revision conflict protection). They leave the existing KUHS catalogue in place. The MBBS data import awaits academic review, so a fresh database has no imported MBBS competencies.

Signed-in learners can open `/practice/sets/`, `/dashboard/student/competencies/`, `/dashboard/student/revision/` and `/dashboard/student/stations/`. Timed sets use a session countdown that survives refreshes and allows late formative feedback. Competency filters need active records, and revision cards appear after missed assessed questions become due. Both the student dashboard and the queue show the full access-scoped due count (while the dashboard preview stays bounded). Deferring a revision card ("Leave due for later") hides it in-session without altering its schedule or overall due count, preserves the current page when cards remain (or clamps to the last available page when emptied), and bounds the skip list to 100 IDs. Use the synthetic browser tests below to exercise the flows without real student data.

### Formative practical stations (OSCE/OSPE)

From **Manage questions → Practical stations**, the assigned instructor can author, preview (read-only, no attempts created), publish, and close timed formative OSCE/OSPE stations using fictional tasks and optional authorised course diagrams. Diagrams are copied into immutable version snapshots; missing, corrupt, or unreadable diagrams (including a draft's own stored file on publish, reopen, or save-and-publish) fail safely inside an atomic transaction without leaving orphan rows, altering the live version, bumping edit revision, or leaking storage paths. Instructors can replace the diagram or uncheck *Keep current diagram* to deliberately switch to a text-only station.

Editing a published or attempted station creates a new version (`v2`, `v3`, …) while earlier attempts and in-progress runs stay pinned to their original version, diagram, timer, checklist, and debrief. Every save, publish, and close requires the current edit-state token (`<version_id>:<edit_revision>`) verified under row lock; stale edits from another tab return HTTP `409 Conflict` with preserved input and a comparison banner.

From the **Student dashboard**, enrolled learners see a compact **Practical stations** section (hidden when empty) prioritising active runs (**Resume**, including on closed stations), finished runs awaiting self-assessment (**Complete checklist**), and recent faculty feedback (**View feedback**). The full filterable, paginated list lives at `/dashboard/student/stations/`. From the **Faculty dashboard**, assigned instructors see a pending review count and oldest-first list of submitted runs awaiting formative checklist feedback, with a course-filtered paginated queue at `/dashboard/faculty/stations/reviews/`. Historical attempts remain reviewable if a learner's enrolment later changes; in-progress, already-reviewed, and self-review rows are excluded. Student self-assessment and separate faculty checklist reviews remain distinct and never alter quiz scores, lesson completion, revision scheduling, or certification.

### Faculty-reviewed written assignments

From **Manage questions → Written assignment**, the assigned instructor can publish a prescription audit, forensic report or AETCOM reflection using fictional material. Enter one to ten criteria, one per line. Enrolled learners can submit once per version from the published lesson. Closing an assignment preserves previous responses. Saving another version keeps the original instructions and criteria for each earlier review.

Reviewers award 0–4 whole points per criterion and submit final written feedback. The assignment is separate from quizzes, lesson completion and supervised certification. Students can read their own feedback while enrolled. Written responses stay out of offline copies.

### Simulation authoring

Use the [fictional case template](docs/simulation-template.json) as a worksheet for the faculty simulation builder. Keep drafts unpublished until reviewed. Select active competencies by edition and code. These tags describe the exercise and do not create reviewed curriculum links or sign-offs.

Create the steps first, then connect the choices using the indicated destination step numbers. For non-terminal steps, fill any of History, Exam, Labs or Imaging with fictional text (up to 3,000 characters per panel). Use only approved HTTPS teaching links. Learners see the current step’s chart in a collapsible panel. Use the arrow keys, Home or End to switch tabs. With scripting disabled all populated sections remain readable. Preview the full graph before publishing.

## Development and verification

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py migrate
.venv/bin/python manage.py test
npm ci
npm test
npm run build
```

Tests run automatically with an isolated temporary `MEDIA_ROOT` via `config/test_runner.py`, so uploaded test fixtures never touch `media/`. GitHub Actions (`.github/workflows/ci.yml`) runs Django checks, migrations, and tests on both SQLite and PostgreSQL 15 plus the frontend build.

For a standalone [synthetic widget preview](docs/WIDGETS.md) run `python3 tests/preview/widget_preview.py` and open the printed localhost URL. For a standalone multi-organ 3D viewer preview (Uterus v1.1, an original non-anatomical synthetic fixture, rapid-switch cleanup, and fallback states), run `python3 tests/preview/organ_preview.py` and optionally pass `--eval-dir <local-folder>` to inspect permitted local GLBs outside Git and `/static/`. To validate any local GLB against its crosswalk CSV and optional upstream `raw.manifest.csv` offline:

```bash
.venv/bin/python manage.py validate_organ_asset --organ-slug uterus
.venv/bin/python manage.py validate_organ_asset --glb /path/to/model.glb --crosswalk /path/to/crosswalk.csv --manifest /path/to/raw.manifest.csv --json
```

To run browser checks on Linux, use Node 22.12+, Python `.venv`, and Chromium. Set `CHROME_BIN` if Chromium is outside `/usr/bin/chromium`, and set `SHOTS_DIR` to store screenshots outside the repo. Leave localhost ports 8769, 8771, 8773, 8774, 8775, 8776, and 8777 available.

```bash
node tests/browser/widgets_browser.test.mjs
MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/e2e_browser.test.mjs
MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/session_03_browser.test.mjs
MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/session_04_browser.test.mjs
MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/session_05_browser.test.mjs
MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/organ_viewer_browser.test.mjs
```

Edit browser source in `frontend/`. Run `npm ci`, `python3 tools/vendor.py` and `npm run build` to regenerate browser dependencies. Commit the generated entry bundles together with their matching `viewer.shared-<hash>.js` chunks and any licence notices. Remove obsolete shared chunks from the source tree when the hash changes. The hash keeps cached imports tied to the correct build. To rebuild geometry from the pinned revision, run `python3 tools/build_atlas.py` followed by `uv run --no-project --with numpy --with embreex python tools/shade.py`. These build steps are optional for running the existing app.

### Competency search and CSV validation

Competency bookmarks and practice sets support relevance-ranked search across code, wording, subject, and edition. The bookmarks catalogue filter uses edition-qualified subject keys (`<edition>:<code>`) so repeated subject codes across curriculum editions never mix results; bare subject codes remain accepted for backwards compatibility. Searchable themed dropdowns progressively enhance native `<select>` controls and load only on the bookmarks and practice-set pages.

To validate a competency CSV without modifying the database (default behaviour):

```bash
.venv/bin/python manage.py import_competencies /path/to/competencies.csv
```

The validator checks UTF-8 encoding, required/duplicate headers, SHA-256 checksum, malformed codes, subject/topic sequence mapping, defect flags, and duplicates with zero writes (including zero `CurriculumImportLog` rows). Real curriculum ingestion (such as `cbme-2018`) remains disabled pending source verification and academic sign-off. Isolated tests may pass `--apply-synthetic --edition synthetic-<name>` to exercise idempotent persistence, strict atomic failure on duplicate/invalid rows (unless `--allow-partial` is passed), and preservation of existing faculty edits (unless `--update-existing` is passed).

## Sources and limits

BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. See the [official terms](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Geometry and terminology come from [Human Atlas, revision 1c38bf3](https://github.com/ashemag/human-atlas/tree/1c38bf35c254a891200d3cedecfd57abebe83d8d/public). MEDVED repacks this simplified distribution by topic, adjusts display groups, colours and lighting, adds vertex shading, and renders thumbnails. The [upstream attribution](learning/static/learning/models/ATTRIBUTION.md) and [software notices](learning/static/learning/third-party.txt) are bundled.

This adult male reference has partial structures and approximate labels. Some concepts overlap. Colours are illustrative and markers can point to underlying structures. The material is for education and needs faculty review before classroom assessment. Keep patient data out of this app.
