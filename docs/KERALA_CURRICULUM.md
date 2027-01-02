# Kerala curriculum and anatomy review

Open [the curriculum map](http://localhost:8000/library/kerala/) from the Study library. The [curriculum catalogue](../learning/curriculum.py) supplies the [map view](../learning/kerala.py). This is an independent study aid for selected Kerala University of Health Sciences (KUHS) schemes. No KUHS endorsement or equivalence is implied. Colleges should confirm scheme applicability for each admission batch, including amendments and national changes.

## Source register

| Programme | Edition and source | Scope of the map |
| --- | --- | --- |
| [Nursing](https://kuhs.ac.in/index.php/en/academics/courses-offered/nursing) | [006, 2021–22 onwards](https://kuhs.ac.in/pdf/nursing/2021%20Syllabus%20BSc%20Nursing.pdf), pp. 8–13 and 18–21. See also [amendments](https://kuhs.ac.in/pdf/nursing/Amendments%20in%202021%20Syllabus%20Regulations%20BSc%20Nursing.pdf) | Eight semesters. Main subjects, internship rotations, ANAT 105 unit sequence and hours. The amendment covers external teaching hours and internal assessment. No grading rules are implemented. |
| [MBBS](https://kuhs.ac.in/index.php/en/academics/courses-offered/medicine) | [001, 2023 regulations](https://kuhs.ac.in/pdf/medicine/MBBS-Course-Regulations_2023-Applicable%20for%20all%20students%20admitted%20to%20MBBS%20course%20from%20the%20admission%20year%202019..pdf), pp. 5–6 | Professional I, II, III part I and III part II, then rotating internship. No current-batch NMC competency codes inferred. |
| [Physiotherapy](https://kuhs.ac.in/index.php/en/academics/courses-offered/allied-health-sciences) | [011, 2024–25 syllabus](https://kuhs.ac.in/images/Syllabus/AHS/bpt%201%201.pdf), tables I–IV, pp. 99–102 and §4.2 | Four years with a separate six-month internship. |
| [Laboratory technology](https://kuhs.ac.in/index.php/en/academics/courses-offered/allied-health-sciences) | [012, 2024–25 syllabus](https://kuhs.ac.in/images/Syllabus/AHS/BSc%20MLT%20Syllabus%2024-25%20academic%20yr%20onwards%201%201.pdf), pp. 4–5 | Four years, final project and external training. |

Subject labels are shortened. The map omits some subsidiary subjects, electives, logbook requirements, assessment rules and timetables. It is deliberately independent of course ownership and automatic enrolment. Topic matches come from the existing lesson and simulation access queries. An instructor's topic tag is a discovery hint. It does not certify curriculum alignment. A term with no matching content still shows its subjects and a suggested task.

## Nursing delivery plan

| Semester | Current MEDVED connection | Next content to commission |
| --- | --- | --- |
| 1 | Plane diagram, heart, skull, hand and airway lessons when accessible. Each ANAT 105 unit has a guided study sample and three explained questions. | Review the samples with faculty. Review the new uterus study, add adjacent structures and develop tissue diagrams and practical checks. |
| 2 | Airway and rib cage for assessment. Digestive views for nutrition. | Faculty-authored assessment checklist and nutrition worksheet. |
| 3 | Cardiac and airway scenarios, subject to access. | Review case decisions and add infection prevention exercises. |
| 4 | Brain and eye revision. | Ageing, ethics and palliative care cases. |
| 5 | Teaching activity only. | Paediatric references, mental health communication and community datasets. |
| 6 | Bone orientation only. | Female pelvic relationships, midwifery teaching and simulation debrief. |
| 7 | Research activity only. | Research worksheet, reviewed maternity cases and community project. |
| 8 | Case revision only. | Supervisor-managed placement log spanning the five rotations. |

Start with Semester 1, Unit II. Ask a learner to trace the trachea, locate both main bronchi, explain the difference in direction, then revisit the model after feedback. Faculty should be able to inspect first attempts separately from retakes. A model click never awards completion or clinical credit.

## Anatomy repositories reviewed

Links pin the inspected revisions. Claims about other viewers describe their documentation. Only the two uterus files below were inspected as new 3D assets. Review teaching text, geometry, provenance and licensing independently before redistribution.

| Candidate | Best use | Limits and recommendation |
| --- | --- | --- |
| [HuBMAP HRA-KG](https://github.com/hubmapconsortium/hra-kg/tree/7950003fff8a837f252551eb777055cfd8186e6d/digital-objects/ref-organ) and [reference library](https://humanatlas.io/3d-reference-library) | First choice for missing organs. Versioned GLB files, ontology crosswalks and named reviewers. Uterus, ovaries and placenta have separate folders. | Check object metadata individually. Organ geometry needs a teaching explanation. Separate organs may use different coordinate frames. |
| [CognitionLabSNUC/open-anatomy-atlas](https://github.com/CognitionLabSNUC/open-anatomy-atlas/tree/b2488616c5d7b8cb5b03bb9ee86eda911e3b6232) | Study section planes, layer controls and definitions. Excellent reference for the existing planes lesson. | Viewer code is MIT. Data is separate and downloaded at runtime. Keep MEDVED's local assets and offline fallback. |
| [glin23/brain-atlas](https://github.com/glin23/brain-atlas/tree/65502a79276952290c47f73524c8d548eb1ea6b4) | Guided teaching through everyday scenes, 252 MRI-derived structures per README. Good fit for ANAT 105 Unit X. | Single volunteer. Separate SPL-PNL attribution and modifications. Review explanations with faculty. |
| [Z-Anatomy](https://github.com/Z-Anatomy/Models-of-human-anatomy/tree/eac6a02a7f638e651e3032cd87205a0341b5ec04) | Detailed layers and definitions. Consider terminology and inspection patterns. | Its [licence pointer](https://github.com/Z-Anatomy/Models-of-human-anatomy/blob/eac6a02a7f638e651e3032cd87205a0341b5ec04/License.txt) refers to external terms. Check each model and text source for ShareAlike or non-commercial restrictions. Avoid bulk import. |
| [MervinR07/open-anatomy-3d](https://github.com/MervinR07/open-anatomy-3d/blob/c050aa7b1bc56ceed668199b01ea017341928d7b/ATTRIBUTION.md) | Small web-ready body overviews and joint hotspots. | The female composite fits transformed male geometry alongside selected HRA organs. Its merged structures lose detail compared with MEDVED's existing part selection. Prefer primary HRA organs. |
| [SirwanAfifi/anatomy-atlas](https://github.com/SirwanAfifi/anatomy-atlas/tree/1c4185438dec1e6a396c325c6e07655d05a79c0a) | BPT muscle selection, tendon details and movement connections. | README identifies CC BY-SA model adaptations. Check code and media separately before any reuse. |
| [siibra-explorer](https://github.com/FZJ-INM1-BDA/siibra-explorer/tree/a1b93e091f2457ff8d683dab27001b89332e29f9) | Advanced brain slices, regions and multiscale exploration. | Research viewer with separate datasets. Start with an external reading link for advanced users. |

## First organ candidate

Use [HuBMAP v1.1 raw files](https://github.com/hubmapconsortium/hra-kg/tree/7950003fff8a837f252551eb777055cfd8186e6d/digital-objects/ref-organ/uterus-female/v1.1/raw) for a prototype. Kristen Browne and Heidi Schlehlein, 2022, [3D Reference Organ for Uterus v1.1](https://doi.org/10.48539/HBM228.JBNJ.299), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain source credit, licence and modification notes.

- VH_F_Uterus.glb is 909,772 bytes, glTF 2.0, with 10 meshes and 11 named nodes. Its SHA-256 matches the manifest, a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95.
- The crosswalk contains ten rows. The cornua node has no direct row. Check mappings explicitly and never invent missing IDs. Start with the body, fundus and cervix.
- [v1.2](https://github.com/hubmapconsortium/hra-kg/tree/7950003fff8a837f252551eb777055cfd8186e6d/digital-objects/ref-organ/uterus-female/v1.2/raw) is 980,408 bytes and has 11 meshes. Its file hash also matches. Its metadata citation says v1.1 despite the v1.2 folder. Resolve that discrepancy before choosing it.
- The Unit IX prototype now serves the verified v1.1 geometry and crosswalk locally. The newer model stays outside the application.

For every selected structure, pair the name with a short explanation of position and function, a nearby landmark, an action in the viewer, a self-check with feedback, a source and faculty review status. Preserve the original [BodyParts3D credits](../learning/static/learning/models/ATTRIBUTION.md).

## Running the pilot

Apply migrations, including [0008](../learning/migrations/0008_curriculum_pilot.py), before running the app. The optional sample importer is designed for the local demo database. Run it after the other demo commands.

```sh
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_kerala --dry-run
.venv/bin/python manage.py seed_kerala
```

The importer reuses the inactive sample author's nursing course when available. On an empty database it creates a dedicated practice course. The importer adds missing lessons to an existing airway pilot. All ten units have public practice lessons, each with three questions and feedback. Only enrolled students can save attempts. The map shows their completed lessons and opens the first unfinished unit by default. Reruns preserve later edits and review decisions. A conflicting active instructor or ambiguous course causes the command to stop without changing the database.

1. In Profile & security, choose a study period. The dashboard links to the saved period. Clearing the preference preserves enrolments and results.
2. On the Nursing Semester 1 page, open the Unit II airway sample. Use the links to compare the main bronchi. Join the course to save scored attempts. Review the first attempt and the retake in the lesson report. Teaching sources include [StatPearls on the tracheobronchial tree](https://www.ncbi.nlm.nih.gov/books/NBK556044/) and [OpenStax on the respiratory system](https://openstax.org/books/anatomy-and-physiology/pages/22-1-organs-and-structures-of-the-respiratory-system).
3. In [Curriculum coverage](http://localhost:8000/dashboard/faculty/curriculum/), approved faculty can create draft links to their own course materials. Administrators can work across courses. Review checks alignment only. Retiring the link removes it from that study period and preserves the source material and results. Publication and access are still controlled by the course. The period keys include the programme and edition. ANAT 105 uses numbered units. The other subjects support subject-level links until their detailed unit sequences are reviewed.
4. The [Unit IX study](http://localhost:8000/library/kerala/anatomy/uterus/) loads the original GLB only on its dedicated page. Students see three regional labels, an interactive view and a reading link. Approved faculty and administrators see additional draft explanations and checks. These remain in [the organ study registry](../learning/organs.py) pending editorial review. Changing a course link does not publish these notes. New organ candidates added to the registry are gated by `AssetAttribution.is_publication_eligible` on both direct requests (`/library/kerala/anatomy/<slug>/`) and switcher navigation; unverified or pending candidate assets remain outside Git, `/static/`, and service-worker caches. Teaching sources include [uterine anatomy](https://www.ncbi.nlm.nih.gov/books/NBK470297/) and [uterine physiology](https://www.ncbi.nlm.nih.gov/books/NBK557575/).
5. Rebuild the browser entry points together with `npm run build`. Validate local GLBs and crosswalks offline with `.venv/bin/python manage.py validate_organ_asset --organ-slug uterus`, inspect the standalone preview with `python3 tests/preview/organ_preview.py`, and run `.venv/bin/python manage.py test` plus `npm test` for profile, permissions, scoring, idempotency, attribution gating, and model crosswalk checks.

The [ten study guides](../learning/anatomy.py) are samples pending faculty review. Each targets a small part of its unit. The 60 hours shown on the map describe the syllabus allocation. The samples do not cover all of that material or confer course credit.
