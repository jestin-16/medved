# 00 — Executive Summary: MBBS Curriculum Integration Master Plan

> **Task Boundary**: This document is a pure architecture, curriculum analysis, and implementation planning blueprint. **No application code, database schema, migrations, or original curriculum research files were modified.**

## 1. Strategic Verdict

MEDVED already possesses a remarkably clean, production-oriented Django 5.2 + Three.js foundation — including account-isolated offline reading, graph-validated branching simulations, cohort-accurate O(1) analytics, role-based dashboards, a grounded RAG assistant, 2,234 BodyParts3D meshes, a verified HuBMAP `VH_F_Uterus.glb` prototype, and a live KUHS B.Sc. Nursing (`ANAT 105`) pilot.

The extracted **2018 Competency Based Undergraduate Curriculum for the Indian Medical Graduate (Volumes I, II & III)** represents a vastly larger target:

| Dimension | Verified Count | Source / Caveat |
|---|---:|---|
| Source files analysed | **39** (`4` top-level + `35` batch notes) | Read-only from `origin/curriculum-analysis` (`ba81f3b`) |
| PDF pages accounted for | **690 / 690** | Vol I: 1–263, Vol II: 264–510, Vol III: 511–690 (p. 615 blank) |
| Original PDF in repo? | **No** | Verified against extracted Markdown/CSV only (`check-log.md`: 0 errors) |
| Subjects | **23** | 7 Pre/Para-clinical, 7 Medicine & Allied, 9 Surgery & Allied |
| Topics | **412 / 412** | Exact match to PDF-stated totals (pp. 23–25) |
| Core competencies | **2,947** (PDF states 2,949) | −2 explained completely by missing `PA22.3` and `SU26.2` |
| Core (`Y`) / Non-Core (`N`) / Other | **2,617 / 325 / 5** | 88.8% mandatory Core; 3 blank, `IM9.10`=`P`, `PE26.13`=`y` |
| Integration cross-listings (hosted) | **2,001** | Kept separate from core totals (1 source dup: `IM6.13` p. 226) |
| Certifiable procedures (Col H) | **54** | Plus **18** `Level=P`/`SH/P` rows missing Col H counts |
| AETCOM-linked core rows | **84** | External AETCOM booklet **not** included in PDF |
| Teaching hours / exam marks / pass % | **0 pages in PDF** | Must be sourced from applicable NMC/KUHS regulations |

## 2. Honest Fit Against Current MEDVED

Mapping **every single one of the 2,947 core competencies** ([COMPETENCY_MAPPING.csv](COMPETENCY_MAPPING.csv)) reveals a clear, balanced product strategy:

- **1,888 (64.1%)** — `New content required` (lessons, MCQs, SAQs, diagrams, clinical vignettes — existing Django models already handle most of these!).
- **333 (11.3%)** — `Partially supported` (mainly Anatomy + overlapping `OR`/`OP`/`OG` 3D views and 3 seeded simulations).
- **299 (10.1%)** — `New feature required` (virtual microscopy, 2D radiology/derm spotters, ECG/spirometry graphs, metabolic pathways, growth charts/partographs).
- **264 (9.0%)** — `Physical practice required` (hands-on skills, wet labs, manikins, certifiable `P` procedures — digital prep + faculty logbook only).
- **161 (5.5%)** — `Faculty-managed` (AETCOM ethics/counselling, community field postings).
- **2 (0.1%)** — `Requires clarification` (`PS5.2`, `PS19.2` truncated in source PDF).

**Critical insight on 3D**: Only **308 (10.5%)** competencies have **High** 3D suitability and **2,073 (70.3%)** need **NO 3D**. Investing exclusively in 3D would miss ~70% of the MBBS curriculum. MEDVED should pair its signature Three.js atlas with lightweight, reusable **2D spotters, interactive graphs, structured assessments, branching clinical simulations, and a strict faculty-verified logbook**.

## 3. Recommended Architecture & Compatibility

Extend MEDVED's existing modular Django + PostgreSQL/SQLite + vanilla JS/esbuild/Three.js stack — **do NOT rewrite or introduce heavy SPA frameworks**:

- Add a **multi-programme, immutable-edition hierarchy**: `Programme → CurriculumEdition → ProfessionalPhase → Subject → Topic → Competency` + `CompetencyIntegration` (M2M non-owning links) + `AssetAttribution` + later `LogbookEntry` / `CompetencySignOff`.
- Preserve **100% compatibility** with existing `Nursing` (2021), `MBBS` (KUHS 2023), `BPT` (2024–25), and `MLT` (2024–25) maps in `learning/curriculum.py` and the 10 seeded `ANAT 105` pilot lessons.
- Enforce **strict 6-state progress separation**: *Viewed → Lesson Completed → Knowledge Assessed → Skill Demonstrated Digitally → Skill Observed by Faculty → Competency Formally Certified*. Digital completion **never** grants clinical certification or institutional credit.

## 4. Roadmap, Effort & First Sprint

- **16 stages, 71 concrete implementation tasks** (`MBBS-001` through `MBBS-071`) tracked in [IMPLEMENTATION_TASKS.csv](IMPLEMENTATION_TASKS.csv) and [13_MASTER_TASK_CHECKLIST.md](13_MASTER_TASK_CHECKLIST.md).
- **Engineering effort**: ~**105–125 dev-days** (~21–25 person-weeks for a full-stack engineer; ~4–5 months with 1–2 developers) for the complete platform across all 16 stages.
- **Content creation effort**: ~**475–500 content/SME person-days** across all 23 subjects (heavily incremental — **do NOT wait to author all 2,947 competencies before launching!**).
- **Recommended First Pilot**: **Human Anatomy (`AN`) — Orientation, Planes, Cross-Sections & Thorax** (`AN1.1`, `AN21`–`AN25`, `AN44.1`, `AN51.1–51.2`, `AN55.1` — 45 competencies (38 core, 7 non-core)). It maximizes reuse of MEDVED's existing 3D Atlas, `Anatomical planes` sample, and `ANAT 105` workflow while introducing the highest-ROI new 3D capability (clipping-plane slicer + hotspot quiz).

## 5. Top 5 Non-Negotiable Governance Rules

1. **Edition isolation**: Never mix 2018 MCI/BoG competencies into KUHS 2023 or post-2023 NMC batches silently.
2. **No fabricated curriculum text**: Keep `PS5.2`, `PS19.2`, `PA22.3`, `SU26.2`, and 27 blank/non-standard cells explicitly flagged until verified.
3. **No auto-certification**: `LogbookEntry` approval and `P`-level certification are strictly faculty-only, audited actions.
4. **No PHI & no personal medical advice**: Keep all simulations fictional and retain `PATIENT_ADVICE_RE` safety guards in `learning/assistant.py`.
5. **Licensing & statutory checks**: Verify every external image/slide/ECG/GLB licence (`AssetAttribution`) and flag 2018 legal/programme references (`FM`, `CT`, `CM`, `PS`) for 2024–2027 updates.
