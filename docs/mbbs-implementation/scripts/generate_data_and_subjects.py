#!/usr/bin/env python3
"""Generate SOURCE_INVENTORY.md, COMPETENCY_MAPPING.csv, ASSET_REQUIREMENTS.csv,
and all 23 subject implementation blueprints under docs/mbbs-implementation/subjects/.

Uses the verified extracted JSON datasets in docs/mbbs-implementation/analysis/.
Never modifies source files or MEDVED application code.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANALYSIS = ROOT / "analysis"
SUBJECTS_DIR = ROOT / "subjects"
SUBJECTS_DIR.mkdir(parents=True, exist_ok=True)

EDITION = "MCI/BoG CBME UG Curriculum 2018 (Vols I-III)"

# Traditional/approximate phase mapping for planning ONLY — explicitly marked as NOT in the 2018 PDF.
APPROX_PHASE = {
    "AN": "Phase I (approx. — NOT specified in PDF)",
    "PY": "Phase I (approx. — NOT specified in PDF)",
    "BI": "Phase I (approx. — NOT specified in PDF)",
    "PH": "Phase II (approx. — NOT specified in PDF)",
    "PA": "Phase II (approx. — NOT specified in PDF)",
    "MI": "Phase II (approx. — NOT specified in PDF)",
    "FM": "Phase II/III-Pt1 (approx. — NOT specified in PDF)",
    "CM": "Phase I–III-Pt1 longitudinal (approx. — NOT specified in PDF)",
    "IM": "Phase II–III-Pt2 (approx. — NOT specified in PDF)",
    "CT": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "PE": "Phase II–III-Pt2 (approx. — NOT specified in PDF)",
    "PS": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "DR": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "PM": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "SU": "Phase II–III-Pt2 (approx. — NOT specified in PDF)",
    "OP": "Phase III-Pt1 (approx. — NOT specified in PDF)",
    "EN": "Phase III-Pt1 (approx. — NOT specified in PDF)",
    "OG": "Phase II–III-Pt2 (approx. — NOT specified in PDF)",
    "OR": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "AS": "Phase III-Pt2 (approx. — NOT specified in PDF)",
    "RD": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
    "RT": "Phase III-Pt2 (approx. — NOT specified in PDF)",
    "DE": "Phase III-Pt1/2 (approx. — NOT specified in PDF)",
}

# Subject-specific metadata for tailored product design (no generic boilerplate)
SUBJECT_META = {
    "AN": {
        "order": 1,
        "slug": "human_anatomy",
        "priority": "P0/P1",
        "pilot_rank": "1 (Recommended MBBS First Pilot)",
        "digital_modalities": [
            "Interactive 3D regional & systemic viewer (extending `frontend/atlas.js` + `frontend/viewer.js`)",
            "Cross-section / anatomical plane slicer (`T8`, `T10`, `L1` transpyloric, midsagittal pelvis, brainstem & spinal cord TS)",
            "3D osteology orientation & side-determination quizzes (rotate & align bone/skull/pelvis)",
            "Interactive surface-marking overlay (`McBurney's point`, `Murphy's point`, pleural reflection, heart valves)",
            "Virtual histology slide viewer (low/high power annotations for `AN25.1`, `AN65.1`–`AN72`)",
            "Embryology developmental timeline animations (week 1–8 folding, pharyngeal arches, organogenesis)",
        ],
        "physical_boundaries": "Cadaveric dissection, hands-on bone palpation & holding, surface marking on live peers/volunteers, microscope focusing, and certified histology slide sign-off (`AN25.1`, `AN65.1`).",
        "existing_support": "Strongest MEDVED fit: 2,234 BodyParts3D meshes (`learning/static/learning/models/`), 16 curated `TOPICS`, `Anatomical planes` public sample lesson, HuBMAP `VH_F_Uterus.glb` prototype (`/library/kerala/anatomy/uterus/`), and 10 guided ANAT 105 Nursing pilot lessons (`learning/anatomy.py`) reusable for foundational orientation.",
        "missing_features": "Plane-slicing shader/controls in `frontend/viewer.js`, female full-pelvis/perineum 3D context, interactive surface-marking hotspots, virtual histology slide pan/zoom viewer, embryology animations, and MBBS competency-code-level mapping (`AN1.1`–`AN82.1`).",
        "content_weeks": "14–18 person-weeks (phased across regions; pilot region 2–3 weeks)",
        "dev_weeks": "6–8 person-weeks (plane slicer, hotspot quiz, histology viewer, osteology alignment mode)",
    },
    "PY": {
        "order": 2,
        "slug": "physiology",
        "priority": "P1",
        "pilot_rank": "2 (Strong Phase I companion)",
        "digital_modalities": [
            "Interactive physiological curve/graph simulators (cardiac cycle Wiggers diagram, pressure-volume loops, oxygen-Hb dissociation, spirometry volumes/capacities, action potentials, renal clearance)",
            "Parameter-manipulation sandboxes (preload/afterload, ventilation-perfusion, pH/CO2 shifts, hormone feedback loops)",
            "Animated ECG waveform explorer & rhythm-component labelling",
            "Pre-lab DOAP walkthroughs for haematology, spirometry, BP/pulse (`PY5.12`), cranial nerves & reflexes",
        ],
        "physical_boundaries": "Real BP/pulse recording across posture & exercise (`PY5.12` cert 1×3), clinical CNS/CVS/respiratory examination on peers/patients, spirometry, ECG lead placement, and haematology wet-lab pipetting/microscopy.",
        "existing_support": "Minimal direct physiology: only anatomical organ context (`heart`, `lungs`, `kidneys`, `brain`, `eye`, `pancreas`) and `Acute Chest Pain & Cardiac Triage` case stub.",
        "missing_features": "Interactive chart/graph widget engine (SVG/Canvas), physiological simulation parameters engine, audio heart/breath sound player, and virtual lab data-interpretation worksheets.",
        "content_weeks": "10–14 person-weeks",
        "dev_weeks": "4–6 person-weeks",
    },
    "BI": {
        "order": 3,
        "slug": "biochemistry",
        "priority": "P1/P2",
        "pilot_rank": "4 (High knowledge-check ROI)",
        "digital_modalities": [
            "Interactive metabolic pathway maps (glycolysis, TCA, ETC, urea cycle, heme, purine/pyrimidine, lipid/β-oxidation) with toggleable rate-limiting enzymes, cofactors & clinical defects",
            "Lab report interpretation drills (LFT, RFT, ABG, lipid profile, oral glucose tolerance, serum protein electrophoresis, CSF, urine dipstick)",
            "Molecular biology concept animations (replication, transcription, translation, PCR, ELISA, electrophoresis)",
            "Nutrition & biochemical clinical-vignette caselets (inborn errors, vitamin deficiencies, acid-base disorders)",
        ],
        "physical_boundaries": "Wet-lab spectrophotometry/colorimetry, pipetting, reagent prep, urine analysis & serum estimations (`BI11.8`, `BI11.20`, `BI11.21` plus 6 `P`-level rows without Col H counts requiring faculty check).",
        "existing_support": "No biochemistry interactive tools yet; Django `Lesson`, `Question` (MCQ + structured keyword grading), and `CourseResource` support text/quiz delivery immediately.",
        "missing_features": "Zoomable interactive pathway diagram component, structured lab-panel interpretation question type, reference-range lookup & unit converter, and automated lab-report generator.",
        "content_weeks": "8–12 person-weeks",
        "dev_weeks": "3–4 person-weeks",
    },
    "PH": {
        "order": 4,
        "slug": "pharmacology",
        "priority": "P1/P2",
        "pilot_rank": "5 (High assessment & case ROI)",
        "digital_modalities": [
            "Filterable drug classification & mechanism-of-action explorer (receptor target → organ effect → adverse effect → contraindication → key interaction)",
            "Guided prescription-writing & prescription-audit trainer (structured rubric, generic name/dose/route/duration checks — faculty-reviewed!)",
            "P-drug selection worksheets (`PH3.5`) & drug promotional-literature critical appraisal templates (`PH3.3`)",
            "Pharmacokinetics interactive curve viewer (t½, loading vs maintenance dose, steady state, clearance)",
            "Adverse drug reaction (ADR) recognition & pharmacovigilance reporting walkthroughs",
        ],
        "physical_boundaries": "Real patient prescribing & counselling, live ADR documentation/reporting, dosage calculation verification in ward settings, and faculty sign-off for `PH3.1` (5×), `PH3.2` (3×), `PH3.3` (3×), `PH3.5` (3×).",
        "existing_support": "Branching `Simulation` engine (`learning/services/simulations.py`) can host clinical drug-choice cases; `Question` supports MCQ/structured drills. **Safety rule**: MEDVED provides educational review only — zero personal dosing or prescribing advice.",
        "missing_features": "Structured drug-card data model/UI, rubric-graded prescription-audit form (faculty-reviewed, never auto-certifying), PK curve plotter, and drug-interaction exercise cards.",
        "content_weeks": "10–14 person-weeks (mandatory clinical pharmacologist review)",
        "dev_weeks": "4–5 person-weeks",
    },
    "PA": {
        "order": 5,
        "slug": "pathology",
        "priority": "P1/P2",
        "pilot_rank": "3 (Visual + case bridge to Phase II)",
        "digital_modalities": [
            "Virtual microscopy / annotated histopathology slide viewer (deep-zoom or tiled image viewer with toggleable marker pins, normal-vs-pathologic split view)",
            "Gross specimen photographic gallery with orientation & feature hotspots",
            "Lab panel & peripheral blood smear interpretation engine (`PA16.6`, `PA25.6`, `PA35.3` CSF meningitis etiology)",
            "Disease-progression visual timelines (e.g., inflammation → repair, atherosclerosis, neoplasia staging, glomerulopathies)",
            "Image-based MCQ & OSPE spotter drills",
        ],
        "physical_boundaries": "Preparing physical peripheral blood smears (`PA16.6`), operating optical microscopes, grossing/dissecting real specimens, blood-banking wet procedures (`PA22.*`), and faculty certification of `PA16.6`, `PA25.6`, `PA35.3`.",
        "existing_support": "No microscopy/image-spotter engine yet; `CourseResource` accepts `.png/.jpg/.webp` uploads and `Simulation` can model clinicopathological case workups.",
        "missing_features": "Image-based question type & hotspot-on-2D-image grader, virtual microscopy viewer (OpenSeadragon or tiled zoomable Canvas), gross-specimen comparison gallery, and blood-smear/LFT/CSF interactive cases.",
        "content_weeks": "14–18 person-weeks (licensed/CC histopathology & gross image sourcing critical)",
        "dev_weeks": "5–6 person-weeks",
    },
    "MI": {
        "order": 6,
        "slug": "microbiology",
        "priority": "P2",
        "pilot_rank": "6",
        "digital_modalities": [
            "Annotated Gram stain, ZN/AFB stain, stool microscopy & fungal/viral morphology image atlas",
            "Syndrome-based infectious disease workup cases (aligns directly with MI's heavy integration: 162 hosted rows!)",
            "Interactive pathogen → reservoir → vector → virulence → lab diagnosis → prevention matrix",
            "Infection control, hand-hygiene & PPE sequencing walkthrough (pre-lab prep for `MI8.7`)",
            "Antimicrobial stewardship & culture/AST interpretation exercises",
        ],
        "physical_boundaries": "Performing real Gram/ZN staining & stool microscopy (`MI1.2` cert 5×, `MI6.2` 3×, `MI6.3` 3×), physical hand hygiene & PPE donning/doffing (`MI8.7` 3× each), aseptic technique, and lab biosafety.",
        "existing_support": "MCQ/structured quizzes and `Simulation` engine support diagnostic reasoning; no microscopy or image-spotter tooling yet.",
        "missing_features": "Virtual microscopy / image-spotter module, PPE sequence interactive checklist, antimicrobial-sensitivity table interpretation widget, and syndrome-to-pathogen quick reference.",
        "content_weeks": "8–10 person-weeks",
        "dev_weeks": "2–3 person-weeks (reusing PA virtual microscopy & image-quiz components)",
    },
    "FM": {
        "order": 7,
        "slug": "forensic_medicine",
        "priority": "P3",
        "pilot_rank": "14",
        "digital_modalities": [
            "Medicolegal documentation & injury/post-mortem report template exercises (fictional educational cases only)",
            "Indian legal/statutory reference cards (note: flag 2018 IPC/CrPC/IEA references for current BNS/BNSS/BSA statutory verification!)",
            "Toxicology quick-reference matrix (toxidromes, antidotes, post-mortem findings, lab confirmation)",
            "Ethics & AETCOM case-discussion scenarios (organ donation, PC&PNDT, consent, confidentiality, professional misconduct)",
        ],
        "physical_boundaries": "Autopsy observation & medicolegal post-mortem conduct, age-estimation radiology/dental exam, real injury examination & certificate signing (`FM14.1` `SH/P` — missing Col H count), court testimony.",
        "existing_support": "Text lessons, structured Qs, and branching ethics scenarios (`Simulation`) fit well.",
        "missing_features": "Structured medicolegal certificate/report drafting form, legal-edition notice banner (2018 PDF laws vs current statutes), and toxidrome matching drill.",
        "content_weeks": "6–8 person-weeks (mandatory forensic/legal faculty review)",
        "dev_weeks": "1–2 person-weeks",
    },
    "CM": {
        "order": 8,
        "slug": "community_medicine",
        "priority": "P2",
        "pilot_rank": "7",
        "digital_modalities": [
            "Interactive epidemiology & biostatistics calculators (sensitivity/specificity/PPV/NPV, OR/RR, incidence/prevalence, chi-square, sample-size concepts) using fictional datasets",
            "National Health Programme tracker & policy cards (flag 2018 editions as needing current MoHFW verification!)",
            "Family-study, outbreak-investigation & immunization-schedule branching scenarios",
            "Nutrition assessment & anthropometry/BMI plotting exercises",
            "Research methodology & literature appraisal checklists",
        ],
        "physical_boundaries": "Field visits, Family Adoption Programme / community surveys, PHC/CHC/SC postings, water/sanitation inspection, live health-education sessions, vaccination cold-chain audits, and counselling.",
        "existing_support": "Lessons, structured Qs, RAG assistant (with policy-version caveats), and `Simulation` cases.",
        "missing_features": "Interactive biostatistics/epidemiology sandbox, immunization schedule table (versioned & flagged for updates), fictional dataset download/worksheet grader, and digital field-visit logbook.",
        "content_weeks": "10–12 person-weeks",
        "dev_weeks": "3–4 person-weeks",
    },
    "IM": {
        "order": 9,
        "slug": "general_medicine",
        "priority": "P2",
        "pilot_rank": "8 (Largest subject: 506 competencies!)",
        "digital_modalities": [
            "Branching virtual patient scenarios (history → focused exam → differential diagnosis → investigation selection → rational management → follow-up/counselling)",
            "Annotated 12-lead ECG interpretation library & drills (`IM1.18`, `IM2.10` cert 3× each, `IM8.17`)",
            "Lab/imaging interpretation stations (ABG, CBC, electrolytes, LFT, RFT, CXR, CT head, LP/CSF)",
            "Heart & lung auscultation audio clips paired with chest anatomical landmarks",
            "OSCE preparation checklists & communication scripts (HIV counselling, medication adherence, breaking bad news, end-of-life ethics — 14 AETCOM-linked rows!)",
        ],
        "physical_boundaries": "Real-patient history taking & physical exam, BLS on manikin (`IM2.22` cert 1×), capillary blood glucose (`IM11.12` cert 2×), urine ketones (`IM11.13` cert 2×), IV cannulation (`IM10.21`), ABG sampling (`IM10.20`), and live clinical sign-offs.",
        "existing_support": "Existing `Acute Chest Pain & Cardiac Triage` simulation (`learning/management/commands/seed_curriculum.py`) directly demonstrates the pattern; 3D `heart`, `lungs`, `liver`, `kidneys`, `brain`, `aorta` support anatomical correlation.",
        "missing_features": "Rich multi-stage clinical simulation (history tabs, investigation reveal, scoring rubrics), ECG/image/audio viewers, OSCE checklist mode, and supervised logbook sign-off workflow.",
        "content_weeks": "28–40 person-weeks (largest subject; phase by system: CVS → Resp → Neuro → GI/Liver → Renal → Endocrine/DM → Infectious → Haem)",
        "dev_weeks": "6–8 person-weeks (shared clinical engine with SU/PE/OG)",
    },
    "CT": {
        "order": 10,
        "slug": "respiratory_medicine",
        "priority": "P2",
        "pilot_rank": "9",
        "digital_modalities": [
            "Interactive spirometry & flow-volume loop interpreter + PEFR chart drills (`CT2.12`)",
            "TB & NTEP/RNTCP diagnostic/treatment algorithm walkthroughs (flag 2018 RNTCP terminology for current NTEP verification!)",
            "Chest X-ray & CT thorax annotated pattern trainer (consolidation, effusion, pneumothorax, cavitation, miliary pattern)",
            "Branching asthma/COPD/TB/pneumonia clinical cases + smoking-cessation counselling scripts (`CT2.21`)",
        ],
        "physical_boundaries": "Performing real AFB stain (`CT1.10` cert 1×), PEFR measurement (`CT2.12` cert 3×), Mantoux/PPD administration & reading (`CT1.7`), chest auscultation, and empathetic TB counselling (`CT1.19`).",
        "existing_support": "`lungs` & `ribs` 3D models + `Airway Positioning & Tracheal Suctioning` nursing simulation provide strong respiratory base.",
        "missing_features": "CXR annotated viewer, spirometry/PEFR curve component, auscultation audio, and current-guideline version badge (RNTCP → NTEP).",
        "content_weeks": "4–6 person-weeks",
        "dev_weeks": "1–2 person-weeks (reusing IM/PA/RD engines)",
    },
    "PE": {
        "order": 11,
        "slug": "pediatrics",
        "priority": "P2",
        "pilot_rank": "10 (Highest certifiable burden: 23 of 54!)",
        "digital_modalities": [
            "Interactive growth chart & BMI-for-age plotting exercises (`PE1.4`, `PE11.5`, `PE33.11`)",
            "Developmental milestone timeline & red-flag recognition quizzes (`PE1.7`)",
            "IMNCI / dehydration / pediatric shock fluid-calculation trainers (`PF27.21`/`PE27.21`, `PE27.23`)",
            "National Immunization Schedule interactive trainer (versioned & flagged for current IAP/NIS check)",
            "Pediatric emergency branching simulations (respiratory distress, neonatal resuscitation, seizures, SAM/MAM)",
            "Parent-counselling & breastfeeding education communication scripts (9 AETCOM-linked rows!)",
        ],
        "physical_boundaries": "Highest hands-on certification load in entire curriculum (23 Col H rows!): anthropometry (`PE1.4`), developmental exam (`PE1.7` — note Core=`N`!), breastfeeding observation (`PE7.5`), immunization prescription (`PE19.6`), NG tube (`PE24.15`), IV cannulation (`PE24.16`, `PE27.20`), intraosseous (`PE24.17`), airway/oxygen/bag-mask (`PE27.15–18`), shock/fluid/seizure/dehydration (`PE27.19–23`), pediatric BLS (`PE27.28`), urine dipstick (`PE33.6`), BCG scar (`PE34.6`), Mantoux (`PE34.7`), AFB stain (`PE34.11`). **Adult 3D atlas CANNOT demonstrate newborn/pediatric anatomy.**",
        "existing_support": "Minimal direct pediatric assets; `Simulation` and `Question` engines support clinical decision paths and calculation drills.",
        "missing_features": "Interactive WHO/IAP growth chart widget, fluid-dose/shock calculator exercise, pediatric-specific 2D/3D illustrations, logbook certification tracker (highest beneficiary of Stage 14 logbook!).",
        "content_weeks": "20–28 person-weeks",
        "dev_weeks": "4–6 person-weeks (growth-chart SVG + logbook cert counter)",
    },
    "PS": {
        "order": 12,
        "slug": "psychiatry",
        "priority": "P3",
        "pilot_rank": "15",
        "digital_modalities": [
            "Virtual history-taking & Mental Status Examination (MSE) structured case simulations",
            "DSM/ICD symptom-criteria & differential-diagnosis reasoning cases (flag 2018 vs ICD-11/DSM-5-TR updates)",
            "Alcohol/substance-use family-education & motivational-interviewing script practice (`PS4.5`)",
            "Psychopharmacology side-effect & emergency triage vignettes (suicidality, delirium, catatonia, NMS)",
            "Legal & ethical case discussions (Mental Healthcare Act — verify current statute, note truncated `PS5.2` & `PS19.2`!)",
        ],
        "physical_boundaries": "Live empathetic psychiatric interviewing, MSE on real patients, suicide-risk assessment under supervision, de-escalation, and family counselling.",
        "existing_support": "Text lessons, structured Qs, and branching `Simulation` engine fit psychiatric interviewing well.",
        "missing_features": "Structured MSE rubric checklist, dialogue-style branching UI enhancement, and faculty resolution of truncated source items (`PS5.2`, `PS19.2`) + mislabeled Topic 4 (`Psychotic disorders` vs substance use).",
        "content_weeks": "6–8 person-weeks",
        "dev_weeks": "1–2 person-weeks",
    },
    "DR": {
        "order": 13,
        "slug": "dermatology",
        "priority": "P2/P3",
        "pilot_rank": "11",
        "digital_modalities": [
            "Annotated dermatology clinical image atlas (primary/secondary lesions, morphology, distribution, leprosy, STI, fungal, viral, autoimmune, drug reactions)",
            "Visual pattern-recognition spotter quizzes & OSPE stations",
            "Algorithmic approach to rash/pruritus/ulcer branching cases",
            "Leprosy & STI syndromic-management cards (verified against current NLEP/NACO guidelines)",
        ],
        "physical_boundaries": "Live skin/mucosa palpation, Wood's lamp/KOH mount/slit-skin smear (`DR9.3`), dermatologic procedures, STI privacy/counselling, and real-patient inspection across diverse Indian skin tones.",
        "existing_support": "`CourseResource` image uploads + MCQ/structured questions; no image-spotter UI yet.",
        "missing_features": "Image-based spotter/comparison viewer (diverse skin phototypes essential — avoid bias!), zoomable clinical photo galleries, and consent/licensing verification workflow.",
        "content_weeks": "6–8 person-weeks (sourcing licensed, diverse skin-tone clinical photography is critical)",
        "dev_weeks": "1–2 person-weeks (reusing PA/RD image-quiz engine)",
    },
    "PM": {
        "order": 14,
        "slug": "pmr",
        "priority": "P3/P4",
        "pilot_rank": "19",
        "digital_modalities": [
            "Interactive assistive-device, orthosis & prosthesis visual guide",
            "Cerebral palsy / SCI / stroke / amputation / LMN rehabilitation pathway cases",
            "Functional assessment & disability-scoring checklists",
            "3D musculoskeletal/joint-movement correlation (leveraging `femur`, `pelvis`, `spine`, `hand`, `muscular`)",
        ],
        "physical_boundaries": "Physical spasticity/rigidity/dystonia exam (`PM3.4`), gait analysis, prosthesis/orthosis fitting, wheelchair/transfer training, and multidisciplinary bedside rehab.",
        "existing_support": "Skeletal & muscular 3D models overlap nicely with PMR biomechanics.",
        "missing_features": "Rehab-protocol checklists and short video/animation demonstrations for gait/transfer concepts.",
        "content_weeks": "3–4 person-weeks",
        "dev_weeks": "0.5–1 person-week (reusing core platform)",
    },
    "SU": {
        "order": 15,
        "slug": "general_surgery",
        "priority": "P2",
        "pilot_rank": "12",
        "digital_modalities": [
            "3D surgical anatomy bridge (abdominal planes `AN44.1`, inguinal region, hepatobiliary `liver`, thyroid/neck, breast, vascular `aorta`)",
            "Trauma, acute abdomen, burn-TBSA calculator & surgical triage branching simulations",
            "Wound, suture, surgical instrument & pre-op checklist visual libraries",
            "Informed consent & organ-donation communication scripts (`SU10.2`, `SU13.4`)",
            "Post-op complication & fluid/electrolyte management caselets",
        ],
        "physical_boundaries": "Suturing, minor surgical procedures, wound dressing & basic surgical skills (`SU10.4` `P`-level missing Col H count), sterile scrubbing/draping, abdominal/hernia/lump palpation, and OT exposure.",
        "existing_support": "Strong 3D overlap (`stomach`, `liver`, `pancreas`, `spleen`, `aorta`, `pelvis`) + branching `Simulation` engine.",
        "missing_features": "Burn-TBSA/Parkland calculator exercise, surgical instrument/suture spotter gallery, and trauma ATLS-style multi-step simulator.",
        "content_weeks": "14–18 person-weeks",
        "dev_weeks": "3–4 person-weeks (reusing clinical sim & image-quiz engines)",
    },
    "OP": {
        "order": 16,
        "slug": "ophthalmology",
        "priority": "P2/P3",
        "pilot_rank": "13",
        "digital_modalities": [
            "Interactive 3D eye & extraocular muscle movement simulator (`eye` model — extend for cranial nerves III/IV/VI palsy visualiser!)",
            "Visual acuity, refraction, optic-pathway visual-field defect interactive mapper",
            "Slit-lamp & funduscopy annotated image spotters (cataract, glaucoma, diabetic/hypertensive retinopathy, papilledema)",
            "Red-eye differential & ocular trauma triage branching cases",
        ],
        "physical_boundaries": "Extraocular movement exam certification (`OP9.1` cert 5×), direct ophthalmoscopy, torch/slit-lamp exam, visual-acuity chart testing, tonometry, and eye-drop/everting-eyelid technique.",
        "existing_support": "`eye` 3D topic already bundled in MEDVED (`learning/atlas.py` + `eye.bin.gz`)!",
        "missing_features": "Extraocular-muscle animation overlay, visual-field defect simulator, and funduscopy/anterior-segment image spotter.",
        "content_weeks": "5–7 person-weeks",
        "dev_weeks": "2–3 person-weeks (reusing image quiz + lightweight eye-motion overlay)",
    },
    "EN": {
        "order": 17,
        "slug": "ent",
        "priority": "P3",
        "pilot_rank": "16",
        "digital_modalities": [
            "Interactive ear, nose, paranasal sinus & larynx 2D/3D diagrams (middle ear ossicles, tympanic membrane, nasal septum, vocal cords)",
            "Pure-tone audiometry & tuning-fork test (Rinne/Weber) interactive interpreter",
            "Otoscopy & laryngoscopy annotated image spotters",
            "Epistaxis, vertigo, stridor & airway-emergency triage simulations",
        ],
        "physical_boundaries": "Otoscopy, anterior/posterior rhinoscopy, indirect laryngoscopy, tuning-fork testing, ear syringing, nasal packing, and neck-node palpation.",
        "existing_support": "`skull` & `lungs`/`trachea` 3D models give partial head/airway context; inner ear/larynx lack high-detail bundled models.",
        "missing_features": "Audiogram interactive widget, otoscopy image spotter, and detailed ENT 3D sub-models (ear/larynx/sinuses).",
        "content_weeks": "5–7 person-weeks",
        "dev_weeks": "2 person-weeks (audiogram widget + image spotter)",
    },
    "OG": {
        "order": 18,
        "slug": "obstetrics_gynaecology",
        "priority": "P2/P3",
        "pilot_rank": "17",
        "digital_modalities": [
            "3D female reproductive organ study (extending existing HuBMAP `VH_F_Uterus.glb` prototype at `/library/kerala/anatomy/uterus/` + future ovary/placenta HRA organs!)",
            "Interactive partograph plotting & labour-progression interpreter",
            "CTG/fetal-heart-rate pattern recognition drills",
            "Antenatal care, obstetric emergency (PPH, eclampsia, ectopic) & contraception counselling branching simulations",
            "Maternal pelvimetry & fetal-lie/presentation 2D/3D diagrams",
        ],
        "physical_boundaries": "Observing & assisting normal vaginal delivery (`OG13.5` cert 10×!), speculum/bimanual/abdominal obstetric exam, Leopold manoeuvres, Pap smear, IUCD insertion, and sensitive maternal counselling.",
        "existing_support": "MEDVED already has verified HuBMAP `VH_F_Uterus.glb` (v1.1, CC BY 4.0) + `crosswalk.csv` + `pelvis` bony reference!",
        "missing_features": "Full female pelvis spatial assembly (uterus + ovaries + tubes + bladder + rectum), interactive partograph widget, CTG trainer, and obstetric delivery logbook (10× counter).",
        "content_weeks": "10–14 person-weeks",
        "dev_weeks": "3–4 person-weeks",
    },
    "OR": {
        "order": 19,
        "slug": "orthopaedics",
        "priority": "P2",
        "pilot_rank": "18",
        "digital_modalities": [
            "3D skeletal & fracture/joint anatomy viewer (leveraging `skeletal`, `femur`, `pelvis`, `hand`, `spine`, `ribs` + `Distal Upper Limb & Hand Trauma Practical` sim!)",
            "Orthopaedic X-ray annotated spotter trainer (fracture types, dislocations, bone tumours, arthritis grading)",
            "Neurovascular-check & splint/immobilisation pre-lab branching simulations",
            "Deformity & nerve-injury pattern visualisers (wrist drop, claw hand, foot drop)",
        ],
        "physical_boundaries": "Physical fracture reduction, POP cast/slab application, clinical special tests (Lachman, McMurray, Phalen, SLR), neurovascular palpation, and trauma resuscitation.",
        "existing_support": "Excellent skeletal 3D foundation + existing `Distal Upper Limb & Hand Trauma Practical` simulation (`learning/management/commands/seed_curriculum.py`).",
        "missing_features": "X-ray annotation & spotter UI, fracture-classification diagrams, and orthopaedic special-test checklists/videos.",
        "content_weeks": "4–6 person-weeks",
        "dev_weeks": "1–2 person-weeks (reusing RD/PA image quiz + existing 3D)",
    },
    "AS": {
        "order": 20,
        "slug": "anaesthesiology",
        "priority": "P3",
        "pilot_rank": "20",
        "digital_modalities": [
            "Airway anatomy & Mallampati/intubation landmark visualiser (linking `lungs`/trachea + skull/jaw)",
            "Pre-anaesthetic evaluation, ASA grading & fasting-guideline branching cases",
            "Interactive anaesthesia machine/monitor basics & local-anaesthetic dose/toxicity calculator drills",
            "CPR/BLS/airway emergency sequencing simulations + pain-management & ethics scenarios",
        ],
        "physical_boundaries": "Bag-mask ventilation, endotracheal intubation, LMA insertion, spinal/epidural/nerve blocks, IV access, monitoring in OT, and live CPR on manikins/patients.",
        "existing_support": "Airway 3D view (`lungs`) and nursing suctioning simulation offer transferable scaffolding.",
        "missing_features": "Interactive vital-signs monitor simulator widget and airway-device equipment gallery.",
        "content_weeks": "3–5 person-weeks",
        "dev_weeks": "1–2 person-weeks",
    },
    "RD": {
        "order": 21,
        "slug": "radiodiagnosis",
        "priority": "P2",
        "pilot_rank": "21 (Compact — 13 core, 32 hosted integ rows!)",
        "digital_modalities": [
            "Multi-modality imaging fundamentals viewer (X-ray, USG, CT, MRI windowing/plane concepts tied directly to 3D `AN` planes!)",
            "Radiation-safety, ALARA, contrast-reaction & imaging-selection appropriateness quizzes",
            "Cross-sectional anatomy correlation side-by-side (`T8`, `T10`, `L1`, pelvis CT/MRI ↔ 3D Atlas)",
        ],
        "physical_boundaries": "Operating imaging consoles, performing live USG scans, contrast administration & acute anaphylaxis management. **Note**: ALL 13 `RD1.1`–`RD1.13` rows have blank Assessment in the 2018 PDF!",
        "existing_support": "Direct synergy with MEDVED's 3D Atlas (`AN13.4`, `AN20.6`, `AN25.7`, `AN43.7`, `AN51.1`, `AN51.2` cross-listed in RD!).",
        "missing_features": "Side-by-side 2D slice ↔ 3D plane viewer, annotated radiology image spotter, and faculty-defined assessment methods for all 13 blank-assessment rows.",
        "content_weeks": "3–4 person-weeks (sourcing de-identified CC/educational DICOM-derived slices)",
        "dev_weeks": "2–3 person-weeks (shared slice viewer with AN)",
    },
    "RT": {
        "order": 22,
        "slug": "radiotherapy",
        "priority": "P4",
        "pilot_rank": "22 (Very compact — 16 core rows)",
        "digital_modalities": [
            "Oncology staging, radiation-biology principles & treatment-modality overview lessons",
            "Radiation-safety & palliative-care/empathy case discussions (`RT4.9` — blank T-L & Assess in PDF!)",
            "Organ-at-risk & tumour-volume conceptual diagrams",
        ],
        "physical_boundaries": "Linear-accelerator/brachytherapy unit observation, live oncology ward counselling, and palliative-care communication.",
        "existing_support": "Text lessons, MCQ/structured Qs, and ethics discussion cases fully cover digital scope.",
        "missing_features": "Faculty-defined T-L & assessment for `RT4.9` plus curated oncology/palliative caselets.",
        "content_weeks": "1.5–2 person-weeks",
        "dev_weeks": "0 (uses core platform)",
    },
    "DE": {
        "order": 23,
        "slug": "dentistry",
        "priority": "P4",
        "pilot_rank": "23 (Very compact — 23 core rows, 10 non-core)",
        "digital_modalities": [
            "Dental anatomy, occlusion & malocclusion 2D/3D annotated diagrams (linking `skull`/mandible)",
            "Caries, periodontal disease, oral-cancer screening & odontogenic infection recognition image quizzes",
            "Dental trauma/avulsion emergency first-aid branching caselet",
        ],
        "physical_boundaries": "Intraoral clinical examination, dental scaling/procedures, live oral-cancer screening & tobacco counselling.",
        "existing_support": "`skull` 3D model includes mandible (coarse dental detail).",
        "missing_features": "Annotated dental/oral-lesion image spotter and optional high-detail tooth/jaw diagram.",
        "content_weeks": "2–3 person-weeks",
        "dev_weeks": "0.5 person-week (reuses image-spotter engine)",
    },
}

# Existing MEDVED atlas/lesson mapping heuristics for Anatomy & related subjects
AN_TOPIC_TO_ATLAS = [
    (r"heart|pericard|coronary|ventricl|atri|valve|myocard", "heart"),
    (r"aorta|aortic", "aorta"),
    (r"lung|trachea|bronch|pleura|thoracic cage|rib|sternum|mediastin", "lungs"),
    (r"skull|crani|orbit|mandibl|scalp|face|parotid|nasal|sinus|foramen magnum", "skull"),
    (r"brain|cerebr|cerebell|pons|medulla|midbrain|ventricl.*system|meninges|csf|cranial nerve", "brain"),
    (r"vertebral|spine|spinal cord|back region", "spine"),
    (r"eye|eyeball|retina|cornea|lens|iris", "eye"),
    (r"kidney|renal|ureter|bladder|urinary", "kidneys"),
    (r"stomach|pylor|duoden|gastric", "stomach"),
    (r"liver|hepatic|biliary|gallblad", "liver"),
    (r"pancrea", "pancreas"),
    (r"spleen|splenic", "spleen"),
    (r"pelvis|pelvic|uterus|ovary|prostate|perineum", "pelvis"),
    (r"hand|wrist|carpal|metacarp|phalang|forearm", "hand"),
    (r"femur|thigh|hip joint|lower limb|knee", "femur"),
    (r"plane|anatomical position|terminology|laterality", "body"),
    (r"muscle|muscular|fascia", "muscular"),
    (r"bone|joint|ossification|cartilage|skeleton|osteology", "skeletal"),
    (r"lymph", "lymphatic"),
    (r"artery|arterial|vessel|vascular", "arterial"),
    (r"vein|venous", "venous"),
    (r"nerve|nervous|plexus", "nervous"),
    (r"skin|integument", "integumentary"),
    (r"gland|endocrine|pituitary|thyroid|adrenal", "endocrine"),
]

# Known exact MEDVED content links
EXACT_CONTENT_MAP = {
    "AN1.1": ("Partially supported", "Lesson: Anatomical planes (public_sample); KUHS Nursing study kuhs-anat105-01-v1; 3D Atlas: body/spine/ribs"),
    "AN24.1": ("Partially supported", "3D Atlas: lungs (pulmonary tree); KUHS study kuhs-anat105-02-v1"),
    "AN24.2": ("Partially supported", "3D Atlas: lungs; Nursing airway lesson & suctioning simulation"),
    "AN25.1": ("New feature required", "3D Atlas: lungs (gross only); NO virtual microscopy slide viewer for trachea/lung histology"),
    "AN22.1": ("Partially supported", "3D Atlas: heart (gross chambers/great vessels); Acute Chest Pain simulation"),
    "AN22.2": ("Partially supported", "3D Atlas: heart (coronary context); Acute Chest Pain simulation"),
    "AN22.3": ("Partially supported", "3D Atlas: heart; Cardiac Chambers & Great Vessels resource note"),
    "AN48.2": ("Partially supported", "3D Atlas: pelvis (bony only) + HuBMAP VH_F_Uterus.glb prototype (/library/kerala/anatomy/uterus/)"),
    "AN12.1": ("Partially supported", "3D Atlas: hand; Distal Upper Limb & Hand Trauma Practical simulation"),
    "AN12.2": ("Partially supported", "3D Atlas: hand"),
    "AN12.6": ("Partially supported", "3D Atlas: hand (skeletal bones only — soft tissues partial)"),
    "AN26.1": ("Partially supported", "3D Atlas: skull + Cranial Landmarks & Foramen Magnum Study Note"),
    "AN41.1": ("Partially supported", "3D Atlas: eye (lens/globe isolation)"),
    "AN47.5": ("Partially supported", "3D Atlas: stomach, liver, pancreas, spleen, kidneys (separate organs, no peritoneal layers)"),
    "AN51.1": ("New feature required", "3D Atlas lacks axial cross-section slicer at T8/T10/L1"),
    "AN51.2": ("New feature required", "3D Atlas lacks midsagittal pelvic section viewer; uterus GLB isolated"),
    "IM1.18": ("New feature required", "Acute Chest Pain simulation mentions ECG conceptually; no interactive 12-lead ECG viewer or logbook"),
    "IM2.10": ("New feature required", "Acute Chest Pain simulation covers cardiac triage; no interactive ECG waveform tool"),
    "IM2.22": ("Physical practice required", "BLS requires manikin & faculty certification; digital pre-lab checklist only"),
}

VERB_RE = re.compile(
    r"\b(demonstrate|perform|elicit|identify|draw|label|describe|discuss|enumerate|list|define|classify|differentiate|compare|explain|interpret|choose|order|prescribe|write|counsel|educate|communicate|obtain|assist|observe|document|record|calculate|prepare|design|evaluate|critique|appraise|recognize|recognise|diagnose|manage|plan|apply|respect|display|attend|maintain)\b",
    re.IGNORECASE,
)


def match_atlas_topic(text: str, subj: str) -> str:
    low = text.lower()
    if subj not in ("AN", "OR", "SU", "RD", "OP", "EN", "OG", "DE", "PM", "PY", "IM", "CT", "AS"):
        return ""
    for pat, topic in AN_TOPIC_TO_ATLAS:
        if re.search(pat, low):
            return topic
    return ""


def classify_competency(r: dict) -> dict:
    code = r["code_norm"]
    subj = r["host_code"]
    topic = r["topic_clean"]
    wording = r["wording"]
    low = (wording + " " + topic).lower()
    w_low = wording.lower()
    dom = r["domain"]
    lvl = r["level"].strip()
    core = r["core"].strip()
    tl = r["tl_methods"].lower()
    assess = r["assessment_methods"].lower()
    cert = r["cert_required"].strip()
    is_cert = bool(cert and cert.upper() not in ("NIL", "NONE", "-", "N/A"))
    is_p = "P" in lvl
    is_sh = "SH" in lvl
    has_a = "A" in dom.replace("and", "")
    has_c = "C" in dom
    has_s = "S" in dom
    has_k = "K" in dom
    aetcom = r["aetcom_ref"]

    # Action verb detection
    verbs = [v.lower() for v in VERB_RE.findall(wording)]
    primary_verb = verbs[0] if verbs else ""

    # Modality flags
    is_hist = bool(re.search(r"histolog|slide|epithel|microscop|stain|smear|cytolog|biopsy|karyotype|blood film", low))
    is_embryo = bool(
        (subj in ("AN", "OG") and re.search(r"embryolog|week of develop|gametogen|fertiliz|placenta|fetal membrane|folding|pharyngeal arch|teratogen|organogen|developmental anomal", w_low))
        or re.search(r"embryolog|gametogen|fertiliz|fetal membrane|organogen", w_low)
    )
    is_imaging = bool(re.search(r"radiograph|x-ray|x ray|ct scan|\bct\b|\bmri\b|ultrasound|\busg\b|angiogram|barium|mammogra|cross-section|midsagittal|transverse section|pa view|ap view|lateral view|image", w_low))
    is_ecg = bool(re.search(r"\becg\b|electrocardiogram|arrhythm|rhythm strip", w_low))
    is_spiro = bool(re.search(r"spiromet|pefr|peak expiratory|pulmonary function|flow.?volume|abg|arterial blood gas", w_low))
    is_lab_interp = bool(re.search(r"interpret.*(report|panel|test|lab|lft|rft|csf|urine|blood|serum|hormone|thyroid|electrolyte|glucose|culture)|liver function|renal function|csf parameter|urine.*abnormal|dip.?stick|estimation of|clearance|ogtt", w_low))
    is_rx = bool(re.search(r"prescri|p-drug|promotional literature|drug interaction|dosage|dose|adverse drug|adr|pharmacovigilance|pharmacokinetic|mechanism of action", w_low))
    is_calc = bool(re.search(r"calculate|bmi|fluid requirement|parkland|sensitivity|specificity|odds ratio|relative risk|incidence|prevalence|mean|median|standard deviation|sample size|biostat|growth chart|partograph", w_low))
    is_comm = bool(re.search(r"counsel|communicat|empath|consent|confidential|privacy|non-?judg|break.*bad news|ethic|professionalism|organ donation|end of life|adherence|educate.*(patient|mother|parent|family|caregiver)", w_low)) or aetcom
    is_hands_on = bool(re.search(r"perform|palpat|auscultat|percuss|insert|cannulat|catheter|sutur|dissect|cadaver|autopsy|vaginal delivery|normal delivery|speculum|bimanual|leopold|fundoscop|ophthalmoscop|otoscop|laryngoscop|rhinoscop|tuning fork|manikin|mannequin|bls|cpr|bag and mask|bone.*anatomical position|surface mark|smear|pipett|syring|dressing|splint|cast|slab|pop |examination|elicit|slit skin|mantoux|ppd|bcg scar", w_low))
    is_national = bool(re.search(r"national|rntcp|ntep|naco|nvbdcp|icds|nhm|nrhm|nuhm|iphs|bmwm|bmw|biomedical waste|immunization schedule|npc[bd]|npcdcs|nlep|pc&pndt|pcpndt|act\b|ipc\b|crpc|iea\b|mental health.*act|mch|rmnch|imnci|who\b|sustainable development", w_low))
    is_draw = bool(re.search(r"\bdraw\b|diagram|sketch|plot\b", w_low))
    is_bone = bool(subj == "AN" and re.search(r"bone|skull|pelvis|femur|humerus|radius|ulna|tibia|fibula|vertebra|rib|sternum|clavicle|scapula|sacrum", low))
    is_case_clin = bool(re.search(r"differential diagnosis|clinical feature|clinical presentation|management|treat|workup|investigat|approach to|triage|emergency|shock|seizure|dehydration|complicat|case|syndrom|prognosis|refer", w_low))
    is_pathway = bool(subj == "BI" and re.search(r"pathway|cycle|metabol|glycoly|gluconeo|oxidat|synthesis|degradat|enzyme|vitamin|mineral|replication|transcription|translation|pcr|elisa|electrophores", low))
    is_phys_curve = bool(subj == "PY" and re.search(r"cardiac cycle|action potential|curve|loop|clearance|mechanism|regulation|reflex|feedback|graph|ecg|spiromet|pressure|volume|hemodynamic|haemodynamic|endocrine|receptive|transduction", low))
    is_derm_photo = bool(subj == "DR" and re.search(r"lesion|rash|ulcer|plaque|vesicl|pustul|macul|papul|erythema|pigmentation|alopecia|nail|leprosy|scabies|tinea|herpes|psoriasis|eczema|acne|vitiligo|sti|syphilis|chancre|wart|mollusc", low))
    is_field = bool(subj == "CM" and re.search(r"visit|survey|family|community|camp|field|water|sanitation|waste|cold chain|phc|chc|sub.?centre|ang?anwadi|school health|disaster", w_low))

    # Atlas match
    atlas_topic = match_atlas_topic(wording + " " + topic, subj)

    # Exact override check
    exact = EXACT_CONTENT_MAP.get(code)

    # Determine coverage, feature, format, suitability
    suit_3d = "No"
    sim_suit = "Low"
    quiz_suit = "High"
    prac_req = "None / Optional"
    fac_sup = "Review content only"
    assets = []
    deps = []
    coverage = "New content required"
    existing_ref = ""
    feature = ""
    lformat = ""
    priority = "P2"
    complexity = "Low"
    notes = []

    if exact:
        coverage, existing_ref = exact
    elif subj == "AN" and atlas_topic in {"heart", "brain", "skull", "lungs", "kidneys", "stomach", "ribs", "eye", "spine", "pelvis", "hand", "pancreas", "spleen", "femur", "aorta", "liver"}:
        if is_hist or is_embryo or is_imaging:
            coverage = "New feature required"
            existing_ref = f"3D Atlas gross context only: {atlas_topic}"
        else:
            coverage = "Partially supported"
            existing_ref = f"3D Atlas topic: {atlas_topic} (no MBBS competency tag or hotspot quiz yet)"
    elif subj == "OR" and atlas_topic in {"femur", "pelvis", "spine", "hand", "ribs", "skeletal"}:
        coverage = "Partially supported"
        existing_ref = f"3D Atlas: {atlas_topic}" + (" + Hand Trauma sim" if atlas_topic == "hand" else "")
    elif subj == "OP" and atlas_topic == "eye":
        coverage = "Partially supported"
        existing_ref = "3D Atlas: eye (globe/lens only)"
    elif subj == "OG" and re.search(r"uterus|cervix|fundus|body of uterus", w_low):
        coverage = "Partially supported"
        existing_ref = "HuBMAP VH_F_Uterus.glb prototype (/library/kerala/anatomy/uterus/)"

    # 3D suitability
    if subj == "AN" and not is_hist and not is_embryo and re.search(r"ethic|genetic|chromosom|inherit|pedigree|prenatal", low) is None:
        if is_bone or re.search(r"plane|anatomical position|surface mark|cross-section|midsagittal|relations|course|branch|origin|insertion|joint|organ|boundary|space|triangle|fossa|canal|hilum|duct|vessel|nerve|muscle|heart|lung|brain|eye|ear|larynx|pharynx|pelvis|abdomen|thorax|limb|hand|foot|knee|hip|shoulder|axilla|cubital|perineum", low):
            suit_3d = "High"
        else:
            suit_3d = "Medium"
    elif is_embryo:
        suit_3d = "Medium"
    elif subj in ("OR", "SU", "OP", "EN", "OG", "RD", "DE") and atlas_topic and not is_comm and not is_lab_interp:
        suit_3d = "Medium"
    elif subj in ("PY", "AS", "PM") and atlas_topic:
        suit_3d = "Low"
    else:
        suit_3d = "No"

    # Special defect/source notes
    if "UNCLEAR" in wording:
        notes.append("SOURCE_TRUNCATED: PDF Col B clipped — requires original syllabus/faculty verification before authoring.")
        coverage = "Requires clarification"
    if not core:
        notes.append("BLANK_CORE: Core (Y/N) empty in 2018 PDF — faculty must confirm mandatory status.")
    elif core == "P":
        notes.append("NONSTANDARD_CORE: Core column prints 'P' in source PDF — verify Core Y/N.")
    elif core == "y":
        notes.append("LOWERCASE_CORE: Core column prints 'y' (normalize to 'Y' on import).")
    if not r["tl_methods"]:
        notes.append("BLANK_TL: Teaching-Learning method blank in 2018 PDF.")
    if not r["assessment_methods"]:
        notes.append("BLANK_ASSESS: Suggested Assessment blank in 2018 PDF — faculty must specify.")
    if is_p and not is_cert:
        notes.append("LEVEL_P_NO_CERT_COUNT: Level includes 'P' but Col H is blank — confirm logbook count with faculty/Table 11.")
    if is_cert and lvl != "P":
        notes.append(f"CERT_WITH_NON_P_LEVEL: Col H={cert} while Level='{lvl}' — verify certification rule.")
    if is_cert and core != "Y":
        notes.append(f"NON_CORE_CERT: Col H={cert} marked Core='{core}' — verify institutional requirement.")
    if not re.fullmatch(r"[A-Z]{2}\d+\.\d+", r["code_raw"]):
        notes.append(f"MALFORMED_CODE_IN_SOURCE: raw='{r['code_raw']}' normalized='{code}'.")
    if is_national:
        notes.append("EDITION_CHECK: Verify against current 2024–2027 Indian laws / NTEP / NACO / NIS / NMC guidelines.")
    if aetcom:
        notes.append("AETCOM_LINKED: Cross-references external AETCOM booklet (not included in 2018 PDF).")

    # Primary recommendation logic (specific, not generic!)
    if "UNCLEAR" in wording:
        feature = "Defer authoring pending source verification; placeholder competency node"
        lformat = "Admin/faculty review card"
        sim_suit = "Low"
        quiz_suit = "Low"
        fac_sup = "Mandatory faculty clarification of truncated text"
        priority = "P2"
        complexity = "Low"
        deps = ["Stage 2 Data Validation"]
    elif is_cert or (is_p and (is_hands_on or "examine" in w_low)):
        extras = []
        if is_hist:
            extras.append("virtual microscopy slide viewer")
        if is_ecg:
            extras.append("12-lead ECG waveform trainer")
        if is_spiro:
            extras.append("spirometry/PEFR curve interpreter")
        if is_rx:
            extras.append("faculty-reviewed prescription-audit rubric")
        if is_lab_interp:
            extras.append("lab-panel interpretation worksheet")
        extra_str = f" + {' & '.join(extras)}" if extras else ""
        feature = f"Pre-lab digital checklist + video/3D/demo prep{extra_str} + Digital Logbook sign-off (NEVER auto-certified)"
        lformat = "Pre-lab brief + supervised logbook entry"
        sim_suit = "Medium" if not is_comm else "High"
        quiz_suit = "Medium"
        prac_req = f"Mandatory in-person / lab / patient / manikin ({'Col H: ' + cert + 'x' if is_cert else 'count TBC'})"
        fac_sup = "Mandatory direct observation & faculty certification"
        priority = "P2" if subj in ("AN", "PY", "BI", "PE", "IM") else "P3"
        complexity = "Medium"
        assets.append(f"OSCE/DOAP checklist ({code})")
        if atlas_topic:
            assets.append(f"3D pre-lab view ({atlas_topic})")
        if is_ecg:
            assets.append("Annotated 12-lead ECG pack")
        if is_hist:
            assets.append("Annotated virtual microscopy slide")
        deps = ["Stage 14 Logbook & Faculty Sign-off"]
        if coverage not in ("Partially supported", "Requires clarification"):
            coverage = "Physical practice required"
    elif is_comm and not is_hands_on and (has_a or has_c or aetcom):
        feature = "Branching communication/ethics scenario + structured self-reflection + faculty OSCE rubric"
        lformat = "Role-play prep script + AETCOM scenario"
        sim_suit = "High"
        quiz_suit = "Low (attitude/comm needs rubric)"
        prac_req = "Supervised role-play / patient interaction"
        fac_sup = "Mandatory faculty debrief & attitude/comm sign-off"
        priority = "P3"
        complexity = "Low"
        assets.append(f"AETCOM/ethics script & rubric ({code})")
        deps = ["Stage 13 Clinical Simulations", "AETCOM external booklet verification"]
        if coverage != "Partially supported":
            coverage = "Faculty-managed"
    elif is_hist:
        feature = "Virtual microscopy / annotated slide viewer + image-based spotter quiz"
        lformat = "Guided annotated slide + OSPE spotter"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "Physical microscopy lab recommended" if has_s or "practical" in tl else "Optional microscopy reinforcement"
        fac_sup = "Faculty image & annotation review"
        priority = "P2"
        complexity = "High"
        assets.append(f"Licensed/CC virtual slide or annotated micrograph ({topic})")
        deps = ["Stage 8 Virtual Microscopy Viewer"]
        coverage = "New feature required"
    elif is_ecg:
        feature = "Interactive 12-lead ECG waveform interpreter + structured rhythm quiz"
        lformat = "ECG strip trainer + clinical vignette"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "Lead placement on live volunteer/patient"
        fac_sup = "Faculty ECG interpretation verification"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"De-identified/synthetic ECG trace set ({code})")
        deps = ["Stage 8 Interactive Chart/Waveform Widget"]
        coverage = "New feature required"
    elif is_spiro:
        feature = "Interactive spirometry / ABG / PEFR curve interpreter + case drills"
        lformat = "Interactive graph exercise + MCQ/SAQ"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "Live spirometry/PEFR/ABG sampling where indicated"
        fac_sup = "Faculty review for SH/P levels"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Interactive pulmonary/ABG parameter simulator ({topic})")
        deps = ["Stage 8 Interactive Chart/Waveform Widget"]
        coverage = "New feature required"
    elif is_imaging:
        feature = "Annotated 2D radiology viewer (X-ray/CT/MRI/USG) + side-by-side 3D anatomical plane link"
        lformat = "Image spotter + plane-correlated explanation"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "Film-reading seminar / clinical posting"
        fac_sup = "Radiology/subject faculty review"
        priority = "P1" if subj == "AN" else "P2"
        complexity = "Medium"
        assets.append(f"Annotated de-identified radiograph/cross-section ({code})")
        if atlas_topic:
            assets.append(f"3D reference plane ({atlas_topic})")
        deps = ["Stage 8 2D Image Spotter & Plane Slicer"]
        coverage = "New feature required"
    elif is_derm_photo:
        feature = "Dermatology annotated lesion gallery (diverse skin phototypes) + spotter quiz"
        lformat = "Visual pattern library + diagnostic MCQ"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "OPD live patient inspection"
        fac_sup = "Dermatology faculty review & consent verification"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Consented/CC dermatology photo set ({topic})")
        deps = ["Stage 8 2D Image Spotter"]
        coverage = "New feature required"
    elif is_pathway:
        feature = "Interactive metabolic/molecular pathway map (toggle enzymes, cofactors, clinical blocks)"
        lformat = "Clickable pathway diagram + vignette quiz"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "None (conceptual)" if not has_s else "Wet-lab reinforcement"
        fac_sup = "Biochemistry faculty accuracy review"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Interactive SVG pathway map ({topic})")
        deps = ["Stage 8 Interactive Diagram Component"]
        coverage = "New feature required"
    elif is_phys_curve:
        feature = "Interactive physiological curve/loop simulator with parameter sliders + MCQ"
        lformat = "Dynamic simulation graph + short-answer check"
        sim_suit = "High"
        quiz_suit = "High"
        prac_req = "Physiology practical reinforcement" if has_s else "None (conceptual)"
        fac_sup = "Physiology faculty review"
        priority = "P1" if subj == "PY" and core == "Y" else "P2"
        complexity = "Medium"
        assets.append(f"Interactive Canvas/SVG curve widget ({topic})")
        deps = ["Stage 8 Interactive Chart/Waveform Widget"]
        coverage = "New feature required"
    elif is_rx:
        feature = "Faculty-reviewed drug-card explorer + structured prescription-audit / P-drug exercise (NO patient advice)"
        lformat = "Drug table + rubric-checked exercise"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "Ward/OPD prescription review"
        fac_sup = "Mandatory pharmacologist review"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Structured drug/MOA card & audit rubric ({topic})")
        deps = ["Stage 9 Structured Assessment Rubrics"]
        coverage = "New content required" if not is_p else "New feature required"
    elif is_lab_interp:
        feature = "Structured lab-panel / diagnostic-report interpretation exercise with instant rationales"
        lformat = "Case-linked lab worksheet + MCQ/SAQ"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "Lab specimen handling if SH/P"
        fac_sup = "Faculty review of normal ranges & cutoffs"
        priority = "P2"
        complexity = "Low"
        assets.append(f"Fictional lab panel dataset ({code})")
        deps = ["Stage 9 Structured/Case Assessment"]
        coverage = "New content required"
    elif is_calc:
        feature = "Interactive clinical/epidemiological calculator & plotting exercise (fictional data)"
        lformat = "Worked example + numeric/plot check"
        sim_suit = "Medium"
        quiz_suit = "High"
        prac_req = "Chart plotting / bedside calculation practice"
        fac_sup = "Faculty verification of formula/reference chart"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Interactive SVG chart/calculator ({code})")
        deps = ["Stage 8 Interactive Chart/Calculator Widget"]
        coverage = "New feature required"
    elif is_embryo:
        feature = "Developmental stage timeline / 2D-to-3D embryology animation + clinical-anomaly link"
        lformat = "Animated visual lesson + MCQ/SAQ"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "Embryology model room optional"
        fac_sup = "Anatomy faculty review"
        priority = "P2"
        complexity = "Medium"
        assets.append(f"Embryology step animation/diagram ({topic})")
        deps = ["Stage 8 Diagram/Animation Player"]
        coverage = "New content required"
    elif suit_3d == "High" and subj == "AN":
        if is_bone:
            feature = "3D osteology orientation & landmark identification drill (extend `frontend/atlas.js`)"
            lformat = "Interactive 3D bone task + hotspot quiz"
            assets.append(f"3D skeletal mesh ({atlas_topic or 'skeletal'}) + landmark metadata")
        elif "plane" in low or "surface mark" in low:
            feature = "3D body plane slicer / surface-marking hotspot overlay + guided DOAP prep"
            lformat = "Interactive 3D overlay + click-to-mark quiz"
            assets.append(f"3D body/region overlay ({atlas_topic or 'body'})")
        else:
            feature = f"Guided 3D regional exploration ({atlas_topic or 'region'}) + clinical correlation note + hotspot quiz"
            lformat = "3D guided study + MCQ/SAQ"
            assets.append(f"3D atlas view ({atlas_topic or 'body'}) + curated labels")
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "Dissection hall / bone / cadaver DOAP" if (has_s or "doap" in tl or "practical" in tl) else "Optional cadaveric reinforcement"
        fac_sup = "Faculty review + lab verification for SH" if is_sh else "Faculty content review"
        priority = "P1" if core == "Y" else "P2"
        complexity = "Medium"
        deps = ["Stage 7 Anatomy Pilot" if atlas_topic in ("body", "heart", "lungs", "skull", "hand", "spine", "pelvis", "eye") else "Stage 8 3D Hotspot/Plane Tools"]
    elif is_field:
        feature = "Pre-visit briefing checklist + fictional survey worksheet + digital field-log entry"
        lformat = "Field prep guide + logbook reflection"
        sim_suit = "Low"
        quiz_suit = "Medium"
        prac_req = "Mandatory field/PHC/community posting"
        fac_sup = "Faculty community-posting verification"
        priority = "P3"
        complexity = "Low"
        assets.append(f"Field checklist & template ({code})")
        deps = ["Stage 14 Practical & Logbook Support"]
        coverage = "Faculty-managed"
    elif is_hands_on and (is_sh or has_s):
        feature = "DOAP/OSCE pre-lab procedural guide + interactive step-ordering simulation + faculty checklist"
        lformat = "Step-by-step demo + simulation prep"
        sim_suit = "High"
        quiz_suit = "Medium"
        prac_req = "In-person skills lab / bedside clinic / OT supervision"
        fac_sup = "Mandatory faculty observation for SH sign-off"
        priority = "P2" if core == "Y" else "P3"
        complexity = "Medium"
        assets.append(f"Procedural checklist & demo media ({code})")
        deps = ["Stage 13 Simulations", "Stage 14 Logbook/OSCE"]
        if coverage != "Partially supported":
            coverage = "Physical practice required"
    elif is_case_clin and (subj in ("IM", "PE", "SU", "OG", "CT", "PS", "DR", "OR", "OP", "EN", "AS", "FM") or is_sh):
        feature = "Branching virtual patient case simulation (history/exam/DDx/workup/plan) + debrief"
        lformat = "Case-based branching simulation + MCQ"
        sim_suit = "High"
        quiz_suit = "High"
        prac_req = "Bedside clinic / OPD correlation" if "bedside" in tl or "clinic" in tl else "Optional clinical correlation"
        fac_sup = "Faculty case-authoring & clinical accuracy review"
        priority = "P2" if core == "Y" else "P3"
        complexity = "Medium"
        assets.append(f"Fictional clinical case JSON ({code})")
        deps = ["Stage 13 Clinical Simulations"]
        if coverage != "Partially supported":
            coverage = "New content required"
    elif is_draw:
        feature = "Annotated 2D diagram lesson + labelled drag/hotspot self-check + paper-drawing rubric"
        lformat = "Structured visual lesson + labelling quiz"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "Student sketch / record-book check"
        fac_sup = "Faculty diagram accuracy review"
        priority = "P2" if core == "Y" else "P3"
        complexity = "Low"
        assets.append(f"Annotated vector SVG diagram ({code})")
        deps = ["Stage 8 2D Diagram Component"]
        coverage = "New content required"
    else:
        # Knowledge / conceptual competency — still tailored by verb & subject
        if primary_verb in ("classify", "differentiate", "compare"):
            feature = f"Structured comparison matrix / classification table lesson + discriminator MCQs ({subj})"
            lformat = "Comparison table + spaced-repetition MCQ"
        elif primary_verb in ("enumerate", "list", "define"):
            feature = f"Concise core-concept summary card + recall flashcard/MCQ + RAG study Q&A ({subj})"
            lformat = "Micro-lesson + retrieval-practice MCQ"
        elif primary_verb == "discuss":
            feature = f"Guided narrative lesson + structured short-answer prompt (keyword rubric) + RAG tutor drill ({subj})"
            lformat = "Structured lesson + SAQ + MCQ"
        else:
            feature = f"Structured {subj} lesson + worked example + formative MCQ/SAQ assessment"
            lformat = "Text lesson + visual + formative quiz"
        sim_suit = "Low"
        quiz_suit = "High"
        prac_req = "None / Optional"
        fac_sup = "Faculty content review before publication"
        priority = "P1" if (subj == "AN" and core == "Y") else ("P2" if core == "Y" else "P3")
        complexity = "Low"
        if atlas_topic:
            assets.append(f"Optional 3D link ({atlas_topic})")
        else:
            assets.append(f"Structured text & 2D schematic ({topic[:40]})")
        deps = ["Stage 5-6 MBBS Navigation"]
        if coverage != "Partially supported":
            coverage = "New content required"

    if core == "N" and priority == "P1":
        priority = "P2"
    elif core == "N" and priority == "P2" and not is_cert:
        priority = "P3"

    confidence = "Low" if "SOURCE_TRUNCATED" in " ".join(notes) else ("Medium" if any(k in " ".join(notes) for k in ("BLANK_", "NONSTANDARD_", "LEVEL_P_NO_CERT", "EDITION_CHECK", "MALFORMED_CODE")) else "High")

    return {
        "source_edition": EDITION,
        "source_pdf_page": r["page"],
        "source_printed_page": r["printed_page"],
        "volume": r["volume"],
        "professional_phase_note": APPROX_PHASE[subj],
        "subject_code": subj,
        "subject_name": r["host_subject"],
        "topic_seq": r["topic_seq"],
        "topic": topic,
        "competency_code": code,
        "competency_description": wording,
        "domain": dom,
        "level": lvl,
        "core_status": core,
        "cert_required_col_h": cert,
        "tl_methods": r["tl_methods"],
        "assessment_methods": r["assessment_methods"],
        "vertical_integration": r["vertical_integration"],
        "horizontal_integration": r["horizontal_integration"],
        "aetcom_referenced": "Yes" if aetcom else "No",
        "existing_medved_coverage": coverage,
        "existing_content_reference": existing_ref,
        "recommended_medved_feature": feature,
        "recommended_learning_format": lformat,
        "suitability_3d": suit_3d,
        "simulation_suitability": sim_suit,
        "quiz_suitability": quiz_suit,
        "practical_training_req": prac_req,
        "faculty_supervision_req": fac_sup,
        "required_educational_assets": "; ".join(assets),
        "implementation_priority": priority,
        "implementation_complexity": complexity,
        "dependencies": "; ".join(deps),
        "review_status": "Pending academic/faculty review",
        "confidence": confidence,
        "notes": " | ".join(notes),
    }


def write_source_inventory():
    file_stats = json.loads((ANALYSIS / "file_stats.json").read_text(encoding="utf-8"))
    lines = [
        "# Source Inventory — MBBS Curriculum Analysis Materials",
        "",
        "- **Source Git Branch**: `origin/curriculum-analysis` (commit `ba81f3b`, single commit directly on top of `main` `e7c4434`)",
        "- **Working Tree Impact**: Zero — read-only extraction via `git archive` to conversation scratch directory.",
        "- **Original 690-page PDF (`mbbs_merged.pdf`) in repo?**: **NO.** Verified via workspace scan. (`tmp/curriculum-research/m.pdf` is 2.3 MB / ~62 KB extracted text — KUHS MBBS regulations, NOT the 690-page 2018 MCI/BoG CBME PDF.)",
        "- **Verification Scope**: All counts, codes, tables, and reconciliations are verified **against the extracted Markdown & CSV materials** on `origin/curriculum-analysis` (which `check-log.md` records as visually verified batch-by-batch plus a 30-page random audit with 0 errors).",
        "- **Edition**: *Competency Based Undergraduate Curriculum for the Indian Medical Graduate*, **2018**, MCI / Board of Governors, Volumes I, II & III (Copyright Reg. No. `L-63913/2016`).",
        "- **Distinction from KUHS / Newer NMC**: Do NOT assume every 2018 requirement applies identically to later admission batches (e.g., NMC CBME 2023/2024 updates, Family Adoption Programme, revised phase durations, statutory updates IPC/CrPC→BNS/BNSS, RNTCP→NTEP). MEDVED's existing `learning/curriculum.py` tracks **KUHS 2023 regulations (001)** separately.",
        "",
        "## Top-Level Curriculum Files (4 files)",
        "",
        "| File | Purpose | Size / Scope |",
        "|---|---|---|",
        "| `MBBS_Curriculum_Analysis.md` | Master summary report of the 2018 PDF extraction | 34,890 bytes, 315 lines |",
        "| `competencies.csv` | Structured core competency export (9 cols, omits Col H/I/J & integration rows) | 692,752 bytes, 2,948 lines (header + 2,947 rows) |",
        "| `coverage.md` | Page-by-page inventory of all 690 PDF pages (all marked `done`) | 61,903 bytes, 726 lines |",
        "| `check-log.md` | Independent QA log across all 35 batches + 30-page random audit | 16,642 bytes, 47 lines |",
        "",
        "## Batch Notes Files (`notes/`, 35 files, 690 PDF pages)",
        "",
        "| File | Pages | Lines | Bytes | Core Rows | Integ Rows | Topic Banners |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    tot_p = tot_l = tot_b = tot_c = tot_i = tot_t = 0
    for fs in file_stats:
        lines.append(
            f"| `notes/{fs['file']}` | {fs['pages']} | {fs['lines']} | {fs['bytes']:,} | {fs['core_rows']} | {fs['integ_rows']} | {fs['topics']} |"
        )
        tot_p += fs["pages"]
        tot_l += fs["lines"]
        tot_b += fs["bytes"]
        tot_c += fs["core_rows"]
        tot_i += fs["integ_rows"]
        tot_t += fs["topics"]
    lines.append(f"| **TOTAL (35 files)** | **{tot_p}** | **{tot_l:,}** | **{tot_b:,}** | **{tot_c:,}** | **{tot_i:,}** | **{tot_t}** |")
    lines += [
        "",
        "## External Documents Referenced in the 2018 PDF (NOT Present in Source)",
        "",
        "1. **Graduate Medical Education Regulations (GMR), 2018** — Only Clauses 2 & 3 appear (PDF pp. 15–21). Phase durations, teaching hours, clinical posting weeks, exam patterns, marks, and pass percentages are **absent**.",
        "2. **Table 11: Certifiable Procedural Skills** (referenced PDF p. 18) — NOT included.",
        "3. **AETCOM Module Booklet** (*Attitude, Ethics & Communication*, referenced on ~50 pages; 84 core rows point to it) — NOT included.",
        "4. **\"Document on Integration\"** (referenced PDF p. 26) — NOT included.",
        "5. **GMR 1997** (referenced in Preamble, PDF p. 12) — NOT included.",
        "6. **Subject-code legend list** `(see list)` (referenced PDF p. 28 Col A callout) — only present in Volume Contents tables (pp. 9–11).",
        "",
        "## Existing MEDVED Sources Inspected (Read-Only)",
        "",
        "- `README.md`, `docs/KERALA_CURRICULUM.md`, `docs/STABILIZATION_REPORT.md`, `docs/ANTIGRAVITY.md`",
        "- `config/settings.py`, `config/urls.py`",
        "- `learning/models.py`, `learning/roles.py`, `learning/forms.py`, `learning/curriculum.py`, `learning/kerala.py`, `learning/anatomy.py`, `learning/atlas.py`, `learning/assistant.py`",
        "- `learning/services/{access,analytics,curriculum,offline,resources,scoring,simulations}.py`",
        "- `learning/views/{courses,assessments,dashboards,curriculum}.py`",
        "- `learning/management/commands/{seed_demo,seed_curriculum,seed_kerala}.py`",
        "- `learning/migrations/0008_curriculum_pilot.py`",
        "- `learning/templates/learning/{base,kerala_map}.html`",
        "- `frontend/{viewer,atlas,organ}.js`, `learning/static/learning/models/` (including `ATTRIBUTION.md` and `hra/`)",
        "- `requirements.txt`, `package.json`, read-only SQLite counts, test count inventory (56 test methods across 9 test modules).",
    ]
    (ROOT / "SOURCE_INVENTORY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_asset_requirements():
    assets = [
        ("BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)", "AN", "AN1–AN64, OR, SU, RD", "3D Mesh Pack (.bin.gz)", "Existing", "DBCLS BodyParts3D 4.0 via ashemag/human-atlas (1c38bf3)", "Verified (CC BY 4.0)", "Core male anatomical reference across 15 display systems", "Already packed (34 MB total); lazy-loaded per system; WebGL 2 + gzip", "P0", "0 (existing)", "Maintain attribution & male-reference disclaimer"),
        ("HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)", "OG/AN", "AN48.2, AN48.5, OG", "3D GLB", "Existing (prototype)", "HuBMAP HRA-KG v1.1 (DOI 10.48539/HBM228.JBNJ.299)", "Verified (CC BY 4.0)", "Separate regional view of body, fundus, cervix", "889 KB GLB; isolated on /library/kerala/anatomy/uterus/", "P1", "0 (extend integration)", "Faculty review of draft explanations; resolve v1.2 citation mismatch before upgrade"),
        ("Anatomical Planes & Directional Overlay Shader/Meshes", "AN", "AN1.1, AN44.1, AN51.1, AN51.2, AN55.1", "3D Interactive Overlay", "Missing", "Build procedurally in Three.js (`frontend/viewer.js`)", "Original code (MIT/internal)", "Interactive sagittal, coronal, transverse, transpyloric (L1), T8, T10 clipping planes", "Low memory; Three.js clippingPlanes + fallback 2D SVGs", "P1", "1.5–2 dev-weeks", "Anatomy faculty alignment check"),
        ("Female Pelvic Assembly (Ovary, Fallopian Tube, Bladder, Rectum, Pelvis)", "AN/OG", "AN48.1–AN48.8, AN51.2, OG", "3D GLB", "Missing", "HuBMAP HRA-KG (ovary, placenta, female pelvis) — inspect individually", "Needs verification per object (CC BY 4.0 candidate)", "Bridge female pelvic relations lacking in male BodyParts3D", "Align coordinate frames carefully; compress GLB (<2 MB target)", "P2", "2–3 weeks + sourcing", "Coordinate alignment & OBG/AN faculty review"),
        ("Pediatric / Newborn Reference Organ Diagrams", "PE/AN", "PE1–PE35 (newborn/infant anatomy)", "2D Vector Diagrams", "Missing", "Original medical illustration / CC BY open sources", "Needs verification", "Prevent misuse of adult male 3D atlas for pediatric learners", "Lightweight SVGs with alt text", "P2", "2–3 weeks", "Pediatrics faculty review"),
        ("3D Inner Ear, Middle Ear & Larynx Detailed Models", "AN/EN", "AN38, AN40, EN1–EN4", "3D GLB", "Missing", "Open-license anatomical repositories (verify per mesh — avoid bulk Z-Anatomy)", "Needs verification", "High-res ossicles, tympanic membrane, vocal cords, sinuses", "Target <1.5 MB GLB each; fallback 2D SVG", "P3", "2–3 weeks", "ENT/AN faculty review"),
        ("Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)", "AN/SU/IM", "AN25.9, AN44.1, AN55.1, AN13, AN20", "2D/3D Interactive Overlay", "Missing", "Original SVG + raycasted 3D marker anchors", "Original", "Click-to-place landmarks (McBurney's, Murphy's, heart valves, lung borders)", "Responsive SVG + touch-friendly hit targets", "P1", "1–2 weeks", "AN/SU faculty check"),
        ("Histology Virtual Slide Collection (Normal — Phase I)", "AN", "AN25.1, AN65–AN72", "Virtual Microscopy Images", "Missing", "Open educational histology repositories (e.g., Michigan Histology / CC-licensed sets)", "Needs licence verification before import", "Low/high power annotated histology including certifiable AN25.1 & AN65.1", "Tiled deep-zoom or compressed WebP + pin JSON", "P1/P2", "4–6 weeks curation", "Anatomy/Histology faculty annotation"),
        ("Histopathology & Gross Specimen Photo Gallery", "PA", "PA1–PA36 (incl. PA16.6)", "Virtual Microscopy + Photos", "Missing", "Open-license pathology archives (e.g., WebPath/CC-BY) or institutional de-identified", "Needs strict licence & consent verification", "Gross + microscopic disease recognition, peripheral blood smears, OSPE spotters", "De-identified, compressed WebP + JSON hotspots", "P2", "8–12 weeks curation", "Pathology faculty review & de-identification audit"),
        ("Microbiology Stain & Morphology Atlas (Gram, ZN, Stool, Fungal)", "MI", "MI1.2, MI6.2, MI6.3, MI1–MI8", "Annotated Microscopy Images", "Missing", "Open-license micro archives (e.g., CDC PHIL public domain where eligible) / institutional", "Needs per-image verification", "Pre-lab prep for Gram/AFB/stool microscopy spotters", "High-res WebP + zoom + legend overlays", "P2", "3–4 weeks curation", "Microbiology faculty review"),
        ("Embryology Developmental Sequence Animations (Weeks 1–8 & Organs)", "AN", "AN76–AN81, AN25, AN43, AN52, AN64", "2D SVG Animations / Lottie", "Missing", "Original SVG/CSS step-by-step timelines", "Original", "Visualize folding, germ layers, pharyngeal arches, cardiac/gut rotation", "Progressive disclosure, reduced-motion compliant", "P2", "4–6 weeks", "AN faculty verification"),
        ("Metabolic & Molecular Pathway Interactive Diagrams", "BI", "BI1–BI11", "Interactive SVG Maps", "Missing", "Original SVG + JSON node/edge definitions", "Original", "Toggle rate-limiting enzymes, cofactors, inhibitors, inborn errors", "Keyboard-accessible SVG nodes + printable fallback", "P2", "4–6 weeks", "Biochemistry faculty accuracy review"),
        ("Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)", "PY/CT", "PY1–PY11, CT2", "Interactive Canvas/SVG Widgets", "Missing", "Original JS math-driven components", "Original", "Parameter sliders for preload/afterload/pH/CO2/compliance/volumes", "Lightweight vanilla JS/Canvas; no heavy framework", "P1", "3–4 dev-weeks + 3 content-weeks", "Physiology faculty validation of equations"),
        ("12-Lead ECG Teaching Trace Library", "IM/PY", "IM1.18, IM2.10, IM8.17, PY5.5", "SVG/JSON Waveform Data", "Missing", "PTB-XL / PhysioNet (verify license) or synthetic educational ECG generator", "Needs licence verification", "Normal + ACS + arrhythmias + blocks with caliper/rate practice", "Crisp vector SVG with 1mm/5mm grid & calibration", "P2", "2–3 weeks", "Cardiology/IM faculty verification"),
        ("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)", "RD/AN/OR/CT", "AN13.4, AN20.6, AN25.7, AN43.7, AN51.1, AN51.2, RD1.1–1.13, OR, CT", "Annotated 2D Images / Slices", "Missing", "Radiopaedia (check exact license — many non-commercial!) / TCIA / institutional de-identified", "Critical licence review required", "AP/PA/lateral X-rays + axial/sagittal slices paired with 3D planes", "WebP slices + windowing simulation where helpful; NO PHI", "P1/P2", "5–8 weeks curation", "Radiology faculty & privacy/de-identification review"),
        ("Dermatology Diverse-Skin-Tone Clinical Photo Atlas", "DR", "DR1–DR18", "Clinical Photos", "Missing", "Open/consented dermatology educational sets (Fitzpatrick III–VI representation required!)", "Strict consent & licence verification", "Morphology recognition, leprosy, STI, fungal, viral, autoimmune", "Watermarked/controlled access, alt text describing morphology", "P2/P3", "4–6 weeks curation", "Dermatology faculty & ethics/consent approval"),
        ("Heart & Lung Auscultation Audio Pack", "IM/PY/PE/CT", "PY5, IM1, IM2, CT2, PE28", "Short Audio Clips (.mp3/.ogg)", "Missing", "CC-licensed/synthetic auscultation libraries or institutional recordings", "Needs licence verification", "Normal vs murmurs, crackles, wheeze, stridor, pleural rub", "Accessible transcript + waveform visual fallback", "P2/P3", "2–3 weeks", "IM/CT/PE faculty verification"),
        ("WHO/IAP Growth Chart & Partograph Interactive Templates", "PE/OG", "PE1.4, PE11.5, PE33.11, OG13", "Interactive SVG Charts", "Missing", "Implement plotting UI over official published WHO/IAP reference curves (check reuse terms)", "Verify terms for reference data tables", "Plotting percentiles, z-scores, BMI-for-age, cervical dilation/alert lines", "Touch/keyboard accessible SVG point plotting", "P2", "2–3 dev-weeks", "PE & OG faculty verification"),
        ("Audiogram & Visual-Field Defect Interactive Widgets", "EN/OP", "EN2, OP2, OP7", "Interactive SVG Widgets", "Missing", "Original JS/SVG components", "Original", "Rinne/Weber/PTA interpretation & optic-pathway lesion mapping", "Accessible HTML table fallback", "P3", "1.5 dev-weeks", "EN/OP faculty verification"),
        ("Virtual Clinical Case Pack (Fictional Patients Across Specialties)", "IM/SU/PE/OG/PS/CM/PH", "Case-based SH/KH competencies (~600+)", "Structured Simulation JSON/DB", "Partial (3 seeded sims)", "Original faculty-authored fictional vignettes (zero real patient data!)", "Original", "Branching history/exam/DDx/workup/counselling debriefs", "Uses existing `Simulation`/`SimulationStep`/`SimulationChoice` models", "P2", "20–40 weeks (incremental)", "Subject faculty clinical-accuracy & safety review"),
        ("DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists", "ALL (esp. PE, IM, BI, PH, MI, AN)", "54 cert + 18 P-no-cert + 84 AETCOM rows", "Structured Rubric JSON/DB", "Missing", "Original rubrics mapped to verified syllabus & Table 11 (when obtained)", "Original (institutional review)", "Standardized observation & digital sign-off criteria", "Stored in new Logbook/Rubric models; strict faculty-only sign-off", "P2", "6–8 weeks", "Medical Education Unit (MEU) & dept heads"),
        ("Static WebGL Fallback Posters & Thumbnails", "AN/ALL", "All 3D-linked topics", "WebP Posters/Thumbs", "Partial (16 thumbs, 3 posters)", "Generate via existing Blender/Three.js render pipeline", "Original (from BodyParts3D CC BY 4.0)", "Low-end device & no-WebGL accessibility fallback", "Already used in `learning/static/learning/thumbs/` & `posters/`", "P1", "0.5–1 week per new model", "Visual QA on mobile & no-WebGL"),
        ("Ophthalmology Fundus & ENT Otoscopy Photo Packs", "OP/EN", "OP1–OP9, EN1–EN4", "Annotated Clinical Photos", "Missing", "CC-licensed/institutional de-identified ophthalmology & ENT sets", "Needs licence verification", "Spotter training for retina, cornea, tympanic membrane, larynx", "Compressed WebP + pin annotations", "P3", "3–4 weeks curation", "OP/EN faculty review"),
        ("Surgical Instrument, Suture & Airway Device Visual Library", "SU/AS", "SU10, AS4, AS5", "Annotated Photos/SVGs", "Missing", "Original studio photos or CC-licensed open surgical guides", "Needs verification", "Pre-OT instrument identification & airway equipment prep", "WebP cards + spotter quiz", "P3", "2–3 weeks", "SU/AS faculty review"),
    ]
    out = ROOT / "ASSET_REQUIREMENTS.csv"
    headers = [
        "asset_name", "subject", "related_competencies", "asset_type",
        "existing_availability", "proposed_source", "licence_verification_status",
        "educational_purpose", "technical_requirements", "priority",
        "estimated_effort", "review_requirements",
    ]
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(headers)
        w.writerows(assets)


def write_subject_docs(core_rows, subj_stats, mapped_rows):
    by_subj_mapped = {}
    for m in mapped_rows:
        by_subj_mapped.setdefault(m["subject_code"], []).append(m)

    for code, meta in sorted(SUBJECT_META.items(), key=lambda kv: kv[1]["order"]):
        st = subj_stats[code]
        mrows = by_subj_mapped[code]
        cov_counts = Counter(m["existing_medved_coverage"] for m in mrows)
        pri_counts = Counter(m["implementation_priority"] for m in mrows)
        s3d_counts = Counter(m["suitability_3d"] for m in mrows)
        sim_counts = Counter(m["simulation_suitability"] for m in mrows)

        # Gather special flags
        cert_list = st["cert_rows"]
        p_no_cert = st["p_no_cert_rows"]
        aetcom_list = st["aetcom_rows"]
        blank_assess = [r["code_norm"] for r in core_rows if r["host_code"] == code and not r["assessment_methods"]]
        blank_tl = [r["code_norm"] for r in core_rows if r["host_code"] == code and not r["tl_methods"]]
        blank_core = [r["code_norm"] for r in core_rows if r["host_code"] == code and not r["core"]]
        truncated = [r["code_norm"] for r in core_rows if r["host_code"] == code and "UNCLEAR" in r["wording"]]

        # Top competencies table (all topics + key counts)
        topic_lines = []
        for t in st["topics"]:
            rng = f"`{t['sample_codes'][0]}`–`{t['sample_codes'][1]}`" if len(t["sample_codes"]) == 2 else ""
            decl = t["declared_competencies"]
            act = t["actual_count"]
            flag = " ⚠️" if decl.isdigit() and int(decl) != act else ""
            topic_lines.append(
                f"| {t['seq']} | p.{t['start_page']} (pr.{t['printed_page']}) | {t['topic']} | {rng} | {act}/{decl}{flag} | {t['core_y']}/{t['core_n']} | {t['sh_level_count']} | {t['cert_count']} | {t['aetcom_count']} |"
            )

        inbound_str = ", ".join(f"`{k}` ({v})" for k, v in st["inbound_integ"].items()) or "None"
        outbound_str = ", ".join(f"`{k}` ({v})" for k, v in st["outbound_integ"].items()) or "None"
        dom_str = ", ".join(f"`{k}`: {v}" for k, v in list(st["domains"].items())[:8])
        lvl_str = ", ".join(f"`{k}`: {v}" for k, v in st["levels"].items())
        tl_lines = "\n".join(f"- `{k or '(blank)'}` — **{v}** rows" for k, v in list(st["top_tl"].items())[:6])
        as_lines = "\n".join(f"- `{k or '(blank)'}` — **{v}** rows" for k, v in list(st["top_assess"].items())[:6])
        mod_lines = [f"- {m}" for m in meta["digital_modalities"]]

        # Domain learning outcomes summary (data-driven)
        cr = [r for r in core_rows if r["host_code"] == code]
        sample_outcomes = []
        for r in cr[:5]:
            sample_outcomes.append(f"- **`{r['code_norm']}`** (p.{r['page']}, `{r['domain']}`/`{r['level']}`/`{r['core'] or 'BLANK'}`): {r['wording'][:160].rstrip()}")
        if len(cr) > 10:
            for r in cr[-3:]:
                sample_outcomes.append(f"- **`{r['code_norm']}`** (p.{r['page']}, `{r['domain']}`/`{r['level']}`/`{r['core'] or 'BLANK'}`): {r['wording'][:160].rstrip()}")

        flags_md = []
        if cert_list:
            flags_md.append(f"- **Certifiable `P` rows (Col H non-NIL, {len(cert_list)})**: {', '.join('`'+c+'`' for c in cert_list)}")
        if p_no_cert:
            flags_md.append(f"- **Level `P` / `SH/P` WITHOUT Col H count ({len(p_no_cert)})** — verify against Table 11 / dept rules: {', '.join('`'+c+'`' for c in p_no_cert)}")
        if aetcom_list:
            flags_md.append(f"- **AETCOM-referenced rows ({len(aetcom_list)})**: {', '.join('`'+c+'`' for c in aetcom_list[:20])}{' …' if len(aetcom_list) > 20 else ''}")
        if blank_assess:
            flags_md.append(f"- **Blank Assessment in 2018 PDF ({len(blank_assess)})**: {', '.join('`'+c+'`' for c in blank_assess)}")
        if blank_tl:
            flags_md.append(f"- **Blank T-L in 2018 PDF ({len(blank_tl)})**: {', '.join('`'+c+'`' for c in blank_tl)}")
        if blank_core:
            flags_md.append(f"- **Blank Core in 2018 PDF ({len(blank_core)})**: {', '.join('`'+c+'`' for c in blank_core)}")
        if truncated:
            flags_md.append(f"- **Truncated/`UNCLEAR` in source PDF ({len(truncated)})**: {', '.join('`'+c+'`' for c in truncated)}")
        if not flags_md:
            flags_md.append("- No blank Core/T-L/Assessment cells or Col H certification rows flagged in the 2018 source table.")

        md = [
            f"# {st['name']} (`{code}`) — MBBS Implementation Blueprint",
            "",
            f"> **Source**: 2018 MCI/BoG CBME UG Curriculum, **{st['volume']}** (PDF core pp. {st['core_pages'][0]}–{st['core_pages'][1]}; integration pp. {st['integ_pages'][0]}–{st['integ_pages'][1] if st['integ_pages'] else '—'}). Note: distinguish from KUHS 2023 regulations (001) and newer NMC updates.",
            "",
            "## 1. Curriculum Overview",
            f"- **Subject Code**: `{code}` | **Volume**: {st['volume']}",
            f"- **Topics**: **{st['topic_count']}** | **Core Competencies**: **{st['core_count']}** (`Y`: {st['core_y']}, `N`: {st['core_n']}, Other/Blank: {st['core_other']})",
            f"- **Certifiable Procedures (Col H)**: **{len(cert_list)}** | **Level `P` without Col H count**: **{len(p_no_cert)}** | **AETCOM links**: **{len(aetcom_list)}**",
            f"- **Integration**: **{st['inbound_integ_total']}** rows hosted inside `{code}` | **{st['outbound_integ_total']}** `{code}` rows cross-listed in other subjects",
            f"- **Teaching hours / exam marks / pass criteria**: **NOT in the 2018 extracted PDF** (must be sourced from applicable NMC/KUHS regulations).",
            "",
            "## 2. Professional Phase",
            f"- **Approximate phase (planning reference only — NOT specified in PDF)**: {APPROX_PHASE[code]}.",
            "- **Edition handling**: Stored separately under `curriculum_edition = 'cbme-2018'`; never merged silently into KUHS `2023` (`learning/curriculum.py`).",
            "",
            f"## 3. Complete Topic Structure ({st['topic_count']} Topics)",
            "",
            "| # | Start PDF p. (pr.) | Topic | Code Range | Act/Decl | Core Y/N | `SH` | Cert | AETCOM |",
            "|---:|---|---|---|---:|---:|---:|---:|---:|",
            *topic_lines,
            "",
            "## 4. Competency Counts and References",
            f"- **Domains**: {dom_str}",
            f"- **Miller Levels**: {lvl_str}",
            "- **Top Teaching-Learning methods (verbatim column F)**:",
            tl_lines,
            "- **Top Assessment methods (verbatim column G)**:",
            as_lines,
            "- **Special Audit Flags**:",
            *flags_md,
            "",
            "## 5. Learning Outcomes (Representative Source Rows)",
            *sample_outcomes,
            f"- Full per-competency breakdown: see [COMPETENCY_MAPPING.csv](../COMPETENCY_MAPPING.csv) filtered by `subject_code={code}` ({len(mrows)} rows).",
            "",
            "## 6. Existing MEDVED Support",
            meta["existing_support"],
            "- **Mapped Coverage Breakdown**: " + ", ".join(f"`{k}`: {v}" for k, v in cov_counts.most_common()),
            "- **3D Suitability**: " + ", ".join(f"`{k}`: {v}" for k, v in s3d_counts.most_common()),
            "- **Simulation Suitability**: " + ", ".join(f"`{k}`: {v}" for k, v in sim_counts.most_common()),
            "",
            "## 7. Missing Features",
            meta["missing_features"],
            "",
            "## 8. Proposed Learning Experience",
            *mod_lines,
            "",
            "## 9. Required Lessons and Content",
            f"- Author structured micro-lessons grouped across the **{st['topic_count']}** topics, prioritizing **{st['core_y']}** Core (`Y`) competencies before **{st['core_n']}** Non-Core (`N`) items.",
            "- Pair each Core competency with: plain-language objective, concise core note, visual/interactive asset, formative quiz items (MCQ + structured SAQ where `KH`/`SH`), clinical/cross-subject correlate, and explicit source attribution.",
            "",
            "## 10. Required Interactive Components",
            *mod_lines[:3],
            "- Reuse core `learning/models.py` (`Lesson`, `Question`, `CourseResource`, `Simulation`) and extend only where subject pedagogy strictly requires specialized widgets (see [09_3D_AND_SIMULATION_STRATEGY.md](../09_3D_AND_SIMULATION_STRATEGY.md)).",
            "",
            "## 11. Required 3D Assets",
            f"- Competencies rated **High** 3D suitability: **{s3d_counts.get('High', 0)}** | **Medium**: **{s3d_counts.get('Medium', 0)}** | **Low/No**: **{s3d_counts.get('Low', 0) + s3d_counts.get('No', 0)}**.",
            "- See [ASSET_REQUIREMENTS.csv](../ASSET_REQUIREMENTS.csv) for licence verification, GLB/SVG specs, and lazy-loading targets. Do **not** force 3D onto non-spatial competencies.",
            "",
            "## 12. Required Simulations",
            f"- Competencies rated **High** simulation suitability: **{sim_counts.get('High', 0)}** | **Medium**: **{sim_counts.get('Medium', 0)}**.",
            "- Deliver case-based/procedural simulations via the existing graph-validated `Simulation` / `SimulationStep` / `SimulationChoice` engine (`learning/services/scoring.py`, `learning/services/simulations.py`), keeping all scenarios fictional and free of real patient data.",
            "",
            "## 13. Assessment Opportunities",
            "- Formative MCQs, structured keyword-rubric SAQs (`Question.TYPE_STRUCTURED`), image-based spotters/OSPE drills (Stage 8–9), simulation path debriefs, and revision prompts for missed objectives (`student_recommendations` in `learning/assistant.py`).",
            "- **Strict separation**: Digital lesson completion or quiz scores NEVER grant clinical certification, logbook sign-off, or university credit.",
            "",
            "## 14. Practical Learning Limitations",
            meta["physical_boundaries"],
            "",
            "## 15. Faculty Requirements",
            f"- Department SME review required for all **{st['core_count']}** mapped competencies before shifting link status from `draft` to `reviewed` (`CurriculumLink`).",
            "- Mandatory direct observation and institutional sign-off for all `P`, `SH` patient-facing, and AETCOM competencies.",
            "",
            "## 16. Student Progress Tracking",
            "- Track separately: **Viewed** (`LessonProgress`), **Lesson completed**, **Knowledge assessed** (`Attempt` snapshot), **Digital simulation completed** (`SimulationAttempt`), **Skill observed by faculty** (proposed Stage 14 `LogbookEntry`), and **Competency formally certified** (proposed dept-verified status).",
            "",
            "## 17. Integration with Other Subjects",
            f"- **Hosted inside `{code}` (Inbound, {st['inbound_integ_total']} rows)**: {inbound_str}",
            f"- **`{code}` cross-listed elsewhere (Outbound, {st['outbound_integ_total']} rows)**: {outbound_str}",
            "- Supports Harden's **Temporal Coordination (alignment)** as default, with case-based **Share/Correlate** sessions capped ≤20% of curriculum (2018 PDF p. 36).",
            "",
            "## 18. Technical Implementation Steps",
            f"1. Import `{code}` topics ({st['topic_count']}) & competencies ({st['core_count']}) via idempotent management command (`Stage 4`) under edition `cbme-2018`.",
            f"2. Register `{code}` integration cross-links ({st['inbound_integ_total']} inbound / {st['outbound_integ_total']} outbound) as non-owning M2M links (`CompetencyIntegration`).",
            "3. Expose subject & topic browse views extending `learning/kerala.py` patterns without breaking Nursing/BPT/MLT URLs.",
            f"4. Build/attach `{code}`-specific interactive components listed in Section 8–10.",
            "5. Seed small faculty-reviewed starter pack (`Core=Y` high-yield topics first) and verify permissions, offline fallback, and analytics.",
            "",
            "## 19. Content Creation Workload",
            f"- **Estimated Engineering Effort**: {meta['dev_weeks']} (shared components amortized across subjects).",
            f"- **Estimated Content Creation Effort**: {meta['content_weeks']} (includes SME authoring + QA + licence checks; assumes part-time faculty reviewers).",
            "",
            "## 20. Implementation Priority",
            f"- **Priority Tier**: **{meta['priority']}** | **Suggested Launch Rank**: {meta['pilot_rank']}",
            "- **Task Priority Distribution (rows)**: " + ", ".join(f"`{k}`: {v}" for k, v in sorted(pri_counts.items())),
            "",
            "## 21. Acceptance Criteria",
            f"- [ ] All **{st['core_count']}** `{code}` core competencies imported cleanly with exact source PDF page provenance and edition tag `cbme-2018`.",
            f"- [ ] All **{st['topic_count']}** topics render cleanly in student/faculty browse views with Core/Non-Core/Cert badges.",
            "- [ ] Every blank/truncated/non-standard source item is flagged visibly for faculty rather than silently guessed.",
            "- [ ] Digital activities never auto-certify any `P`-level or clinical skill competency.",
            "- [ ] Existing `learning/test_*.py` suite remains green with zero regressions to Nursing, BPT, or MLT.",
            "",
            "## 22. Source References",
            f"- 2018 CBME UG Curriculum PDF (`origin/curriculum-analysis`), {st['volume']}, core pp. {st['core_pages'][0]}–{st['core_pages'][1]}, integration pp. {st['integ_pages'][0]}–{st['integ_pages'][1] if st['integ_pages'] else '—'}.",
            f"- Batch QA verified in `check-log.md`; row-level mapping in [COMPETENCY_MAPPING.csv](../COMPETENCY_MAPPING.csv).",
            f"- Extracted machine-readable data: [analysis/subject_stats.json](../analysis/subject_stats.json), [analysis/core_competencies_full.json](../analysis/core_competencies_full.json).",
            "",
        ]
        out_path = SUBJECTS_DIR / f"{meta['order']:02d}_{code}_{meta['slug']}.md"
        out_path.write_text("\n".join(md), encoding="utf-8")


def main():
    core_rows = json.loads((ANALYSIS / "core_competencies_full.json").read_text(encoding="utf-8"))
    subj_stats = json.loads((ANALYSIS / "subject_stats.json").read_text(encoding="utf-8"))

    # 1. Source inventory
    write_source_inventory()

    # 2. Competency mapping CSV (all 2,947 rows)
    mapped = [classify_competency(r) for r in core_rows]
    csv_out = ROOT / "COMPETENCY_MAPPING.csv"
    fieldnames = list(mapped[0].keys())
    with csv_out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(mapped)

    # Save mapping summary stats for reports
    summary = {
        "total_mapped": len(mapped),
        "coverage": dict(Counter(m["existing_medved_coverage"] for m in mapped).most_common()),
        "priority": dict(Counter(m["implementation_priority"] for m in mapped).most_common()),
        "complexity": dict(Counter(m["implementation_complexity"] for m in mapped).most_common()),
        "suitability_3d": dict(Counter(m["suitability_3d"] for m in mapped).most_common()),
        "simulation_suitability": dict(Counter(m["simulation_suitability"] for m in mapped).most_common()),
        "quiz_suitability": dict(Counter(m["quiz_suitability"] for m in mapped).most_common()),
        "confidence": dict(Counter(m["confidence"] for m in mapped).most_common()),
        "distinct_recommendations": len(set(m["recommended_medved_feature"] for m in mapped)),
    }
    (ANALYSIS / "mapping_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    # 3. Asset requirements CSV
    write_asset_requirements()

    # 4. All 23 subject blueprints
    write_subject_docs(core_rows, subj_stats, mapped)

    print("GENERATED SUCCESSFULLY:")
    print(f"  COMPETENCY_MAPPING.csv: {len(mapped)} rows, {len(fieldnames)} cols, {summary['distinct_recommendations']} distinct recommendation patterns")
    print(f"  ASSET_REQUIREMENTS.csv: 24 asset entries")
    print(f"  subjects/*.md: {len(list(SUBJECTS_DIR.glob('*.md')))} subject docs")
    print("  Mapping Summary:", json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
