# 05 — System Architecture

## 1. Guiding Principle

Extend MEDVED's existing **monolithic modular Django 5.2 + PostgreSQL/SQLite + vanilla JS/esbuild/Three.js** architecture. **Do NOT introduce React/Next.js, microservices, Celery, or vector DB infrastructure prematurely.** MEDVED's server-rendered templates + `learning/services/` layer + esbuild browser bundles already serve 2,234 3D meshes, branching simulations, offline sync, and BM25 RAG cleanly.

## 2. High-Level Target Architecture

```mermaid
flowchart TB
  subgraph Client["Browser / PWA Client (Desktop & Mobile)"]
    TPL["Server-Rendered Django Templates"]
    V3D["Three.js Bundles (esbuild): atlas, organ, specimen + clippingPlanes"]
    WID["Interactive JS Widgets: spotter, microscopy, charts, pathway, calculators"]
    SW["Service Worker (medved-shell-v3) + Account-Scoped Cache API"]
  end

  subgraph Web["Django 5.2 Application (Gunicorn + WhiteNoise)"]
    URL["config/urls.py"]
    subgraph Views["learning/views/"]
      VM["mbbs.py (NEW): edition/phase/subject/topic/competency"]
      VL["logbook.py (NEW): entries & faculty sign-off"]
      VE["Existing: courses, assessments, simulations, dashboards, curriculum, resources, assistant, offline"]
    end
    subgraph Services["learning/services/"]
      SA["access.py (Single visibility truth)"]
      SC["curriculum.py + competency_progress.py (NEW)"]
      SS["scoring.py + simulations.py"]
      SO["offline.py + resources.py + analytics.py"]
    end
    RAG["learning/assistant.py (BM25 + optional Ollama)"]
  end

  subgraph Data["Persistence Layer"]
    DB[("PostgreSQL 15 / SQLite dev")]
    MED[("media/ volume via /resources/<id>/download/")]
    STAT[("staticfiles/ (BodyParts3D, HuBMAP GLBs, WebP slides)")]
  end

  Client --> URL --> Views --> Services --> DB
  VE --> RAG --> SA
  VE --> MED
  V3D --> STAT
  SW --> VE
```

## 3. Core Architectural Invariants (Preserved + New)

1. **Access follows ownership, NEVER curriculum links**: `CurriculumLink` and `CompetencyIntegration` never bypass `accessible_lessons_qs()`, `accessible_resources_qs()`, or `accessible_simulations_qs()` (`learning/services/access.py`).
2. **Immutable curriculum editions**: `cbme-2018` (MCI/BoG 2018), `kuhs-mbbs-2023`, `kuhs-nursing-2021`, `kuhs-bpt-2024`, and `kuhs-mlt-2024` coexist as separate `CurriculumEdition` records with stable slug keys. Never mutate or merge historical editions.
3. **Existing KUHS routes unchanged**: `/library/kerala/`, `/library/kerala/<programme>/<period>/`, `/library/kerala/anatomy/uterus/`, and `/dashboard/faculty/curriculum/` keep working verbatim. New MBBS explorer mounts cleanly at `/curriculum/mbbs/<edition>/`.
4. **Six-state progress separation**: Digital events (`LessonProgress`, `Attempt`, `SimulationAttempt`) can never write `observed` or `certified` states in `CompetencySignOff`.
5. **Single upload & serving gateway**: All uploaded files continue routing through `learning/services/resources.py` validation and `/resources/<id>/download/` (`nosniff`, `private, no-store` for enrolled content).
6. **Zero-PHI & safety guardrails**: Fictional cases only; `PATIENT_ADVICE_RE` remains active in `learning/assistant.py`; pharmacology exercises display explicit educational disclaimers.

## 4. Import, Export, Versioning & Audit Pipeline

- **Source-of-truth input**: `docs/mbbs-implementation/analysis/core_competencies_full.json` + `integration_rows_full.json` + optional faculty-verified errata YAML (NEVER the lossy 9-column `competencies.csv`).
- **Idempotent command**: `python manage.py import_mbbs_curriculum --edition cbme-2018 --dry-run` computes SHA-256 checksums, validates every row (code normalization, blank/defect flags, duplicate-host guard for `IM6.13`), prints diff report, and writes inside `transaction.atomic()` only when `--dry-run` is omitted.
- **Preserving edits on re-import**: Never overwrite faculty-added `CurriculumLink` review statuses, `Question` edits, or `LogbookEntry` records. Store original source wording in `source_wording` separate from any `editorial_note`.
- **Audit logging**: Record curriculum imports in `CurriculumImportLog` (command, checksum, user/CLI, counts, warnings) and reuse `RoleAuditEntry` for faculty role changes; log every `CompetencySignOff` action immutably.

## 5. Performance, Caching & Offline Strategy

- **Database indexes & query budgets**: Compound indexes on `(edition, subject, topic)`, `(edition, core_status)`, `(edition, level)`, plus `select_related` / `prefetch_related` so list views execute ≤10 SQL queries (O(1) with page size).
- **Search**: Use PostgreSQL `SearchVectorField` + GIN index (with SQLite `icontains` fallback in dev/CI) across `code`, `wording`, `topic`, and `subject` — keeps stack zero-dependency (no Elasticsearch/Meilisearch needed for 2,947 rows!).
- **HTTP caching**: Immutable static 3D packs/slides served via WhiteNoise with long `max-age` + content hash; personalized HTML stays `private`.
- **Offline limits**: Continue stripping account data via `/lessons/<id>/offline-content/`. Add explicit **size estimator** and **opt-in media toggle** (exclude heavy `.bin.gz` / microscopy tiles from automatic offline cache; enforce ~25 MB per-account soft cap with graceful quota-exceeded UI).
- **Backup & Recovery**: Existing `pg_dump` + `/app/media` tarball runbook (`README.md`) covers all new models automatically; verify restore before institutional launch (`MBBS-071`).

## 6. Modularity: Keeping Code Clean

Add focused modules mirroring existing conventions:
- `learning/views/mbbs.py` (explorer, subject/topic/competency detail, search)
- `learning/views/logbook.py` (student logbook & faculty verification queue)
- `learning/services/competency_progress.py` (6-state rollup calculator)
- `learning/management/commands/import_mbbs_curriculum.py`
- `frontend/spotter.js`, `frontend/charts.js`, `frontend/microscopy.js`, `frontend/pathway.js`, `frontend/calculators.js` (compiled by `esbuild` alongside existing `atlas.js`, `organ.js`, `specimen.js` — each loaded ONLY on the pages that need it!).
