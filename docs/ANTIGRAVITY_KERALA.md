# Antigravity prompt for MEDVED

Work in the existing MEDVED Django and Three.js project. Build the next increment on the Kerala curriculum map already available at /library/kerala/. Start by reading docs/KERALA_CURRICULUM.md, learning/kerala.py, learning/test_kerala.py, learning/services/access.py, the current views package, frontend/atlas.js, frontend/viewer.js and the existing attribution file. Inspect the working tree first. Preserve all uncommitted stabilization and curriculum work. Run baseline tests and back up SQLite before migrations. Keep changes local.

## Deliver a working Nursing pilot

1. Retain the current four programme structures, their scheme editions, all 22 study periods and existing links. Keep semesters for Nursing, professional phases for MBBS and years for BPT and MLT. Verify syllabus references and amendments from the KUHS links in the review. Restrict this implementation to the named editions. Make the scheme selectable when more than one is supported.
2. Add an optional programme, scheme and study period preference on the student profile. Link the dashboard to the chosen period. Allow changes without losing work. Keep the unconfigured experience and guest map available. Never use preferences to grant enrolment, faculty access or grades.
3. Use stable identifiers for programme, scheme, period, subject and unit. Preserve the full ANAT 105 order and its 60 theory hours. Add explicit links between a curriculum unit and existing lessons, resources and simulations. Reuse content across programmes. Distinguish suggested topic matches from instructor-reviewed links. Do not create duplicate student attempts or courses. Restrict link editing to approved owners and administrators and honour all publication, archival and membership rules.
4. Add an idempotent dry-run capable import for this pilot with additive migrations only where needed. Give instructors a coverage view showing missing, draft and reviewed links. Keep clinical placement sign-off outside academic progress. Do not convert the university contact hours into automatic grades or time requirements.
5. Build one complete example in Nursing Semester 1, ANAT 105 Unit II. Provide a short original airway lesson, a guided trachea and main bronchi exploration, three self-check questions with explanations and a retry. Use the existing quiz and reporting flow for enrolled students. Show a text and image fallback. Record a source and faculty review status. Use existing controlled sample data or drafts for demonstrations, leaving real faculty content unchanged.

## Add a separate advanced anatomy prototype

Use the exact HuBMAP uterus v1.1 revision, file path, SHA-256 digest, crosswalk and attribution recorded in docs/KERALA_CURRICULUM.md. Verify them before import. Build a small, optional organ view for ANAT 105 Unit IX with a faculty preview. Keep it separate from the adult male body. It is an isolated organ reference and cannot represent pregnancy or pelvic relationships.

- Use the existing Three.js stack, lazy local loading, orbit, zoom, selection, isolation, reset and keyboard-accessible structure list. Do not load the GLB on the home or library page.
- Preserve UBERON and FMA namespaces. Validate selectable nodes against the crosswalk, flag unmatched nodes and omit unsupported labels. Test the body, fundus and cervix individually.
- For each of those structures, provide original plain-language guidance on position, purpose, one nearby landmark, a viewer action and a self-check. Cite a reliable teaching reference separately from the geometry. Keep new explanations in draft pending faculty review.
- Include the creators, DOI, original repository revision, CC BY 4.0 link and modifications in credits. Keep all existing BodyParts3D attributions intact. Do not import unrelated repositories or unreviewed definitions.

## Verify and report

Run the full Django suite, system checks, migration drift checks and frontend build. Verify the importer twice in a temporary database. Test role boundaries, scheme changes, retired links, mobile widths, keyboard navigation, model selection, missing assets and the WebGL fallback. Confirm old atlas URLs, bookmarks, lesson results and archived attempts still work. Inspect the student and faculty flows in a browser.

Implement and verify the work. Finish with changed files, migrations, test results, screenshots, open review items and the next unit to author. Do not commit or push.
