# MEDVED
## Interactive medical and healthcare education

MEDVED will give students in medicine, nursing and allied health sciences a place to study, practise and check their understanding in a standard browser. Faculty will be able to see where a class is struggling and adjust the next lesson.

### The problem

A student who misses a lab may have a textbook illustration but no way to explore the topic or get feedback before the next session. Faculty may see a final score without knowing which concept caused difficulty. The design prioritises institutions in India where lab time, bandwidth and access to specialised hardware can be limited.

### The pilot

Start with one faculty member, one cohort and one anatomy unit on anatomical planes. Each question will test a named learning objective. A student can revisit the lesson after a mistake, try again and see what changed. The same unit can later support 3D exploration and a case exercise.

- Student | Open an enrolled course, read a short lesson, take a quiz and review feedback for each answer.
- Faculty | Publish reviewed material, set questions and explanations, and use results by objective to choose a topic to reteach.
- Administrator | Create accounts, assign instructors and manage enrolment. Keep course access separate across cohorts.

### How we will judge the pilot

Ask five students to complete the lesson without help. Aim for at least four successful completions. Ask the instructor to identify the most frequently missed objective and verify the result against the recorded attempts. These are proposed usability targets. Learning gains would need a separate evaluation.

# What to build first
## One Django project with room to grow

Django will manage accounts, course access, content and scoring. Start with server-rendered pages for students and Django admin for staff. This keeps the first lesson usable on a slow connection and lets the team test the teaching workflow before building a separate frontend.

### Core data and access

- Courses | An instructor owns a course. Enrolment connects a student to that course. Each lesson belongs to a course and has a publication state.
- Assessments | Each lesson has questions with choices, a correct answer, an objective and an explanation. Django grades submissions on the server.
- Progress | Save each attempt with its time, score and answer details. Preserve the original result when questions change. Show students their own history and faculty only their assigned courses.

### Technology choices

- First release | Python and Django, HTML templates, CSS and SQLite for local development. Use PostgreSQL for a shared pilot and test migrations and backups before rollout.
- Interactive lessons | Load Three.js only when a learner opens a model. Add React, Vite and Django REST Framework if the viewer or simulation needs a separate client.
- AI tutor | Retrieve passages from faculty-approved course resources with PostgreSQL and pgvector. Evaluate a locally hosted model through Ollama and show the sources used in each answer.
- Offline study | Let students save selected lessons with a service worker. Keep grades out of shared caches. Add progress synchronisation after testing retries, conflicts and sign-out.

### First demonstration

An instructor publishes a lesson. An enrolled student submits a quiz twice and can compare both results. A second student cannot open those results. The instructor can see which objective was missed on the first attempt.

# Delivery plan
## Proposed twelve-week pilot

This estimate assumes one developer, a faculty reviewer available each week and a licensed anatomy model ready by week five. Review the scope after the first demonstration. The schedule covers a pilot with one unit.

### Milestones and acceptance checks

- Weeks 1-2 | Set up Django, accounts, courses, enrolment and publication controls. Test that unenrolled users cannot open lessons and that drafts stay private.
- Weeks 3-4 | Deliver the first graded lesson, repeat attempts and a faculty report. Check scores against a hand-marked submission and test role boundaries.
- Weeks 5-6 | Add one labelled 3D model with rotation, zoom and selectable structures. Provide a text and image alternative and test on a low-end phone.
- Weeks 7-8 | Build a fictional case with two decision points. Record choices and show faculty-reviewed feedback for each branch. Test every path.
- Weeks 9-10 | Trial the tutor on the pilot unit. Check responses against a faculty question set. When sources are insufficient, the tutor should say so and point to the instructor.
- Weeks 11-12 | Test offline lesson access, keyboard navigation and slow connections. Run the student and faculty trials, fix blockers and document deployment and recovery.

### Risks, costs and boundaries

- Teaching quality | Faculty approve the content, case branches and answer keys. Use fictional examples and exclude personal medical records. The tutor is for coursework and must decline patient-specific advice.
- Resources | Budget for hosting, backups, asset licences, faculty review and model inference. If hardware or licences are delayed, keep the text lesson and assessment available while deferring the affected feature.
- Expansion | After the pilot, consider structured responses, AI-drafted practice questions with faculty review, more disciplines and offline progress sync. Add these only after the core workflow has been evaluated.
