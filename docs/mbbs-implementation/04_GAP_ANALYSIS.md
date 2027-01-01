# 04 — Gap Analysis & Prioritisation

> Full matrix in [FEATURE_MATRIX.csv](FEATURE_MATRIX.csv) (24 features across P0–P3).

## 1. Where MEDVED Stands Today vs Full MBBS Needs

| Category | Competencies Affected | Existing MEDVED Reality | Key Gap |
|---|---:|---|---|
| Core knowledge & comprehension (`K`, `KH`) | 1,888 (`New content`) + partial | `Lesson`, `Question` (3-opt MCQ + keyword SAQ), `CourseResource`, RAG assistant | 4-option MCQ, competency FK, bulk content authoring, spaced repetition |
| Spatial / 3D / Anatomy & allied | 308 High / 374 Med 3D | 2,234 BodyParts3D meshes, 16 `TOPICS`, `VH_F_Uterus.glb`, 10 ANAT 105 Nursing samples | Plane slicer (`T8/T10/L1`), hotspot/bone-orientation quiz, female pelvis context, ear/larynx |
| Visual / diagnostic / interactive widgets | 299 (`New feature`) | Static image uploads only | Virtual microscopy, 2D spotter/OSPE, ECG, spirometry, metabolic pathways, growth charts, partograph |
| Clinical case reasoning & procedures | 955 High / 284 Med sim | Graph-validated branching `Simulation` engine (3 seeded sims) | Tabbed patient-chart UI, Competency M2M, authoring scale |
| Physical / certifiable `P` skills & logbook | 264 (`Physical practice`) | None (`LessonProgress.completed` only) | `LogbookEntry`, `CompetencySignOff`, strict faculty-only verification |
| AETCOM, ethics, community field work | 161 (`Faculty-managed`) | Basic text/simulations | External AETCOM booklet, reflection/rubric grader, field-visit logs |
| Ambiguous / truncated source items | 2 (`PS5.2`, `PS19.2`) | None | Faculty verification workflow & defect badges |

## 2. Priority Tiers (P0 → P4)

- **P0 — Essential Foundations** (`Stages 1–5` foundations): CI/Postgres verification, curriculum errata/validation, additive multi-edition DB models, idempotent importer (10-col JSON), MBBS browser & edition isolation, `AssetAttribution` governance.
- **P1 — High-Value Initial Functionality** (`Stages 5–11` pilot core): Cross-subject integration panel, student MBBS dashboard & search, **Human Anatomy pilot (45 competencies (38 core, 7 non-core))**, Three.js clipping-plane slicer + hotspot quiz, reusable 2D image spotter, physiology dynamic graph widget, 4-option MCQ + Competency tags, `CompetencyProgress` 6-state service, upgraded faculty coverage console & dept scoping.
- **P2 — Important Expansion** (`Stages 8–15`): Virtual microscopy viewer, metabolic pathway explorer, growth chart / partograph / epi calculators, prescription-audit & rubric grader, OSCE/OSPE mode, spaced-repetition queue, **Digital Logbook + faculty sign-off**, tabbed clinical simulation upgrade + 20 flagship cases, Phase I–III subject rollouts, O(1) competency analytics.
- **P3 — Advanced Functionality**: Compact subjects (`FM`, `PS`, `EN`, `AS`, `PM`, `RD`, `RT`, `DE`), AETCOM 15-scenario pack, inner-ear/larynx 3D models, diverse dermatology atlas, audiogram/visual-field widgets.
- **P4 — Long-Term Research & Innovation**: Detailed in [16_FUTURE_ENHANCEMENTS.md](16_FUTURE_ENHANCEMENTS.md) (adaptive learning, real-time collaborative OSCE rooms, DICOM teaching windowing, voice/simulated patient interviews, multi-institution federation).

## 3. Initial Subject Comparison — Choosing the Smallest High-Value Pilot

| Candidate Subject | Core Rows | 3D Reuse | New Eng Needed | Content Effort | Verdict |
|---|---:|---|---|---|---|
| **Human Anatomy (`AN` — Planes + Thorax slice)** | **~45 pilot** (of 409) | **Highest** (`body`, `spine`, `ribs`, `heart`, `lungs` exist!) | Plane slicer + hotspot quiz | **Low (2–3 wks)** | **WINNER — Best starting point** |
| Physiology (`PY`) | 137 | Low | Curve/waveform engine | Medium (10–14 wks) | Strong #2 companion |
| Pathology (`PA`) | 181 | None | Virtual microscopy + licensed slides | High (14–18 wks) | Too asset/licence-heavy for pilot #1 |
| General Medicine (`IM`) | 506 | Partial (`heart`/`lungs`) | ECG + case tabs + logbook | Very High (28–40 wks) | Best Phase III hub, worst pilot #1 |
| Radiodiagnosis (`RD`) | 13 | High (cross-sections) | Slice viewer + blank assessments! | Low (3–4 wks) | Great mini-addon to AN Thorax pilot! |
| Pediatrics (`PE`) | 406 | None (adult atlas invalid) | Growth charts + 23 cert logbooks | High (20–28 wks) | Wrong first fit without logbook |

**Recommendation**: Start with **Anatomy (`AN`) — Orientation, Anatomical Planes, Cross-Sections (`T8/T10/L1`), and Thorax (`AN21–AN25`)** paired optionally with the **6 `RD`-cross-listed plane/CXR views** (`AN13.4`, `AN20.6`, `AN25.7`, `AN43.7`, `AN51.1`, `AN51.2`). It proves end-to-end MBBS value on MEDVED's strongest existing stack in ~4–6 weeks.
