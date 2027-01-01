# Prompt 07 — Stage 11: Faculty Curriculum Console, Dept Scoping & Bulk CSV Import (`MBBS-049`–`MBBS-052`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Upgrade `/dashboard/faculty/curriculum/` to manage all 2,947 competencies efficiently with department-level scoping, a source-defect resolution queue, dry-run bulk MCQ/SAQ CSV import, and an Admin Edition & Asset Attribution console.

## Required Context Files
- `docs/mbbs-implementation/08_FACULTY_AND_ADMIN.md`
- `docs/mbbs-implementation/03_DATA_VALIDATION_REPORT.md`

## Existing Code to Inspect
- `learning/views/curriculum.py`, `learning/views/dashboards.py`, `learning/roles.py`, `learning/services/access.py`
- `learning/templates/learning/{coverage,dashboard_admin}.html`

## Exact Requirements
1. Upgrade `coverage` view with edition selector (`cbme-2018` / `kuhs-*`), subject/core/status filters, full-text search, pagination, and **Defect Queue** filter (`PS5.2`, `PS19.2`, `RD1.1–1.13`, 18 `P`-no-cert, blank cells).
2. Add optional `Course.curriculum_subject` scoping so faculty edit/review only their assigned courses/subjects (cross-dept POST returns 403/404; admins audited).
3. Build dry-run CSV bulk importer for faculty-authored MCQs/SAQs tagged to competency codes with downloadable row-error report.
4. Add `/dashboard/admin/curriculum/` and `AssetAttribution` management UI showing import SHA-256 logs and licence verification gates.

Test unauthorised direct object access, forged POST IDs, missing assignments, archived courses and CSV formula injection. Confirm previews make no writes. Log reviewer identity separately from course ownership.

## Acceptance Criteria
- Cross-department permission tests pass (403/404).
- Filtering 2,947 rows executes in <200 ms with O(1) queries.
- Existing KUHS Nursing `ANAT 105` coverage workflow stays intact.
