# 11 — Content Creation & Governance Strategy

## 1. Realistic Content Scale (Why Phasing Is Essential)

Authoring high-quality, faculty-reviewed content for **all 2,947 competencies** upfront would stall launch for years. Estimate based on realistic medical-educator throughput:

| Content Tier | Estimated Volume | Unit Effort (draft + SME review + QA) | Est. Person-Days |
|---|---:|---:|---:|
| Micro-lessons (Core `Y` prioritized) | ~1,200–1,500 grouped lessons | 0.15–0.25 day/lesson | ~240 |
| MCQs (4-opt) + SAQs + Rationales | ~5,500–6,500 items | ~15–20 items/day w/ review | ~120 (part overlap w/ lessons) |
| Visual/media curation (slides, CXR, ECG, derm, SVGs) | ~1,500–2,500 curated assets | Licence + annotate + review | ~90 |
| Branching virtual patient + AETCOM sims | 35 flagship + ~60 shorter | 1.5–2 days/flagship, 0.5/short | ~75 |
| DOAP/OSCE/Logbook checklists | ~150–200 checklists | 0.25 day/checklist | ~40 |
| **Total (full 23-subject library)** | — | — | **~475–500 person-days** |

> **Rule**: Never block software milestones on full content completion. Ship the **Anatomy pilot (45 competencies (38 core, 7 non-core), ~16 content person-days)** first, validate with real students + 1 faculty reviewer, then scale subject-by-subject.

## 2. Authoring Quality Standard (Every Published Competency Pack)

1. **Plain-language learning objective** aligned to Miller level (`K` / `KH` / `SH` / `P`).
2. **Concise core explanation** (300–600 words, scannable, mobile-friendly, clinical correlate included).
3. **At least 1 visual/interactive anchor** where pedagogically relevant (3D link, SVG diagram, curve, annotated photo, or structured table).
4. **Minimum formative assessment**: ≥2 MCQs for `K`/`KH` + ≥1 structured SAQ or spotter for `KH`/`SH` + pre-lab checklist for `SH`/`P`.
5. **Explicit source citations** (OpenStax, StatPearls, institutional notes, verified OER) — zero unattributed scraping.
6. **Edition & safety banner** for any statutory (`FM`, `PS`), national programme (`CT` NTEP, `CM` NIS/NACO), or drug-prescribing (`PH`) content.
7. **Faculty review gate**: Status starts as `draft`; only an approved subject SME moves `CurriculumLink.status` to `reviewed`.

## 3. Sustainable Authoring Workflow

- **Use AI (`learning/assistant.py` draft generator) ONLY as an assistant**, never as auto-published truth — every AI-drafted question or summary must pass human faculty review before publication.
- **CSV Bulk Import (`MBBS-051`)**: Faculty prefer authoring 20 MCQs in a spreadsheet over clicking 20 web forms. Providing a dry-run-validated CSV importer multiplies content velocity 5×.
- **Open Educational Resources (OER) First**: Prioritize CC BY 4.0 / Public Domain sources (OpenStax A&P 2e, BodyParts3D, HuBMAP HRA-KG, CDC PHIL where eligible, institutional de-identified slides). Flag non-commercial/ShareAlike sources (e.g., Radiopaedia, Z-Anatomy) for legal review before ANY reuse.
- **Starter-Pack Rollout Order**:
  1. Wave 1 (**Pilot**): `AN` (Planes + Thorax + `RD` 6 plane/CXR links)
  2. Wave 2 (**Phase I**): Remaining `AN` Core + `PY` + `BI`
  3. Wave 3 (**Phase II**): `PA` + `PH` + `MI`
  4. Wave 4 (**Phase III High-Yield**): `IM` (by organ system), `PE`, `SU`, `OG`, `CM`, `CT`, `OR`, `OP`, `DR`
  5. Wave 5 (**Compact / Specialized**): `FM`, `PS`, `EN`, `AS`, `PM`, `RD`, `RT`, `DE` + AETCOM 15-case pack.
