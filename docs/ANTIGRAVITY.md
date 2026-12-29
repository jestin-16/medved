# MEDVED implementation brief for Antigravity

Work in the existing Django project at `/home/jestin/Projects/MEDVED`. Implement the following phases in order. Begin with a short plan, then edit the code, migrate, test and inspect each phase in the browser. Continue through the phases without waiting for routine approvals. Report the last verified phase and the next action if interrupted.

## 1. Protect the working project

Read `README.md`, `docs/proposal.md`, `config/urls.py`, `config/settings.py`, the `learning` app, its templates and tests, and `frontend/`. Check Git status before editing. At handoff the repository has no commits and the application files are untracked. Treat them as valuable working code. Keep the database, migration history, user accounts, scores, bookmarks, model packs, licences and unrelated edits intact. Make a timestamped local backup of the source and a consistent SQLite backup with Python's sqlite3 backup API under the ignored `tmp/` directory before migrating. Never reset or clean this repository. Keep changes local.

Run the existing tests first. The baseline has 13 passing tests. Keep Django templates, the existing auth user, Three.js, SQLite development and PostgreSQL/Docker support. Add profile or application models with additive migrations where needed. Edit JS in `frontend/` and rebuild with `npm run build`. Keep bundled assets available locally.

## 2. Give MEDVED a public homepage

- Serve the homepage at `/` named `home`. Move the existing interactive viewer to `/atlas/` named `atlas`. Redirect old links like `/?model=heart` to `/atlas/?model=heart`. Keep model search, layer selection, guest access, bookmarks, mobile controls and attribution working.
- Check `learning/study.py`, `base.html`, `lesson.html`, `library.html`, `courses.html`, `practice.html`, `.page-home` CSS rules and tests that assume the atlas lives at the root. Keep the logo linked to Home and give the atlas its own navigation item.
- Design a responsive homepage in the existing teal, navy and white visual style. Lead with “Explore anatomy in 3D” and a short explanation for medical, nursing and allied health learners. Feature a large existing heart render with selectable brain and skull previews. Link the selected preview directly to its interactive model. Avoid downloading the full atlas on the homepage.
- Include Explore atlas, Create account and Sign in. For signed-in users show Go to dashboard. Feature the actual 3D foundations course when available, a sample lesson, practice and a faculty application link. Use database content and real destinations. Do not invent testimonials, user counts, institutional endorsements or working AI features.
- Provide consistent header, mobile menu, footer, model credits, visible focus, descriptive labels and useful empty states. Check contrast and keyboard navigation.

**Verify** that a guest can open the heart, isolate a part, bookmark it, return home, open a lesson and complete practice.

## 3. Build account and role workflows

Use one sign-in form and distinct registration paths. Preserve existing usernames and passwords. Use Django authentication, validation, session protection and CSRF. On login, respect a validated local next URL when the user has permission. Otherwise route to `/dashboard/` using server-side permissions. Preserve guest bookmarks through both login and signup.

| Role | Entry | Access |
| --- | --- | --- |
| Student | `/signup/student/` | Immediate learner access and personal dashboard |
| Faculty | `/signup/faculty/` or application from an existing account | Learner access while pending, teaching tools after administrator approval |
| Administrator | Existing Django superuser or local createsuperuser command | Administration dashboard and Django admin |

- Turn `/signup/` into a clear Student or Faculty choice. Preserve existing signup POST compatibility. Collect name, username, email and confirmed password. Faculty also provide institution and department. Keep applications linked to the existing account and prevent duplicate pending applications.
- Show pending, approved or declined status with useful next steps. Use the existing Faculty group and preserve legitimate staff permissions and course assignments. Provide migration or setup logic for existing faculty and instructors. Group setup must work on an empty database without depending on demo data. Never accept staff, superuser, approval or group flags from public forms.
- Only administrators may approve or decline requests. Record reviewer, time and decision. Ensure repeat submissions are safe. Check permission and course ownership on every protected endpoint, including existing reports and direct POST requests. A revoked teacher must lose teaching access without losing student history.
- Include profile editing, password change, password reset with Django's token flow, clear errors and POST logout. Use console email locally and document environment-based email configuration for deployment. Keep passwords, tokens and secrets out of source control.

**Verify** anonymous, student, pending faculty, approved faculty, other instructor, revoked faculty and administrator access. Test forged form fields, direct URLs, cross-course IDs and unsafe redirects.

## 4. Give each user a useful dashboard

Use a common responsive layout with role-specific navigation. Make every number database-backed and every action functional. Keep the atlas accessible from every dashboard.

### Student at `/dashboard/student/`

Lead with Continue learning. Show enrolled courses, published lessons, progress, recent grades, practice history, saved models and objectives to review. Store real completion or last-viewed state if needed. Explain how progress is counted and handle courses without lessons. Link missed answers to the matching lesson or atlas topic. For a new account, offer an open course and the first practice round. Preserve private enrolment rules.

### Faculty at `/dashboard/faculty/`

Show assigned courses, enrolment counts, recent submissions and frequently missed objectives. Provide working forms for creating and editing lessons, linking atlas topics, drafting and publishing quizzes, adding answer explanations, and reviewing first attempts and retakes. Scope forms, queries and reports to assigned courses. Keep public sample designation and instructor assignment under administrator control. Show a helpful state when no course is assigned. Preserve existing grade snapshots when editing content.

### Administrator at `/dashboard/admin/`

Show pending applications first. Support approval, rejection and revocation with confirmation and an audit history. Provide user and course search, instructor assignment, roster management, open or closed enrolment controls and aggregate participation. Reuse the existing Django admin for detailed management where useful. Preserve `/admin/`. Prevent accidental lockout of the last active administrator.

**Verify** using isolated test data. Register an instructor, approve them, assign a course, publish a lesson with a linked model and quiz, enrol a student, complete the quiz twice, then verify the student history and the instructor's report. A second student and unrelated instructor must not see those records.

## 5. Finish and demonstrate

Run the following checks after implementation. Use the existing virtual environment. Apply reviewed migrations to the local development database after the backup.

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check --dry-run
.venv/bin/python manage.py migrate
.venv/bin/python manage.py test
npm run build
docker compose config -q
```

Use temporary local environment values for Compose validation if needed. Exercise the app with an isolated PostgreSQL test database where available. Keep the existing SQLite database and Docker volumes intact. Update tests for intentional routing changes without weakening the previous permission, scoring or asset checks.

Check phone and desktop layouts at 390, 768 and 1440 pixels. Check keyboard access, empty accounts, invalid form submissions, browser console errors, broken links and missing assets. Test a browser without WebGL and retain the static study previews. Use separate temporary accounts for each role without publishing credentials. Document setup, role provisioning, environment variables and new routes in README. Leave one local server available and report its actual URL.

Finish with changed files, migrations, test counts, screenshots of the home and dashboard pages, known limitations and the exact steps to try each role. Distinguish verified features from pending work. Leave AI tutoring, simulation and offline sync for a separate milestone.
