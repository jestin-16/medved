# 15 — Risks, Limitations & Mitigations

| # | Risk / Limitation | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| 1 | **Outdated 2018 regulatory edition** (vs KUHS 2023 & NMC 2023/2024 updates; IPC/CrPC→BNS/BNSS, RNTCP→NTEP, NIS updates) | **High** | **Certain** | Immutable `cbme-2018` edition tag; visible non-equivalence & `edition_check` banners on `FM`, `CT`, `CM`, `PS` rows; never merge silently with KUHS 2023 |
| 2 | **Missing external source documents** (GMR 2018 policy hours/marks, Table 11, AETCOM booklet, Integration doc) | **High** | **Certain** | Refuse to invent hours/marks/Table 11 rules; track waiver/acquisition in `OPEN_QUESTIONS.md`; keep `has_policy_hours=False` |
| 3 | **False clinical certification / regulatory liability** | **Critical** | Medium (if sloppy) | Hard architectural barrier: digital activities NEVER write `observed`/`certified`; mandatory disclaimers on dashboards, logbooks & printouts |
| 4 | **Copyright / licensing violations on medical media** (Radiopaedia NC, Z-Anatomy BY-SA, Dermatology photos) | **High** | High (without gate) | `AssetAttribution` gate; prefer CC BY 4.0 / Public Domain / institutional consented; block unverified assets from publication |
| 5 | **Patient privacy / PHI leakage** (logbooks, case sims, derm/radiology images) | **Critical** | Medium | Fictional vignettes only; de-identification checklist; zero patient-name/MRN upload fields; access-controlled downloads with `nosniff` |
| 6 | **Adult male 3D atlas misrepresentation** (female/pediatric anatomy) | **High** | Medium | Persistent disclaimer wherever BodyParts3D renders; never use male atlas to teach newborn/obstetric anatomy (`PE`/`OG`); use HuBMAP/2D diagrams |
| 7 | **Content-authoring bottleneck** (~475–500 SME person-days for all 23 subjects) | **High** | **High** | Launch narrow Anatomy pilot (~45 comps) first; CSV bulk MCQ import; OER-first reuse; AI drafts strictly human-reviewed |
| 8 | **Source-PDF defects imported silently** (`PS5.2`, `PS19.2`, `PA22.3`, `SU26.2`, `IM6.13`, 27 blank/weird cells, 18 `P`-no-Col-H rows) | **Medium** | **High** (if using 9-col CSV) | Ingest 10-col JSON + errata YAML; store `defect_flags`; surface defect queue in faculty console |
| 9 | **Low-end Android / poor-connectivity failure** (11 MB `muscular.bin.gz`, microscopy tiles) | **Medium** | **High** | Lazy-loading, opt-in offline packs, 25 MB soft cap, static WebP posters & 2D SVG fallbacks |
| 10 | **Cross-department permission leaks** in multi-faculty rollout | **High** | Medium | Server-side department scoping in `learning/services/access.py` + explicit negative permission tests |
| 11 | **Local-vs-CI runtime gap** (`npm`, Docker daemon, Postgres absent locally in prior session) | **Medium** | Medium | Mandatory CI run (SQLite + Postgres 15 + esbuild) & staging backup/restore rehearsal (`MBBS-001`, `MBBS-071`) |
