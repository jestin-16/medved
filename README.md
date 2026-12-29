# MEDVED

A Django learning platform with an interactive Three.js anatomy atlas, model identification practice, graded lessons and instructor reports. The atlas includes all 2,234 meshes, 3,432 searchable concepts and 15 display groups from a pinned BodyParts3D distribution. Sixteen study views have curated descriptions, activities and links to OpenStax. See the [pilot proposal](docs/proposal.md) for the wider roadmap.

## Local use

From an existing, prepared workspace run `.venv/bin/python manage.py runserver`. A fresh checkout needs the following setup.

```bash
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_demo
.venv/bin/python manage.py seed_atlas
.venv/bin/python manage.py runserver
```

The bundled JS, fonts, icons and model files are ready to serve. The viewer needs a modern browser with WebGL 2 and gzip stream support. The 16 study views include static previews for browsers without WebGL. The local server must stay running.

- Open [3D Atlas](http://127.0.0.1:8000/). Press `/` to search names, FMA concepts or FJ mesh IDs. Drag to orbit, right-drag to pan, and scroll or pinch to zoom. Use the camera menu for standard directions. Select a mesh or label to inspect it, or choose a row in Parts to isolate it.
- Open [Full body](http://127.0.0.1:8000/?model=body) in Systems to combine layers. The initial combination shows the skeleton, heart, arteries and veins. Tick other layers to add them. Each group downloads on demand. A bookmark preserves the model or system, excluding temporary camera and layer changes.
- [Create a student account](http://127.0.0.1:8000/signup/) and join **3D anatomy foundations** in the [study library](http://127.0.0.1:8000/library/). My courses contains graded lessons on the heart, skull and hand, saved feedback and recent scores. Guest bookmarks transfer to the account on this browser when signing in.
- [Practice](http://127.0.0.1:8000/practice/) draws five distinct models. Scores for completed rounds are saved for signed-in students. This is a self-study activity. Model identifiers are visible to the browser.
- The public anatomical planes lesson remains in the library. Its quiz saves results for enrolled students only.

## Faculty and course access

1. Run `.venv/bin/python manage.py createsuperuser`. No administrator password is shipped.
2. In [Django admin](http://127.0.0.1:8000/admin/), create an instructor with staff status and membership in the Faculty group created by `seed_demo`. Keep student accounts non-staff.
3. Assign the instructor to the course, replacing the inactive sample author for the supplied material. Add students to the roster or explicitly allow open enrolment. **Every signed-in user can join an open course and read all of its published lessons.** Keep private courses closed. A public sample is accessible to visitors, even on a closed course.
4. Instructors can edit their assigned lessons, choose an atlas topic and set three-option questions and explanations. Under My courses, Report shows missed objectives on first attempts and the full score list for each published lesson.

## Docker and PostgreSQL

This optional stack uses its own database and does not copy local SQLite users. Save two independent secrets in the ignored `.env` file as `DJANGO_SECRET_KEY` and `POSTGRES_PASSWORD`. Generate each with `openssl rand -hex 48`. Keep the same database password across restarts.

```bash
docker compose build web
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py seed_demo
docker compose run --rm web python manage.py seed_atlas
docker compose up -d
```

Open [the containerised app](http://127.0.0.1:8010/). Gunicorn serves the app, WhiteNoise serves static assets and PostgreSQL persists in a named volume. Stop with `docker compose down`. Run migrations before starting an updated build. A deployment needs its own DNS, TLS, access controls and tested backups. Set `DJANGO_ALLOWED_HOSTS` to the hostnames, and use `DJANGO_HTTPS=1` only behind a trusted TLS proxy that overwrites the forwarded protocol header. Review the [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/), including host-specific HSTS options. The local development server uses debug mode and a development-only secret.

## Development and verification

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py test
```

Edit Three.js source in `frontend/`. Run `npm ci`, `python3 tools/vendor.py` and `npm run build` to regenerate browser dependencies. Keep the generated bundle and its notice with the source. To rebuild geometry from the pinned revision, run `python3 tools/build_atlas.py` followed by `uv run --no-project --with numpy --with embreex python tools/shade.py`. These build steps are optional for running the existing app. Test assets, permissions, enrolment, scoring and results before deployment.

## Sources and limits

BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. See the [official terms](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Geometry and terminology come from [Human Atlas, revision 1c38bf3](https://github.com/ashemag/human-atlas/tree/1c38bf35c254a891200d3cedecfd57abebe83d8d/public). MEDVED repacks this simplified distribution by topic, adjusts display groups, colours and lighting, adds vertex shading, and renders thumbnails. The [upstream attribution](learning/static/learning/models/ATTRIBUTION.md) and [software notices](learning/static/learning/third-party.txt) are bundled.

This adult male reference has partial structures and approximate labels. Some concepts overlap. Colours are illustrative and markers can point to underlying structures. The material is for education and needs faculty review before classroom assessment. Keep patient data out of this app. The broader proposal's AI tutor, branching simulations and offline progress sync remain future work.
