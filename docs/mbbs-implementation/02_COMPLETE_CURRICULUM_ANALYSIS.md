# 02 — Complete 2018 MBBS Curriculum Analysis

> **Source**: *Competency Based Undergraduate Curriculum for the Indian Medical Graduate*, **2018**, MCI / Board of Governors, Volumes I–III (extracted notes `pages-001-020.md` through `pages-681-690.md`, 690 PDF pages).

## 1. Explicit Curriculum Framework vs Missing Policy Elements

### A. Explicitly Present in the 2018 PDF
- **5 Indian Medical Graduate (IMG) Roles** (GMR 2018 Clauses 2.3 & 3, PDF pp. 18–21):
  1. **Clinician** (`3.1.1`–`3.1.15`)
  2. **Leader & member of the health care team and system** (`3.2.1`–`3.2.6`)
  3. **Communicator** (`3.3.1`–`3.3.4`)
  4. **Lifelong learner** (`3.4.1`–`3.4.5`)
  5. **Professional** (`3.5.1`–`3.5.5`)
- **4 Domains** (PDF p. 40): `K` (Knowledge), `S` (Skill), `A` (Attitude), `C` (Communication).
- **Miller's Pyramid Levels** (PDF pp. 28, 30, 40): `K` (Knows), `KH` (Knows how), `S` (Shows — note p. 28 callout writes `S - Skill`), `SH` (Shows how), `P` (Performs — verbatim quirk on pp. 30 & 40: *"When done independently under supervision a pre-specified number of times"*).
- **Core vs Non-Core** (PDF p. 39): `Y` = must know / necessary to complete subject; `N` = optional / desirable to know.
- **Integration Model** (PDF pp. 36–37, adapted from Harden *Med Edu* 2000; 34: 551):
  - **Temporal Coordination (alignment)** — primary method across timetable.
  - **Sharing & Correlation** — capped at **"not to exceed 20% of the total curriculum"**; case-based discussion preferred.
  - **Nesting** — introducing correlates from other subjects inside subject-based teaching.
  - **Assessment remains subject-based** with phase-appropriate correlates.
- **Named Programme Features (mentioned without hours/schedules)**: `Foundation Course` (p. 13), `early clinical exposure` (p. 13), `electives` (p. 13), `longitudinal care` (p. 13), `AETCOM` (pp. 4, 13, and 84 competency rows), `self directed learning` (p. 13), `skills labs` / simulated environments (p. 13), `log book` (pp. 22, 39, assessment column).
- **195 Contributing Subject Experts** listed at end of volumes (Vol I pp. 258–263, Vol II pp. 505–510, Vol III pp. 685–690).

### B. NOT Present in the 2018 PDF (Must NOT Be Invented)
- Phase durations, academic calendars, total teaching hours, lecture/SGD/practical hour splits.
- Clinical posting weeks and rotation schedules.
- University examination paper blueprints, marks distributions, internal assessment weights, pass percentages.
- **Table 11** (*Certifiable procedural skills* master list).
- **AETCOM module booklet** (learning sessions, cases, assessments).
- **\"Document on integration\"**.
- **Internship** competencies & rotation rules.

> **Edition Warning**: Newer NMC CBME regulations (2023/2024) and KUHS 2023 Regulations (`001`, already summarised in `learning/curriculum.py`) differ in phase durations, Family Adoption Programme, electives, and assessment rules. Treat 2018 CBME strictly as its own immutable edition (`cbme-2018`).

## 2. Complete Volume & Subject Matrix (All 23 Subjects)

| Vol | Code | Subject | Core pp. | Integ pp. | Topics | Core Rows | Y / N / Oth | Col H Cert | `P` No Col H | AETCOM | Integ In | Integ Out |
|---|---|---|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| Vol I | `AN` | Human Anatomy | 43–83 | 83–92 | 82 | 409 | 299 / 110 / 0 | 2 | 0 | 1 | 85 | 247 |
| Vol I | `PY` | Physiology | 94–106 | 106–120 | 11 | 137 | 130 / 7 / 0 | 4 | 0 | 0 | 149 | 67 |
| Vol I | `BI` | Biochemistry | 122–131 | 131–138 | 11 | 89 | 88 / 1 / 0 | 5 | 6 | 0 | 82 | 102 |
| Vol I | `PH` | Pharmacology | 140–148 | 148–163 | 5 | 85 | 80 / 5 / 0 | 4 | 0 | 0 | 148 | 58 |
| Vol I | `PA` | Pathology | 165–184 | 184–208 | 36 | 181 | 145 / 36 / 0 | 3 | 0 | 0 | 243 | 188 |
| Vol I | `MI` | Microbiology | 210–216 | 216–232 | 8 | 54 | 54 / 0 / 0 | 4 | 0 | 1 | 162 | 71 |
| Vol I | `FM` | Forensic Medicine & Toxicology | 234–254 | 254–257 | 14 | 162 | 147 / 14 / 1 | 0 | 1 | 38 | 24 | 108 |
| Vol II | `CM` | Community Medicine | 306–316 | 316–324 | 20 | 107 | 107 / 0 / 0 | 0 | 0 | 2 | 80 | 82 |
| Vol II | `IM` | General Medicine | 326–372 | 372–408 | 26 | 506 | 460 / 45 / 1 | 5 | 5 | 14 | 373 | 384 |
| Vol II | `CT` | Respiratory Medicine | 410–414 | 414–416 | 2 | 47 | 46 / 1 / 0 | 2 | 3 | 2 | 20 | 32 |
| Vol II | `PE` | Pediatrics | 418–457 | 457–469 | 35 | 406 | 335 / 69 / 2 | 23 | 2 | 11 | 106 | 253 |
| Vol II | `PS` | Psychiatry | 471–481 | 481–486 | 19 | 117 | 117 / 0 / 0 | 0 | 0 | 2 | 45 | 52 |
| Vol II | `DR` | Dermatology, Venereology & Leprosy | 488–495 | 496–497 | 18 | 73 | 73 / 0 / 0 | 0 | 0 | 0 | 12 | 84 |
| Vol II | `PM` | Physical Medicine & Rehabilitation | 499–503 | 503–504 | 9 | 43 | 42 / 1 / 0 | 0 | 0 | 0 | 4 | 56 |
| Vol III | `SU` | General Surgery | 553–567 | 567–589 | 30 | 132 | 132 / 0 / 0 | 0 | 1 | 7 | 207 | 57 |
| Vol III | `OP` | Ophthalmology | 591–598 | 598–599 | 9 | 60 | 59 / 0 / 1 | 1 | 0 | 0 | 13 | 13 |
| Vol III | `EN` | Otorhinolaryngology (ENT) | 601–609 | 609–613 | 4 | 76 | 63 / 13 / 0 | 0 | 0 | 0 | 44 | 3 |
| Vol III | `OG` | Obstetrics & Gynaecology | 616–632 | 633–643 | 38 | 126 | 120 / 6 / 0 | 1 | 0 | 0 | 95 | 32 |
| Vol III | `OR` | Orthopaedics | 645–652 | 652–659 | 14 | 39 | 39 / 0 / 0 | 0 | 0 | 3 | 58 | 37 |
| Vol III | `AS` | Anaesthesiology | 661–666 | 667–669 | 10 | 46 | 40 / 6 / 0 | 0 | 0 | 2 | 17 | 42 |
| Vol III | `RD` | Radiodiagnosis | 671–672 | 672–676 | 1 | 13 | 13 / 0 / 0 | 0 | 0 | 0 | 32 | 2 |
| Vol III | `RT` | Radiotherapy | 678–679 | 680 | 5 | 16 | 15 / 1 / 0 | 0 | 0 | 1 | 1 | 18 |
| Vol III | `DE` | Dentistry | 682–684 | 684 | 5 | 23 | 13 / 10 / 0 | 0 | 0 | 0 | 1 | 13 |
| **ALL** | **23** | **Total** | **1–690** | — | **412** | **2,947** | **2,617 / 325 / 5** | **54** | **18** | **84** | **2,001** | **2,001** |

*(AETCOM exact sum verified programmatically from `analysis/core_competencies_full.json`: `AN`:1 + `AS`:2 + `CM`:2 + `CT`:2 + `FM`:38 + `IM`:14 + `MI`:1 + `OR`:3 + `PE`:11 + `PS`:2 + `RT`:1 + `SU`:7 = **84**.)*

## 3. Pedagogical & Assessment Profile Across 2,947 Core Rows

- **Domains (top)**: `K` = 1,911 (64.8%), `S` = 627 (21.3%), `K/S` = 246 (8.3%), `A/C` = 39, `C` = 25, `A` = 23, `K/S/A/C` = 21, `A and C` = 10, `S/C` = 9, `K/C` = 8, `C/A` = 6, `S/A/C` = 6.
- **Levels**: `KH` = 1,743 (59.1%), `SH` = 837 (28.4%), `K` = 193 (6.5%), `K/KH` = 82 (2.8%), `P` = 67 (2.3%), `KH/SH` = 8, `KH / SH` = 5, `S` = 4, `K/KH/ SH` = 3, plus 5 malformed (`KH/`, `K/KH/S H`, `SH/P`, `ENT`, `K/H`).
- **T-L Method Mentions (non-exclusive)**: `Lecture` (2,114), `Small group` (1,929), `DOAP` (709), `Clinic` (529), `Bedside`/`Bed side` (526), `Practical` (188), `Skills lab`/`Skill lab` (116), `Demonstration` (84), `Case` (16), `Video` (12), `Seminar` (7), `Visit` (5), `Role play` (4), `Simulation` (2), `ECE` (1), `Manikin` (1).
- **Assessment Method Mentions (non-exclusive)**: `Viva` (2,088), `Written` (2,070), `Skill(s) assessment` (793), `Log book`/`Logbook` (147), `Document` (79), `OSCE` (84), `Short note` (76), `OSPE` (41), `Practical` (18), `Observation` (10), `Case` (7).

## 4. Key Structural Insights for Product Design

1. **Knowledge-heavy core with practical peaks**: 64.8% are `K`-only, strongly suited to micro-lessons + retrieval quizzes + RAG tutoring.
2. **Highest certification load is Pediatrics (`PE`)**: **23 of 54** Col H certifiable rows (42.6%), mostly emergency airway, neonatal/infant care, anthropometry, and IV/NG/IO procedures.
3. **Largest clinical syllabus is General Medicine (`IM`)**: **506** core competencies + **373** inbound + **384** outbound integration rows — a massive hub!
4. **Anatomy (`AN`) is the spatial anchor**: 409 core competencies + **247** outbound integration links across 12 clinical/diagnostic subjects (`SU`: 72, `PY`: 41, `IM`: 33, `OG`: 29, `EN`: 17, `OR`: 14, `PE`: 13, `RD`: 12, etc.).
5. **Subject-level blueprints**: Every single subject has a dedicated 22-section design file under [subjects/](subjects/).
