# Prompt 06 — Stages 9 & 10: Assessment Extensions, Progress Service & Revision Queue (`MBBS-041`–`MBBS-048`)

> Future implementation only. For planning requests, review and stop before edits. Use one named task from [the backlog](../IMPLEMENTATION_TASKS.csv). Verify dependencies against [recorded evidence](../batches/STATE.json) and current code. Preserve local work and use isolated tests. Follow [the delivery plan](../DELIVERY_PLAN.md) for access, editions and recovery. Record changes, tests, skipped checks and outstanding decisions against that task. Stop before the next task, deployment or publication.

## Objective
Extend MEDVED's assessment engine for 4/5-option MCQs, image/hotspot questions, competency M2M tagging, faculty-graded rubrics (`PH3.1–3.5`, `FM14.1`, `AETCOM`), OSCE/OSPE practice, the 6-state `CompetencyProgress` service, and a lightweight Leitner spaced-repetition queue.

## Required Context Files
- `docs/mbbs-implementation/06_DATABASE_DESIGN.md`
- `docs/mbbs-implementation/10_ASSESSMENT_AND_PROGRESS.md`

## Existing Code to Inspect
- `learning/models.py` (`Question`, `Attempt`, `LessonProgress`), `learning/forms.py` (`QuestionForm`), `learning/views/assessments.py`, `learning/assistant.py` (`student_recommendations`)

## Exact Requirements
1. Additive migration extending `Question` (`option_d`, `option_e`, `correct` A–E, `image` validated via `resources.py`, `hotspot_json`, `rubric_json`, M2M `Competency`). Keep all existing 3-option MCQs & `Attempt.answers` snapshots 100% compatible!
2. Add `PracticeSet` / dynamic quiz builder (filter by Subject, Topic, Competency, `Core=Y`).
3. Add `RubricCriterion` & `RubricSubmission` — **strictly faculty-graded** (never auto-certify prescriptions or clinical reports!).
4. Add OSCE/OSPE timed self-practice station view.
5. Build `learning/services/competency_progress.py` separating all 6 states (*Viewed, Lesson Done, Assessed, Sim Done, Observed, Certified*). Assert in tests that digital events never create `Observed` or `Certified`.
6. Add `RevisionCardState` (Leitner boxes 1–5) & simple personal study-plan builder.

## Acceptance Criteria
- Historical `Attempt.answers` unchanged after editing/deleting questions.
- Zero auto-certification paths.
- All existing questions & all baseline tests pass.
