# First future session · MBBS-004 only

Use this prompt when the user explicitly starts the baseline. A request for review or planning ends with recommendations and makes no application changes.

> Record the current MEDVED regression baseline for MBBS-004. Run only the checks below. Stop before schema changes, imports, UI work or content creation.
>
> 1. Record the current commit, branch, working tree status and tool versions. Preserve all local changes and do not copy secrets or personal data into reports. Inspect `config/settings.py`, `config/urls.py`, `learning/models.py`, the latest migration, `learning/test_curriculum_pilot.py`, the CI workflow and package scripts. Identify the current edition keys, curriculum link constraints, role checks and offline boundaries.
> 2. From the repo root run `python3 docs/mbbs-implementation/batches/scripts/review_plan.py` and `python3 docs/mbbs-implementation/batches/scripts/validate_batches.py --run-fixture-tests`. Record any drift and stop if mappings disagree.
> 3. Use a disposable copy of the current source with separate settings for a temporary SQLite database and media directory. Confirm database, media and external service isolation before running Django. Run `.venv/bin/python manage.py check`, `.venv/bin/python manage.py makemigrations --check --dry-run` and `.venv/bin/python manage.py test learning` using the project virtual environment. Capture the real count, failures and skips. If a clean isolated setup is unavailable, report the skipped checks. Do not run migrations on the working database, change dependencies, copy user uploads, rebuild tracked bundles, clean files or contact staging.
> 4. Write a concise baseline in `docs/mbbs-implementation/batches/BASELINE.md`. Record the test setup, observed migration leaf, affected routes, current access and attempt invariants, results and any gaps. Record only MBBS-004 in `batches/STATE.json` and the matching checklist row. A skipped required check stays open. Report the next eligible task and stop. Do not start MBBS-010.

The historical 56-test count and migration 0008 are comparison points. Use the observed baseline for the subsequent work.
