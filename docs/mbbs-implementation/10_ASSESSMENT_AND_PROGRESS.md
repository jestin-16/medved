# 10 — Assessment, Verification & Progress System

## 1. Strict 6-State Competency Progress Model (Non-Negotiable)

| State | Meaning | Written By | Can Digital Activity Set It? |
|---:|---|---|---|
| **1. Viewed** | Learner opened lesson/resource/3D view | `LessonProgress` (auto) | Yes |
| **2. Lesson Completed** | Learner finished lesson (and quiz gate if required!) | `LessonProgress.completed` | Yes |
| **3. Knowledge Assessed** | Scored MCQ / SAQ / image spotter / formative quiz | `Attempt` (immutable JSON snapshot) | Yes |
| **4. Skill Demonstrated Digitally** | Completed branching simulation / OSPE walkthrough / calculation | `SimulationAttempt` / `RubricSubmission` | Yes |
| **5. Skill Observed by Faculty** | Faculty directly observed learner in lab/clinic/manikin | `CompetencySignOff` (`observed`) | **NO — Faculty Only** |
| **6. Competency Formally Certified** | Required count met & dept faculty certified | `CompetencySignOff` (`certified`) | **NO — Faculty Only** |

> **Hard Invariant**: Submitting a quiz, completing a simulation, clicking a 3D mesh, or logging an offline lesson **MUST NEVER** grant clinical certification, logbook sign-off, or institutional/university credit.

## 2. Supported Assessment Formats (Existing + Proposed)

| Format | Current Support | Target Extension | Primary Use |
|---|---|---|---|
| **MCQ (3-option)** | **Existing** (`Question.TYPE_MCQ`) | Keep 100% compatible | Existing 44 questions & Nursing pilot |
| **MCQ (4/5-option + vignette)** | Missing | Add nullable `option_d`, `option_e`, expand `correct` | Standard MBBS / NExT-style exams |
| **Structured Short Answer (SAQ)** | **Existing** (`TYPE_STRUCTURED`, keyword rubric) | Add optional faculty override / multi-part rubric | `KH` ("Discuss/Explain") competencies |
| **Image-Based & Hotspot Spotter** | Missing | `Question.image` + `hotspot_json` + `spotter.js` | `AN`, `PA`, `MI`, `DR`, `RD`, `OP`, `EN`, `DE` |
| **3D Structure Identification** | Partial (`practice`, 5 whole models) | Part-level raycast quiz (`atlas.js`) | `AN` (308 High-3D rows), `OR`, `OP` |
| **Case-Based / Branching Sim** | **Existing** (`scoring.py` DAG DP) | Add tabbed patient chart + Competency M2M | 955 High-sim clinical competencies |
| **OSCE / OSPE Station Prep** | Missing | Timed checklist + self-score + debrief | Practical prep (793 `skill assessment`, 84 `OSCE`, 41 `OSPE`) |
| **Prescription / Report / Reflection Rubric** | Missing | `RubricCriterion` + `RubricSubmission` (**faculty-graded**) | `PH3.1–3.5`, `FM14.1`, `AETCOM` (84 rows) |
| **Formative vs Summative** | Formative/practice | Clearly label all MEDVED scores as *formative / educational* unless formally administered by institution | Regulatory clarity |

## 3. Revision, Spaced Repetition & Analytics

- **Weak-area loop**: Extend `student_recommendations()` (`learning/assistant.py`) from latest `Attempt` snapshots to drive a lightweight **Leitner 5-box revision queue** (`RevisionCardState`).
- **First-attempt vs retake integrity**: Preserve `first_attempt_stats()` (`learning/services/analytics.py`) — never inflate cohort mastery with retake scores!
- **Active vs former cohorts**: Keep former students separated cleanly in all competency/subject/department roll-ups.
- **Snapshot immutability**: Editing or deleting a `Question`, `Simulation`, or `RubricCriterion` never mutates historical `Attempt.answers` or `SimulationAttempt.history`.

## 4. Digital Logbook Verification Flow (54 Col H + 18 `P`-No-Col-H + 84 AETCOM)

1. **Student** submits `LogbookEntry` (competency, date, setting `skills_lab`/`opd`/`ward`/`ot`/`field`/`manikin`, role `observed`/`assisted`/`performed_supervised`, brief non-PHI reflection).
2. **System** displays progress ratio against verified `cert_required_count` (e.g., `2 / 5 ECGs`, `4 / 10 Normal Deliveries`) — marked *Pending Faculty Verification* until signed.
3. **Approved Department Faculty** reviews in `/dashboard/faculty/logbook/` → marks `Observed`, `Certified`, `Remediation needed`, or `Rejected` with mandatory comment.
4. **System** appends immutable `CompetencySignOff` record (never overwrites prior decisions) and offers printable countersignature PDF/summary for physical institutional records.
5. **Ambiguous counts**: All **18 `P`-without-Col-H** rows and **4 `SH`-with-Col-H** rows (`AN25.1`, `PY5.12`, `BI11.20`, `BI11.21`) + `PE1.7` (`Core=N`, cert=3) display *"Count pending institutional verification"* until MEU confirms.
