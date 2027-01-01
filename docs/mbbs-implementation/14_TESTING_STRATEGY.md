# 14 — Testing & Verification Strategy

## 1. Automated Verification Matrix

| Layer | Test Type | Tooling | Mandatory Assertions |
|---|---|---|---|
| **Models & Migrations** | Unit + Round-trip | Django `TestCase` on SQLite & Postgres 15 | `makemigrations --check --dry-run`; migrate `0008 → 0009 → 0008 → 0009`; `CheckConstraint` & conditional `UniqueConstraint` parity across SQLite/Postgres |
| **Curriculum Importer** | Integration | `learning/test_curriculum_import.py` | `--dry-run` = 0 DB writes; re-import = 0 duplicates & preserves faculty `reviewed` status; 2,947 core + 2,001 integ (`IM6.13` logged safely); malformed code normalization; rollback on fatal error |
| **Permissions & Access Control** | Security | Django `Client` | Anonymous, student, pending faculty, approved faculty, wrong-dept faculty, revoked faculty, admin across every new `/curriculum/`, `/logbook/`, `/dashboard/faculty/curriculum/`, `/dashboard/admin/curriculum/` route; forged POST IDs return 403/404 |
| **6-State Progress Integrity** | Business Logic | Unit tests | Viewing lesson, submitting quiz, completing simulation, clicking 3D mesh, and offline sync NEVER create `observed` or `certified` `CompetencySignOff` records |
| **Assessment & Snapshots** | Regression | `test_assessments.py` | Existing 44 questions (3-opt MCQs + SAQ) unchanged; 4/5-opt MCQ & hotspot grading accurate; editing/deleting question leaves historical `Attempt.answers` untouched |
| **Logbook & Audit** | Business Logic | `test_logbook.py` | Students cannot self-approve; faculty cannot approve outside assigned subject; `CompetencySignOff` append-only; revoking faculty preserves sign-offs |
| **Frontend / 3D / Widgets** | Build + Browser | `npm run build` + headless Chromium (390/768/1440 px) | 0 console errors; clipping-plane slicer renders; no-WebGL fallback poster visible; touch targets ≥44 px; keyboard navigation works |
| **Performance** | Query & Load | `assertNumQueries` + Postgres `EXPLAIN ANALYZE` | Subject/topic/competency list views O(1) queries (≤10); search <200 ms; analytics O(1) queries matching `test_stabilization.py` |
| **Offline & PWA** | Browser + Unit | `test_stabilization.py` + manual offline check | Account isolation, sign-out purge, 401 JSON handling, 50-item batching, 25 MB quota-exceeded UX |
| **Accessibility** | Automated + Manual | axe-core + keyboard-only pass | WCAG 2.1 AA contrast, focus rings, alt text (no answer leaks!), skip link, `prefers-reduced-motion` |

## 2. CI Pipeline Additions (`.github/workflows/ci.yml`)

Keep existing SQLite, PostgreSQL 15, and esbuild jobs; add:
1. Run `import_mbbs_curriculum --dry-run` against fixture dataset in CI.
2. Add JS formula unit tests (`node --test`) for `charts.js` and `calculators.js` (growth percentiles, epi 2×2 math, Parkland formula).
3. Keep `IsolatedMediaTestRunner` (`config/test_runner.py`) enforcing zero test writes into `media/`.
