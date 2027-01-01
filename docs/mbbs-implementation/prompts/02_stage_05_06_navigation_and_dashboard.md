# Prompt 02 — Stages 5 & 6: MBBS Curriculum Explorer & Student Dashboard (`MBBS-019`–`MBBS-027`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Ship the responsive MBBS curriculum explorer (`/curriculum/mbbs/<edition>/...`) with search, filters, Harden integration links, edition/defect banners, and Student Dashboard progress cards.

## Required Context Files
- `docs/mbbs-implementation/05_SYSTEM_ARCHITECTURE.md`
- `docs/mbbs-implementation/07_STUDENT_EXPERIENCE.md`
- `docs/mbbs-implementation/analysis/subject_stats.json`

## Existing Code to Inspect
- `config/urls.py`, `learning/kerala.py`, `learning/views/dashboards.py`, `learning/forms.py`
- `learning/templates/learning/{kerala_map,dashboard_student,unit_material,base}.html`
- `learning/static/learning/{kerala,platform}.css`

## Exact Requirements
1. After the importer checks pass, add `learning/views/mbbs.py` and URL routes: `/curriculum/mbbs/<slug:edition>/`, `.../<str:subject_code>/`, `.../<str:subject_code>/<str:code>/`.
   Include topic and optional phase navigation. Present suggested phases explicitly and handle unassigned subjects.
2. Add filters (`Core`, `Domain`, `Level`, `Cert`, `AETCOM`, `3D`, `Flagged`) + keyword search (Postgres `SearchVector` w/ SQLite `icontains` fallback) + pagination.
3. Show Cross-Subject Integration panel (inbound/outbound `CompetencyIntegration` links, clearly labeled non-owning) and prominent **CBME 2018 vs KUHS 2023** & `edition_check` warning banners.
4. Keep `/library/kerala/mbbs/1/` working and cross-link clearly to `/curriculum/mbbs/cbme-2018/`.
5. Extend `UserProfile` (additive nullable `curriculum_edition`, `current_phase`), keeping `study_period` untouched. Add `CompetencyBookmark` and MBBS progress cards on `/dashboard/student/` (**never** display Certified from digital activity!).

## Scope Boundaries
- Do NOT auto-grant access via `CurriculumLink` — always route through `learning/services/access.py`.
- Do NOT alter existing Nursing `ANAT 105` views or test contracts.

## Testing & Acceptance Criteria
- Bounded queries (fewer than 10 per list view) verified via `assertNumQueries`.
- All 23 subjects, 412 topics, 2,947 competencies browseable at 390/768/1440 px with 0 console errors and clean empty/404 states.
- Existing + new view/permission tests pass.
