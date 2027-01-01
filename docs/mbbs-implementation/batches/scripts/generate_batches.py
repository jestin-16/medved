#!/usr/bin/env python3
"""Reproducible generator for MEDVED MBBS 35-batch execution packages.

Reads strictly from:
  - Pinned Git commit ba81f3b47e5b18d52f650210091ea06283251d2e (read-only `git show`)
  - Existing docs/mbbs-implementation/ analysis JSONs & CSVs (read-only)

Writes strictly under docs/mbbs-implementation/batches/:
  - Always regenerated (deterministic data):
      <stem>/manifest.json
      <stem>/parts/<part_id>.json
      INDEX.csv
      TASK_MAP.csv
  - Created if missing (human edits & progress preserved on re-run unless --force-authored):
      <stem>/PROMPT.md
      <stem>/EXECUTION.md
      SHARED.md
      STAGE12.md
      README.md
  - Merged safely (preserves human progress/status/notes/review state):
      STATE.json

Uses repository-relative paths only. Never modifies application code or DB.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
IMPL_ROOT = REPO_ROOT / "docs" / "mbbs-implementation"
ANALYSIS_DIR = IMPL_ROOT / "analysis"
BATCHES_ROOT = IMPL_ROOT / "batches"
PINNED_COMMIT = "ba81f3b47e5b18d52f650210091ea06283251d2e"
MAX_OWNING_PER_PART = 20
MAX_INTEG_PER_PART = 30

# Pilot slice (AN Planes, Orientation, Cross-sections & Thorax) — distinguished from Stage 12 remaining AN
AN_PILOT_CODES = {
    "AN1.1", "AN44.1", "AN51.1", "AN51.2", "AN55.1",
}
AN_PILOT_PREFIXES = ("AN21.", "AN22.", "AN23.", "AN24.", "AN25.")

SUBJECT_PHASE_TASK = {
    "AN": ("MBBS-053", "Stage 12 · Wave 2 (Remaining AN after pilot)"),
    "PY": ("MBBS-054", "Stage 12 · Wave 2 (Phase I)"),
    "BI": ("MBBS-054", "Stage 12 · Wave 2 (Phase I)"),
    "PA": ("MBBS-055", "Stage 12 · Wave 3 (Phase II)"),
    "PH": ("MBBS-055", "Stage 12 · Wave 3 (Phase II)"),
    "MI": ("MBBS-055", "Stage 12 · Wave 3 (Phase II)"),
    "IM": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "PE": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "SU": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "OG": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "CM": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "CT": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "OR": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "OP": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "DR": ("MBBS-056", "Stage 12 · Wave 4 (Phase III High-Yield)"),
    "FM": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "PS": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "EN": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "AS": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "PM": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "RD": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "RT": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
    "DE": ("MBBS-057", "Stage 12 · Wave 5 (Compact / Specialized)"),
}

SUBJECT_DOC_MAP = {
    "AN": "subjects/01_AN_human_anatomy.md",
    "PY": "subjects/02_PY_physiology.md",
    "BI": "subjects/03_BI_biochemistry.md",
    "PH": "subjects/04_PH_pharmacology.md",
    "PA": "subjects/05_PA_pathology.md",
    "MI": "subjects/06_MI_microbiology.md",
    "FM": "subjects/07_FM_forensic_medicine.md",
    "CM": "subjects/08_CM_community_medicine.md",
    "IM": "subjects/09_IM_general_medicine.md",
    "CT": "subjects/10_CT_respiratory_medicine.md",
    "PE": "subjects/11_PE_pediatrics.md",
    "PS": "subjects/12_PS_psychiatry.md",
    "DR": "subjects/13_DR_dermatology.md",
    "PM": "subjects/14_PM_pmr.md",
    "SU": "subjects/15_SU_general_surgery.md",
    "OP": "subjects/16_OP_ophthalmology.md",
    "EN": "subjects/17_EN_ent.md",
    "OG": "subjects/18_OG_obstetrics_gynaecology.md",
    "OR": "subjects/19_OR_orthopaedics.md",
    "AS": "subjects/20_AS_anaesthesiology.md",
    "RD": "subjects/21_RD_radiodiagnosis.md",
    "RT": "subjects/22_RT_radiotherapy.md",
    "DE": "subjects/23_DE_dentistry.md",
}

SUBJECT_NAMES = {
    "AN": "Human Anatomy",
    "PY": "Physiology",
    "BI": "Biochemistry",
    "PH": "Pharmacology",
    "PA": "Pathology",
    "MI": "Microbiology",
    "FM": "Forensic Medicine & Toxicology",
    "CM": "Community Medicine",
    "IM": "General Medicine",
    "CT": "Respiratory Medicine",
    "PE": "Pediatrics",
    "PS": "Psychiatry",
    "DR": "Dermatology, Venereology & Leprosy",
    "PM": "Physical Medicine & Rehabilitation",
    "SU": "General Surgery",
    "OP": "Ophthalmology",
    "EN": "Otorhinolaryngology (ENT)",
    "OG": "Obstetrics & Gynaecology",
    "OR": "Orthopaedics",
    "AS": "Anaesthesiology",
    "RD": "Radiodiagnosis",
    "RT": "Radiotherapy",
    "DE": "Dentistry",
}

# Known unresolved cross-list references (do NOT guess/rewrite normalized codes!)
UNRESOLVED_INTEG_CANDIDATES = {
    ("IM", 380, "BI1.26"): "No exact owning code 'BI1.26'. Wording matches candidate BI11.22 (p.131); DO NOT auto-replace pending faculty confirmation.",
    ("IM", 380, "BI1.27"): "No exact owning code 'BI1.27'. Wording matches candidate BI11.23 (p.131); DO NOT auto-replace pending faculty confirmation.",
    ("IM", 380, "BI1.28"): "No exact owning code 'BI1.28'. Wording matches candidate BI11.24 (p.131); DO NOT auto-replace pending faculty confirmation.",
    ("RD", 673, "AN541."): "No exact owning code 'AN541.'. Wording matches candidate AN54.1 (p.73); DO NOT auto-replace pending faculty confirmation.",
}

# Exact non-tabular part specifications for B01, B02, B14, B15, B27 (zero owning, zero integ)
NON_TABULAR_BATCHES = {
    "B01": [
        {
            "title": "Vol I cover, title, foreword, contributors, copyright & contents (pp. 1–11)",
            "pages": list(range(1, 12)),
            "kind": "policy_reference",
            "tasks": ["MBBS-005", "MBBS-013"],
            "prereqs": ["MBBS-004"],
            "action": "Verify edition metadata (2018, Reg No L-63913/2016, BoG/MCI), copyright notice, and Vol I/II/III table of contents for CurriculumEdition seed record.",
            "deliverable": "Verified edition metadata block & provenance note for `cbme-2018`.",
            "excerpt": "Title: COMPETENCY BASED UNDERGRADUATE CURRICULUM FOR THE INDIAN MEDICAL GRADUATE (2018). Copyright L-63913/2016. BoG in Supersession of MCI. Note: reproducing any part requires prior written permission.",
        },
        {
            "title": "Preamble & GMR 2018 global IMG competencies (Clauses 2–3.3.3, pp. 12–20)",
            "pages": list(range(12, 21)),
            "kind": "policy_reference",
            "tasks": ["MBBS-005", "MBBS-009"],
            "prereqs": ["B01-01"],
            "action": "Review IMG Roles (Clinician, Leader, Communicator, Lifelong Learner, Professional), AETCOM/Foundation Course/Electives references, and Table 11 external-document gap.",
            "deliverable": "Global-role reference note + external-document gap checklist (Table 11, AETCOM, GMR 1997).",
            "excerpt": "Clauses 2 & 3 only; NO hours, phase durations, postings, or exam marks exist here. References missing external documents: Table 11 (p.18), AETCOM booklet (pp.4,13), GMR 1997 (p.12).",
        },
    ],
    "B02": [
        {
            "title": "End of IMG competencies & Section 2 subject-wise count tables (pp. 21–25)",
            "pages": list(range(21, 26)),
            "kind": "policy_reference",
            "tasks": ["MBBS-005", "MBBS-015"],
            "prereqs": ["B01-02"],
            "action": "Verify stated totals (412 topics, 2,949 outcomes: Pre/Para 167/1118, Med & Allied 129/1299, Surg & Allied 116/532) against importer dry-run assertions (−2 genuine gaps PA22.3, SU26.2).",
            "deliverable": "Importer checksum/count assertion table matching PDF pp. 23–25.",
            "excerpt": "Clauses 3.3.4, 3.4, 3.5 conclude IMG roles. Section 2 states 23 subjects, 412 topics, 2,949 stated outcomes.",
        },
        {
            "title": "Section 3 alignment, integration diagrams & Harden Figure 1 (pp. 26–37)",
            "pages": list(range(26, 38)),
            "kind": "policy_reference",
            "tasks": ["MBBS-005", "MBBS-021"],
            "prereqs": ["B02-01"],
            "action": "Verify Competency table schema (Cols A–J), ABCD objective derivation, and Harden integration rules (alignment default; Share/Correlate ≤20% of curriculum; subject-based assessment).",
            "deliverable": "Integration policy note for `CompetencyIntegration` UI wording and external `document on integration` gap.",
            "excerpt": "Temporal coordination (alignment) is primary; Share/Correlate not to exceed 20% of total curriculum (p.36). Fig. 1 adapted from Harden R Med Edu 2000; 34: 551 (p.37). Illustrative PA42*/MI2* rows are NOT curriculum competencies.",
        },
        {
            "title": "Definitions, action verbs, DOAP, Core/Non-Core & Miller levels (pp. 38–40)",
            "pages": list(range(38, 41)),
            "kind": "policy_reference",
            "tasks": ["MBBS-008", "MBBS-010"],
            "prereqs": ["B02-02"],
            "action": "Lock canonical domain (`K/S/A/C`), level (`K/KH/S/SH/P`), Core (`Y/N`), DOAP, and certification-semantics glossary for UI tooltips and `CompetencyProgress` disclaimers.",
            "deliverable": "Glossary config/constants + UI tooltip text noting verbatim `P` wording quirk on pp. 30 & 40.",
            "excerpt": "Core=necessary; Non-Core=optional/desirable. Verbatim quirk: pp.30 & 40 define P as 'When done independently under supervision a pre-specified number of times'.",
        },
    ],
    "B14": [
        {
            "title": "Vol I contributing subject experts (pp. 261–263) & Vol II cover/front matter dup check (pp. 264–280)",
            "pages": list(range(261, 281)),
            "kind": "repeated_and_experts",
            "tasks": ["MBBS-004"],
            "prereqs": ["B01-01"],
            "action": "Confirm pp. 265–280 duplicate Vol I pp. 2–17 (no new competencies/rules to import). Record Vol I experts tail (pp. 261–263) and Vol II cover divider (p. 264) in provenance metadata only.",
            "deliverable": "Provenance confirmation — zero duplicate Edition/Competency rows imported.",
            "excerpt": "pp.261–263: Vol I Experts (cont.). p.264: VOLUME-II (2018) cover. pp.265–280: SHA-256 & pixel-identical repeated Vol I front matter.",
        },
    ],
    "B15": [
        {
            "title": "Vol II repeated front matter verification (pp. 281–300)",
            "pages": list(range(281, 301)),
            "kind": "repeated_front_matter",
            "tasks": ["MBBS-004"],
            "prereqs": ["B14-01"],
            "action": "Confirm all 20 pages duplicate Vol I pp. 18–37 identically (no new competencies/rules). Record skip-on-import disposition.",
            "deliverable": "Provenance confirmation — skip duplicate import for pp. 281–300.",
            "excerpt": "20/20 pages verified identical text & rendered pixels to Vol I pp. 18–37.",
        },
    ],
    "B27": [
        {
            "title": "Vol III repeated front matter verification (pp. 521–540)",
            "pages": list(range(521, 541)),
            "kind": "repeated_front_matter",
            "tasks": ["MBBS-004"],
            "prereqs": ["B02-03"],
            "action": "Confirm all 20 pages duplicate Vol I pp. 11–30 identically (no new competencies/rules). Record skip-on-import disposition.",
            "deliverable": "Provenance confirmation — skip duplicate import for pp. 521–540.",
            "excerpt": "20/20 pages verified identical text & rendered pixels to Vol I pp. 11–30.",
        },
    ],
}

SPECIAL_PAGE_NOTES = {
    41: "Volume I divider page",
    42: "Human Anatomy (AN) divider page",
    93: "Physiology (PY) divider page",
    121: "Biochemistry (BI) divider page",
    139: "Pharmacology (PH) divider page",
    164: "Pathology (PA) divider page",
    209: "Microbiology (MI) divider page",
    233: "Forensic Medicine & Toxicology (FM) divider page",
    258: "Vol I contributing subject Experts (1/6)",
    259: "Vol I contributing subject Experts (2/6)",
    260: "Vol I contributing subject Experts (3/6)",
    261: "Vol I contributing subject Experts (4/6)",
    262: "Vol I contributing subject Experts (5/6)",
    263: "Vol I contributing subject Experts (6/6)",
    264: "Volume II cover",
    304: "Volume II divider page",
    305: "Community Medicine (CM) divider page",
    325: "General Medicine (IM) divider page",
    409: "Respiratory Medicine (CT) divider page",
    417: "Pediatrics (PE) divider page",
    470: "Psychiatry (PS) divider page",
    487: "Dermatology, Venereology & Leprosy (DR) divider page",
    498: "Physical Medicine & Rehabilitation (PM) divider page",
    505: "Vol II contributing subject Experts (1/6)",
    506: "Vol II contributing subject Experts (2/6)",
    507: "Vol II contributing subject Experts (3/6)",
    508: "Vol II contributing subject Experts (4/6)",
    509: "Vol II contributing subject Experts (5/6)",
    510: "Vol II contributing subject Experts (6/6)",
    511: "Volume III cover",
    551: "Volume III divider page",
    552: "General Surgery (SU) divider page",
    590: "Ophthalmology (OP) divider page",
    600: "Otorhinolaryngology (EN) divider page",
    614: "Obstetrics & Gynaecology (OG) divider page",
    615: "BLANK PAGE (0 text, 0 images, no printed page number — disposition: confirm blank & skip)",
    644: "Orthopaedics (OR) divider page",
    660: "Anaesthesiology (AS) divider page",
    670: "Radiodiagnosis (RD) divider page",
    677: "Radiotherapy (RT) divider page",
    681: "Dentistry (DE) divider page",
    685: "Vol III contributing subject Experts (1/6)",
    686: "Vol III contributing subject Experts (2/6)",
    687: "Vol III contributing subject Experts (3/6)",
    688: "Vol III contributing subject Experts (4/6)",
    689: "Vol III contributing subject Experts (5/6)",
    690: "Vol III contributing subject Experts (6/6)",
}


def is_an_pilot(code: str) -> bool:
    return code in AN_PILOT_CODES or code.startswith(AN_PILOT_PREFIXES)


def batch_meta(bnum: int) -> tuple[str, int, int, str]:
    lo = (bnum - 1) * 20 + 1
    hi = min(bnum * 20, 690)
    return f"B{bnum:02d}", lo, hi, f"pages-{lo:03d}-{hi:03d}"


def page_to_batch_id(page: int) -> str:
    return f"B{((page - 1) // 20) + 1:02d}"


def page_to_stem(page: int) -> str:
    bnum = ((page - 1) // 20) + 1
    _, lo, hi, stem = batch_meta(bnum)
    return stem


def verify_pinned_commit() -> tuple[str, bool]:
    branch_sha = subprocess.check_output(
        ["git", "rev-parse", "origin/curriculum-analysis"], cwd=REPO_ROOT
    ).decode().strip()
    subprocess.check_output(["git", "cat-file", "-e", f"{PINNED_COMMIT}^{{commit}}"], cwd=REPO_ROOT)
    return branch_sha, (branch_sha == PINNED_COMMIT)


def load_sources():
    core = json.loads((ANALYSIS_DIR / "core_competencies_full.json").read_text(encoding="utf-8"))
    integ = json.loads((ANALYSIS_DIR / "integration_rows_full.json").read_text(encoding="utf-8"))
    topics = json.loads((ANALYSIS_DIR / "topics_full.json").read_text(encoding="utf-8"))
    pages_idx = json.loads((ANALYSIS_DIR / "pages_index.json").read_text(encoding="utf-8"))
    with (IMPL_ROOT / "COMPETENCY_MAPPING.csv").open(newline="", encoding="utf-8") as f:
        mapping = {r["competency_code"]: r for r in csv.DictReader(f)}
    with (IMPL_ROOT / "IMPLEMENTATION_TASKS.csv").open(newline="", encoding="utf-8") as f:
        tasks = list(csv.DictReader(f))
    with (IMPL_ROOT / "FEATURE_MATRIX.csv").open(newline="", encoding="utf-8") as f:
        features = list(csv.DictReader(f))
    with (IMPL_ROOT / "ASSET_REQUIREMENTS.csv").open(newline="", encoding="utf-8") as f:
        assets = list(csv.DictReader(f))
    return core, integ, topics, pages_idx, mapping, tasks, features, assets


def select_features_for_subject(subj: str, has_3d: bool, has_cert: bool, has_aetcom: bool) -> list[str]:
    ids = ["F-01", "F-02", "F-04", "F-05", "F-06", "F-15", "F-20", "F-24"]
    if has_3d:
        ids.extend(["F-07", "F-08"])
    if subj in ("OG", "EN", "OP"):
        ids.append("F-09")
    if subj in ("PA", "DR", "RD", "OP", "EN", "DE", "MI"):
        ids.append("F-10")
    if subj in ("PA", "MI"):
        ids.append("F-11")
    if subj in ("PY", "IM", "CT"):
        ids.append("F-12")
    if subj == "BI":
        ids.append("F-13")
    if subj in ("PE", "OG", "CM", "SU", "EN"):
        ids.append("F-14")
    if subj in ("IM", "PE", "SU", "OG", "CT", "PS", "DR", "OR", "AS", "FM", "PH"):
        ids.append("F-17")
    if subj in ("PH", "FM") or has_aetcom:
        ids.append("F-18")
    if has_cert or has_aetcom or subj == "CM":
        ids.append("F-19")
    return sorted(set(ids))


def select_assets_for_part(subj: str, recs: list[dict]) -> list[str]:
    """Return short asset labels relevant to a part (zero global dumps)."""
    txt = " ".join((r.get("wording", "") + " " + r.get("topic_clean", "")).lower() for r in recs)
    out = []
    if subj == "AN":
        out.append("BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)")
        if re.search(r"plane|transpyloric|section|surface mark", txt):
            out.append("Anatomical Planes & Directional Overlay Shader/Meshes")
        if "surface mark" in txt:
            out.append("Surface-Marking Anatomical Templates (Thorax, Abdomen, Limbs)")
        if re.search(r"histolog|epithel|slide|microscop", txt):
            out.append("Histology Virtual Slide Collection (Normal — Phase I)")
        if re.search(r"embryolog|week|gametogen|placenta|fetal", txt):
            out.append("Embryology Developmental Sequence Animations (Weeks 1–8 & Organs)")
        if re.search(r"pelvis|uterus|ovary|perineum", txt):
            out.append("Female Pelvic Assembly (Ovary, Fallopian Tube, Bladder, Rectum, Pelvis)")
        if re.search(r"radiograph|x-ray|x ray|\bct\b|\bmri\b|section", txt):
            out.append("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)")
    elif subj == "PY":
        out.append("Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)")
        if "ecg" in txt:
            out.append("12-Lead ECG Teaching Trace Library")
        if "heart" in txt or "lung" in txt or "breath" in txt:
            out.append("Heart & Lung Auscultation Audio Pack")
    elif subj == "BI":
        out.append("Metabolic & Molecular Pathway Interactive Diagrams")
    elif subj == "PA":
        out.append("Histopathology & Gross Specimen Photo Gallery")
    elif subj == "MI":
        out.append("Microbiology Stain & Morphology Atlas (Gram, ZN, Stool, Fungal)")
    elif subj == "IM":
        out.append("Virtual Clinical Case Pack (Fictional Patients Across Specialties)")
        if "ecg" in txt:
            out.append("12-Lead ECG Teaching Trace Library")
        if re.search(r"murmur|crackle|wheeze|auscultat", txt):
            out.append("Heart & Lung Auscultation Audio Pack")
        if re.search(r"x-ray|cxr|\bct\b|\bmri\b|radiograph", txt):
            out.append("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)")
    elif subj == "CT":
        out.append("Physiology Dynamic Graphs & Loops (Wiggers, PV, Spirometry, O2-Hb, AP)")
        out.append("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)")
    elif subj == "PE":
        out.append("Pediatric / Newborn Reference Organ Diagrams")
        if re.search(r"growth|bmi|anthropometr", txt):
            out.append("WHO/IAP Growth Chart & Partograph Interactive Templates")
    elif subj == "OG":
        out.append("HuBMAP Female Uterus v1.1 (VH_F_Uterus.glb + crosswalk.csv)")
        if "partograph" in txt or "labour" in txt or "delivery" in txt:
            out.append("WHO/IAP Growth Chart & Partograph Interactive Templates")
    elif subj == "DR":
        out.append("Dermatology Diverse-Skin-Tone Clinical Photo Atlas")
    elif subj == "RD":
        out.append("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)")
    elif subj in ("OP", "EN"):
        out.append("Ophthalmology Fundus & ENT Otoscopy Photo Packs")
        if subj == "EN":
            out.append("3D Inner Ear, Middle Ear & Larynx Detailed Models")
    elif subj in ("SU", "AS"):
        out.append("Surgical Instrument, Suture & Airway Device Visual Library")
    elif subj == "OR":
        out.append("BodyParts3D Full Distribution (2,234 meshes, 3,432 FMA concepts)")
        out.append("Radiology Teaching Set (CXR, MSK X-ray, Skull/PNS, CT T8/T10/L1/Head)")
    if any(r.get("cert_required", "").strip() and r.get("cert_required", "").strip().upper() not in ("NIL", "NONE", "-", "N/A") for r in recs):
        out.append("DOAP / OSCE / AETCOM Pre-Lab & Logbook Checklists")
    return sorted(set(out))


def build_parts_for_batch(
    bid: str,
    lo: int,
    hi: int,
    stem: str,
    core_rows: list[dict],
    integ_rows: list[dict],
    topics_rows: list[dict],
    mapping: dict[str, dict],
    owner_lookup: dict[str, tuple[str, int, str]],
) -> tuple[list[dict], list[dict]]:
    """Return (parts_list, page_dispositions_notes)."""
    parts = []
    if bid in NON_TABULAR_BATCHES:
        for idx, spec in enumerate(NON_TABULAR_BATCHES[bid], start=1):
            pid = f"{bid}-{idx:02d}"
            parts.append({
                "part_id": pid,
                "batch_id": bid,
                "source_stem": stem,
                "source_revision": PINNED_COMMIT,
                "kind": spec["kind"],
                "title": spec["title"],
                "subjects": [],
                "pages": spec["pages"],
                "page_range": f"{min(spec['pages'])}–{max(spec['pages'])}",
                "owning_count": 0,
                "integration_count": 0,
                "topic_starts": [],
                "is_pilot_slice": False,
                "parent_task_ids": spec["tasks"],
                "prerequisites": spec["prereqs"],
                "feature_ids": ["F-01", "F-24"] if bid == "B01" else (["F-02", "F-05"] if bid == "B02" else ["F-02"]),
                "asset_refs": [],
                "review_flags": [],
                "local_excerpt": spec["excerpt"],
                "action_summary": spec["action"],
                "deliverable": spec["deliverable"],
                "owning_records": [],
                "integration_records": [],
                "unresolved_references": [],
                "continuations": {"from_prev": None, "to_next": None},
            })
        return parts, []

    # Group owning rows by (host_code, topic_seq) preserving source order
    core_groups: list[tuple[str, int | None, str, list[dict]]] = []
    group_map: dict[tuple[str, int | None], list[dict]] = {}
    group_meta: dict[tuple[str, int | None], str] = {}
    for r in sorted(core_rows, key=lambda x: (x["page"], x["host_code"], x["topic_seq"] or 0)):
        key = (r["host_code"], r["topic_seq"])
        if key not in group_map:
            group_map[key] = []
            group_meta[key] = r["topic_clean"]
            core_groups.append((r["host_code"], r["topic_seq"], r["topic_clean"], group_map[key]))
        group_map[key].append(r)

    # Pack consecutive same-subject topics into parts <= MAX_OWNING_PER_PART,
    # splitting any single topic > MAX_OWNING_PER_PART cleanly at boundary
    pidx = 0
    cur_subj = None
    cur_recs: list[dict] = []
    cur_topics: list[str] = []

    # Keep pilot IDs stable. Append the expansion subsets after the original parts.
    deferred = []

    def flush_owning(cont_from: str | None = None, cont_to_flag: bool = False):
        nonlocal pidx, cur_recs, cur_topics, cur_subj
        if not cur_recs:
            return
        if cur_subj == "AN":
            pilot = [r for r in cur_recs if is_an_pilot(r["code_norm"])]
            if pilot and len(pilot) < len(cur_recs):
                deferred.append([r for r in cur_recs if not is_an_pilot(r["code_norm"])])
                cur_recs = pilot
                cur_topics = [r["topic_clean"] for r in pilot]
        pidx += 1
        pid = f"{bid}-{pidx:02d}"
        pages = sorted({r["page"] for r in cur_recs})
        t_starts = [
            {"host": t["host_code"], "seq": t["topic_seq"], "topic": t["topic"], "page": t["start_page"]}
            for t in topics_rows
            if t["host_code"] == cur_subj
            and any(r["topic_seq"] == t["topic_seq"] for r in cur_recs)
            and (lo <= t["start_page"] <= hi)
        ]
        # Avoid double-listing topic starts when a single topic splits across parts:
        # list topic start only on the FIRST part containing that topic in this batch.
        seen_ts = {ts["seq"] for p in parts if p["subjects"] == [cur_subj] for ts in p["topic_starts"]}
        t_starts = [ts for ts in t_starts if ts["seq"] not in seen_ts]

        enriched = []
        flags = set()
        has_3d = has_cert = has_aetcom = False
        pilot_hits = 0
        for r in cur_recs:
            m = mapping[r["code_norm"]]
            r_flags = []
            if m["notes"]:
                for chunk in m["notes"].split(" | "):
                    tag = chunk.split(":", 1)[0].strip()
                    if tag:
                        r_flags.append(tag)
                        flags.add(tag)
            if m["suitability_3d"] in ("High", "Medium"):
                has_3d = True
            if r["cert_required"].strip() and r["cert_required"].strip().upper() not in ("NIL", "NONE", "-", "N/A"):
                has_cert = True
                flags.add("CERT_COL_H")
            if r["aetcom_ref"]:
                has_aetcom = True
                flags.add("AETCOM_LINKED")
            if cur_subj == "AN" and is_an_pilot(r["code_norm"]):
                pilot_hits += 1
            enriched.append({
                "code_norm": r["code_norm"],
                "code_raw": r["code_raw"],
                "subject": r["host_code"],
                "topic_seq": r["topic_seq"],
                "topic": r["topic_clean"],
                "pdf_page": r["page"],
                "printed_page": r["printed_page"],
                "wording": r["wording"],
                "domain": r["domain"],
                "level": r["level"],
                "core_source_field": r["core"],
                "ownership": "owner",
                "tl_methods": r["tl_methods"],
                "assessment_methods": r["assessment_methods"],
                "cert_required_col_h": r["cert_required"],
                "vertical_integration": r["vertical_integration"],
                "horizontal_integration": r["horizontal_integration"],
                "aetcom_referenced": r["aetcom_ref"],
                "existing_medved_coverage": m["existing_medved_coverage"],
                "existing_content_reference": m["existing_content_reference"],
                "practical_training_req": m["practical_training_req"],
                "faculty_supervision_req": m["faculty_supervision_req"],
                "required_educational_assets": m["required_educational_assets"],
                "recommended_medved_feature": m["recommended_medved_feature"],
                "recommended_learning_format": m["recommended_learning_format"],
                "suitability_3d": m["suitability_3d"],
                "simulation_suitability": m["simulation_suitability"],
                "quiz_suitability": m["quiz_suitability"],
                "priority": m["implementation_priority"],
                "complexity": m["implementation_complexity"],
                "confidence": m["confidence"],
                "flags": r_flags,
            })

        is_pilot = pilot_hits > 0
        s12_task, s12_label = SUBJECT_PHASE_TASK[cur_subj]
        parent_tasks = ["MBBS-028", "MBBS-029", "MBBS-030", "MBBS-031"] if is_pilot else [s12_task]
        prereqs = ["S4-IMPORT", "S5-NAV"] if is_pilot else ["S4-IMPORT", "S5-NAV", "S11-FACULTY"]
        if is_pilot:
            prereqs.append("MBBS-028")
        else:
            prereqs.extend({
                "MBBS-053": ["S7-AN-PILOT", "MBBS-033"],
                "MBBS-054": ["MBBS-036", "MBBS-038"],
                "MBBS-055": ["MBBS-037", "MBBS-043"],
                "MBBS-056": ["MBBS-039", "MBBS-044"],
                "MBBS-057": ["MBBS-056"],
            }[s12_task])
        if has_cert:
            parent_tasks.append("MBBS-061")
        if has_aetcom:
            parent_tasks.append("MBBS-060")
        if cur_subj == "IM" and any(r["simulation_suitability"] == "High" for r in enriched):
            parent_tasks.append("MBBS-059")

        unique_topics = list(dict.fromkeys(cur_topics))
        topic_label = unique_topics[0] if len(unique_topics) == 1 else f"{unique_topics[0]} … (+{len(unique_topics)-1} topic(s))"
        if len(topic_label) > 90:
            topic_label = topic_label[:87] + "…"
        count_label = "1 row" if len(enriched) == 1 else f"{len(enriched)} rows"
        title = f"{cur_subj} owning: {topic_label} ({count_label})"
        if cont_from:
            title += " [cont.]"

        parts.append({
            "part_id": pid,
            "batch_id": bid,
            "source_stem": stem,
            "source_revision": PINNED_COMMIT,
            "kind": "owning_competencies",
            "title": title,
            "subjects": [cur_subj],
            "pages": pages,
            "page_range": f"{min(pages)}–{max(pages)}",
            "owning_count": len(enriched),
            "integration_count": 0,
            "topic_starts": t_starts,
            "is_pilot_slice": is_pilot,
            "pilot_code_count": pilot_hits,
            "stage12_bucket": None if (is_pilot and pilot_hits == len(enriched)) else s12_label,
            "parent_task_ids": sorted(set(parent_tasks)),
            "prerequisites": prereqs,
            "feature_ids": sorted(set(select_features_for_subject(cur_subj, has_3d, has_cert, has_aetcom))
                                  | ({"F-11"} if cur_subj == "AN" and any(re.search(r"histolog|epithel|slide|microscop", r["wording"], re.I) for r in enriched) else set())
                                  | ({"F-09"} if cur_subj == "AN" and any("pelvi" in r["wording"].lower() for r in enriched) else set())),
            "asset_refs": select_assets_for_part(cur_subj, cur_recs),
            "subject_blueprint": SUBJECT_DOC_MAP[cur_subj],
            "review_flags": sorted(flags),
            "owning_records": enriched,
            "integration_records": [],
            "unresolved_references": [],
            "continuations": {"from_prev_part": cont_from, "continues_to_next_part": cont_to_flag},
        })
        cur_recs = []
        cur_topics = []

    for subj, tseq, tname, recs in core_groups:
        if cur_subj is not None and subj != cur_subj:
            flush_owning()
        cur_subj = subj
        if len(recs) <= MAX_OWNING_PER_PART:
            if cur_recs and len(cur_recs) + len(recs) > MAX_OWNING_PER_PART:
                flush_owning()
            cur_recs.extend(recs)
            cur_topics.append(tname)
        else:
            # Flush any pending smaller topics first so the large topic splits cleanly
            if cur_recs:
                flush_owning()
            prev_pid = None
            for offset in range(0, len(recs), MAX_OWNING_PER_PART):
                chunk = recs[offset: offset + MAX_OWNING_PER_PART]
                is_last = (offset + MAX_OWNING_PER_PART >= len(recs))
                cur_subj = subj
                cur_recs = chunk
                cur_topics = [tname]
                flush_owning(cont_from=prev_pid, cont_to_flag=not is_last)
                prev_pid = parts[-1]["part_id"]
    flush_owning()

    for remaining in deferred:
        cur_subj = "AN"
        cur_recs = remaining
        cur_topics = [r["topic_clean"] for r in remaining]
        flush_owning()

    # Now group integration cross-listings by host_code and chunk <= MAX_INTEG_PER_PART
    integ_by_host: dict[str, list[dict]] = defaultdict(list)
    for r in sorted(integ_rows, key=lambda x: (x["page"], x["host_code"], x["code_norm"])):
        integ_by_host[r["host_code"]].append(r)

    # Track IM6.13 duplicate occurrences explicitly on MI p. 226
    im613_seen = 0
    for host in sorted(integ_by_host):
        rows = integ_by_host[host]
        prev_pid = None
        for offset in range(0, len(rows), MAX_INTEG_PER_PART):
            chunk = rows[offset: offset + MAX_INTEG_PER_PART]
            is_last = (offset + MAX_INTEG_PER_PART >= len(rows))
            pidx += 1
            pid = f"{bid}-{pidx:02d}"
            pages = sorted({r["page"] for r in chunk})
            i_recs = []
            unresolved = []
            flags = set()
            for r in chunk:
                cn = r["code_norm"]
                raw = r["code_raw"]
                owner = owner_lookup.get(cn)
                item_flags = []
                cand_note = UNRESOLVED_INTEG_CANDIDATES.get((host, r["page"], cn))
                if host == "MI" and r["page"] == 226 and cn == "IM6.13":
                    im613_seen += 1
                    item_flags.append(f"SOURCE_DUP_IM6_13_OCC_{im613_seen}")
                    flags.add("SOURCE_DUP_IM6_13")
                    if im613_seen == 2:
                        item_flags.append("AUDIT_ONLY_SECOND_OCCURRENCE")
                if owner is None:
                    item_flags.append("UNRESOLVED_OWNER_CODE")
                    flags.add("UNRESOLVED_OWNER_CODE")
                    unresolved.append({
                        "host_subject": host,
                        "pdf_page": r["page"],
                        "code_raw": raw,
                        "code_norm": cn,
                        "reason": cand_note or "No exact owning code in extracted core dataset; do not auto-guess.",
                    })
                i_recs.append({
                    "host_subject": host,
                    "source_prefix": r["source_prefix"],
                    "code_norm": cn,
                    "code_raw": raw,
                    "pdf_page": r["page"],
                    "printed_page": r["printed_page"],
                    "ownership": "cross_listing_non_owning",
                    "owner_location": (
                        {"batch_id": owner[0], "pdf_page": owner[1], "subject": owner[2]}
                        if owner else None
                    ),
                    "wording": r["wording"],
                    "tl_methods": r["tl_methods"],
                    "assessment_methods": r["assessment_methods"],
                    "cert_required_col_h": r["cert_required"],
                    "domain": r["domain"],
                    "level": r["level"],
                    "core_source_field": r["core"],
                    "vertical_integration": r["vertical_integration"],
                    "horizontal_integration": r["horizontal_integration"],
                    "flags": item_flags,
                    "effective_relationship": (
                        "unresolved_hold" if owner is None
                        else ("audit_only_duplicate" if "AUDIT_ONLY_SECOND_OCCURRENCE" in item_flags else "create_link")
                    ),
                })

            parts.append({
                "part_id": pid,
                "batch_id": bid,
                "source_stem": stem,
                "source_revision": PINNED_COMMIT,
                "kind": "integration_cross_listings",
                "title": f"{host} integration links ({len(i_recs)} cross-listings, pp. {min(pages)}–{max(pages)})",
                "subjects": [host],
                "pages": pages,
                "page_range": f"{min(pages)}–{max(pages)}",
                "owning_count": 0,
                "integration_count": len(i_recs),
                "topic_starts": [],
                "is_pilot_slice": False,
                "parent_task_ids": ["MBBS-016", "MBBS-021"],
                "prerequisites": ["S4-IMPORT", "S5-NAV"],
                "feature_ids": ["F-02", "F-05"],
                "asset_refs": [],
                "subject_blueprint": SUBJECT_DOC_MAP[host],
                "review_flags": sorted(flags),
                "owning_records": [],
                "integration_records": i_recs,
                "unresolved_references": unresolved,
                "continuations": {"from_prev_part": prev_pid, "continues_to_next_part": not is_last},
            })
            prev_pid = pid

    return parts, []


def render_prompt_md(bid: str, stem: str, lo: int, hi: int, subjects: list[str], parts: list[dict], first_part: str) -> str:
    subj_str = ", ".join(f"`{s}` ({SUBJECT_NAMES[s]})" for s in subjects) if subjects else "Front matter / policy / repeated / experts (no subject rows)"
    own_tot = sum(p["owning_count"] for p in parts)
    int_tot = sum(p["integration_count"] for p in parts)
    scopes = []
    for p in parts:
        track = "Pilot" if p["is_pilot_slice"] else (
            "Expansion" if p["owning_count"] else "Cross-links" if p["integration_count"] else "Source review"
        )
        scopes.append(f'{p["part_id"]} | {track} | {p["title"]} | {", ".join(p["prerequisites"])}')
    guide = "\n".join(scopes)
    pilot_rule = (
        "   - For pilot work follow docs/mbbs-implementation/prompts/03_stage_07_anatomy_pilot.md. "
        "Respect the requested pass (029 lesson, 030 assessment, 031 seed checks). Never close all passes from one."
        if any(p["is_pilot_slice"] for p in parts)
        else "   - Check part prerequisites individually. A batch-level status does not prove a part is ready."
    )
    return f"""# {bid} — Implementation Prompt (`notes/{stem}.md`, PDF pp. {lo}–{hi})

> Future implementation only. Use the requested part ID. A planning or review request never starts implementation.

```text
You are working on MEDVED MBBS batch {bid} ({stem}, PDF pp. {lo}–{hi}).
Source revision: {PINNED_COMMIT} (origin/curriculum-analysis).
Subjects in this batch: {subj_str}
Batch totals: {own_tot} owning rows, {int_tot} cross-listings, {len(parts)} part(s).

Part | Work | Deliverable | Required evidence
{guide}

1. Check git status and read only the matching entries in batches/STATE.json under
   docs/mbbs-implementation/. Respect local edits. Use the requested part or, if
   unspecified, the first pending part in the requested track with verified gates.
   Never substitute a different part for a blocked explicit ID. If no part is
   ready, report the missing evidence. No edits in review mode.
2. Read ONLY:
   - docs/mbbs-implementation/batches/{stem}/parts/<PART_ID>.json
   - That part's section in docs/mbbs-implementation/batches/{stem}/EXECUTION.md
   - docs/mbbs-implementation/batches/SHARED.md (only to verify listed prerequisite IDs against the live repo)
   - The specific target code/templates listed for that part
   - Optional short source check via: git show {PINNED_COMMIT}:notes/{stem}.md (only if verifying wording)
   DO NOT load other batches, the full 690-page curriculum, or global dumps
   (do not read competencies.csv, COMPETENCY_MAPPING.csv, or analysis/core_competencies_full.json).
3. Before making ANY edit, verify prerequisites exist and pass in the live workspace.
   If a prerequisite is missing, STOP immediately and report:
   - Blocked part ID
   - Missing stage (SHARED.md), exact task (TASK_MAP.csv), or upstream part and owner
   - Exact command/prompt needed to unblock it
4. Execute ONLY that single part when requested. Use the exact JSON row list, never
   a numeric code range. Keep existing data and use isolated test fixtures.
{pilot_rule}
   - Owning rows: inspect existing_content_reference and confirm access and relevance.
     Draft content by topic, tie each activity to codes and pages, explain feedback
     and supply a text alternative. Log non-core and held items individually.
   - Cross-links: test imported links against owner_location, preserving raw rows.
     Reference-only parts require documentation evidence and no application edits.
   - Treat asset and feature lists as candidates. Do not rebuild shared services,
     publish drafts, grant approvals or modify a live database in a batch.
   - Preserve programme/edition boundaries (cbme-2018 vs kuhs-mbbs-2023 / nursing-2021 / bpt-2024 / mlt-2024).
   - Never treat digital completion as clinical certification or university credit.
   - Never guess or overwrite unresolved source codes (IM6.13 dup, BI1.26–BI1.28, AN541., PS5.2, PS19.2).
   - Distinguish engineering changes, content authoring drafts, and faculty approval (faculty approval stays unchecked until SME review).
5. Record commands, outcomes, unresolved codes and changed files in the part's
   EXECUTION.md section and summary. Update its STATE.json entry and next_action.
   Only mark implementation complete after checks pass. Leave review pending until
   documented by faculty. An incomplete dependency or failed check stays visible.
6. STOP after that one part and report:
   - Part ID completed (or blocked)
   - Files changed
   - Checks/tests run and exact results
   - Open questions / faculty review items
   - Exact next ready part ID and copy-paste command
```
"""


def render_execution_md(bid: str, stem: str, lo: int, hi: int, subjects: list[str], parts: list[dict], manifest_adj: dict) -> str:
    own_tot = sum(p["owning_count"] for p in parts)
    int_tot = sum(p["integration_count"] for p in parts)
    lines = [
        f"# {bid} — Execution Checklist (`notes/{stem}.md`, PDF pp. {lo}–{hi})",
        "",
        f"- **Source**: `notes/{stem}.md` at commit `{PINNED_COMMIT}`",
        f"- **Subjects**: {', '.join(f'`{s}`' for s in subjects) if subjects else 'None (front matter / repeated / experts)'}",
        f"- **Totals**: **{own_tot}** owning rows | **{int_tot}** cross-listings | **{len(parts)}** executable part(s)",
        f"- **Adjacent batches**: prev={manifest_adj.get('prev_batch') or 'None'}, next={manifest_adj.get('next_batch') or 'None'}",
        "- **Rule**: Keep all future implementation boxes **unchecked** until actually executed and verified in the live repo.",
        "",
        "## Progress Summary (Fill During Future Implementation)",
        "",
        "| Part ID | Kind | Pages | Owning | Integ | Status | Last Verified |",
        "|---|---|---|---:|---:|---|---|",
    ]
    for p in parts:
        lines.append(f"| `{p['part_id']}` | `{p['kind']}` | {p['page_range']} | {p['owning_count']} | {p['integration_count']} | `pending` | — |")

    lines.append("")
    for p in parts:
        pid = p["part_id"]
        lines.extend([
            f"---",
            f"## Part `{pid}` — {p['title']}",
            "",
            f"- **Data file**: [`parts/{pid}.json`](parts/{pid}.json)",
            f"- **PDF pages**: {p['page_range']} | **Subjects**: {', '.join(p['subjects']) or '—'}",
            f"- **Parent MBBS task IDs**: {', '.join(f'`{t}`' for t in p['parent_task_ids'])}",
            f"- **Prerequisites**: {', '.join(f'`{x}`' for x in p['prerequisites'])} (see [`../SHARED.md`](../SHARED.md))",
            f"- **Feature / Asset IDs**: {', '.join(p['feature_ids']) or '—'}"
            + (f" | Assets: {'; '.join(p['asset_refs'])}" if p["asset_refs"] else ""),
        ])
        if p.get("related_topic_batches"):
            lines.append("- **Same topics in other batches** " + ", ".join(p["related_topic_batches"]) + ". Reuse topic IDs and keep this part scoped to its own rows.")
        if p.get("subject_blueprint"):
            lines.append(f"- **Subject blueprint**: [`../../{p['subject_blueprint']}`](../../{p['subject_blueprint']})")
        if p.get("review_flags"):
            lines.append(f"- **Review / defect flags**: {', '.join(f'`{f}`' for f in p['review_flags'])}")
        if p.get("topic_starts"):
            ts_str = "; ".join(f"{t['host']}#{t['seq']} {t['topic']} (p.{t['page']})" for t in p["topic_starts"][:8])
            if len(p["topic_starts"]) > 8:
                ts_str += f" … (+{len(p['topic_starts'])-8})"
            lines.append(f"- **Topic starts**: {ts_str}")
        if p.get("unresolved_references"):
            lines.append(f"- **Unresolved cross-list refs ({len(p['unresolved_references'])})**: DO NOT auto-guess — hold for faculty verification:")
            for u in p["unresolved_references"]:
                lines.append(f"  - `{u['code_raw']}` (p.{u['pdf_page']}): {u['reason']}")
        cont = p.get("continuations", {})
        if cont.get("from_prev_part") or cont.get("continues_to_next_part"):
            lines.append(f"- **Continuation**: from=`{cont.get('from_prev_part')}` | continues_next=`{cont.get('continues_to_next_part')}`")

        lines.append("")
        if p["kind"] == "owning_competencies":
            codes = [r["code_norm"] for r in p["owning_records"]]
            code_summary = ", ".join(f"`{code}`" for code in codes)
            focus = "Anatomy pilot" if p["is_pilot_slice"] else "Stage 12 expansion"
            lines.append(f"- **Scope** {focus}. Verify these candidates before linking. Use existing course permissions.")
            for topic in dict.fromkeys(r["topic"] for r in p["owning_records"]):
                group = [r for r in p["owning_records"] if r["topic"] == topic]
                formats = list(dict.fromkeys(r["recommended_learning_format"] for r in group))
                lines.append(f"- [ ] **{topic}** ({', '.join(r['code_norm'] for r in group)}) — evaluate {' / '.join(formats)}. Record reuse, draft or hold for each code.")
            if pid == "B03-01":
                lines.append("- [ ] For AN1.1 inspect the existing planes lesson, `learning/anatomy.py` and `frontend/atlas.js`. Draft a plane-identification exercise with a three-choice check in the assessment pass, explained retry and keyboard-only text route. Confirm Nursing results remain separate.")
            lines.extend([
                f"- **Codes**: {code_summary} ({len(codes)} owning row(s))",
                f"- **Current/Proposed paths**: `learning/management/commands/` (importer/seed), `learning/views/mbbs.py`, `learning/templates/learning/mbbs_*.html`",
                "",
                "**Engineering**",
                f"- [ ] Confirm `parts/{pid}.json` owning rows ({len(codes)}) exist in DB under `cbme-2018` with exact page provenance & defect flags",
                f"- [ ] Verify existing explorer links and badges, draft isolation and a denied-access case. File shared defects separately.",
                "- [ ] In an isolated test setup run `.venv/bin/python manage.py check` and `.venv/bin/python manage.py test learning.test_curriculum_pilot learning.test_curriculum_import` plus the specific new tests. Record skipped checks.",
                "",
                "**Content Authoring**",
                f"- [ ] Draft/attach micro-lessons, formative MCQs/SAQs & pre-lab checklists for Core (`Y`) items in `{pid}` (keep status=`draft`)",
                "- [ ] Record `AssetAttribution` licence/consent entries before publishing any media",
                "",
                "**Faculty Approval (Separate Gate — Never Auto-Checked)**",
                "- [ ] Department SME verifies medical accuracy, flags/errata & moves `CurriculumLink.status` from `draft` → `reviewed`",
                "- [ ] Confirm hands-on / `P`-level / AETCOM items remain faculty-observed (zero auto-certification)",
                "",
                "**Acceptance Criteria & Rollback**",
                "- [ ] Re-running seed/import creates 0 duplicates and preserves faculty edits",
                "- [ ] Rollback: withdraw only drafts created by this part using recorded IDs. Preserve attempts, faculty edits and shared links",
            ])
        elif p["kind"] == "integration_cross_listings":
            outcomes = [r["effective_relationship"] for r in p["integration_records"]]
            lines.append(f"- **Expected results** {outcomes.count('create_link')} link candidates, {outcomes.count('unresolved_hold')} held, {outcomes.count('audit_only_duplicate')} duplicate occurrences retained for audit.")
            lines.extend([
                f"- **Current/Proposed paths**: `learning/management/commands/import_mbbs_curriculum.py`, `learning/views/mbbs.py`",
                "",
                "**Engineering**",
                f"- [ ] Verify all {p['integration_count']} raw rows reconcile with the expected results. Check resolved `CompetencyIntegration` targets by code, subject, edition and page",
                "- [ ] Do NOT create duplicate `Competency` owning rows for cross-listings",
                "- [ ] Keep any `audit_only_duplicate` (e.g. `IM6.13` 2nd occurrence) or `unresolved_hold` rows out of active relationship creation and logged cleanly",
                "- [ ] Verify bidirectional Harden integration panel renders without N+1 queries",
                "",
                "**Faculty Approval**",
                "- [ ] Confirm any flagged/unresolved cross-list code before promoting to active link",
                "",
                "**Acceptance Criteria & Rollback**",
                "- [ ] Exact effective-link vs audit-row counts reconciled in import log",
                "- [ ] Rollback: discard test fixtures. For a faulty link isolate the exact import ID and relation, never a page range",
            ])
        else:
            lines.extend([
                f"- **Action**: {p['action_summary']}",
                f"- **Deliverable**: {p['deliverable']}",
                "- **Current/Proposed paths**: `docs/mbbs-implementation/OPEN_QUESTIONS.md`, `learning/management/commands/import_mbbs_curriculum.py` (metadata only)",
                "",
                "**Verification / Documentation**",
                "- [ ] Inspect listed pages via `git show`; record disposition (reference / repeated / expert / skip) in this execution record",
                "- [ ] Confirm **0** duplicate `Competency` or `CurriculumEdition` records are created from these pages",
                "- [ ] Update `OPEN_QUESTIONS.md` if any external document status changes",
                "",
                "**Acceptance Criteria**",
                "- [ ] Disposition logged clearly with pinned commit SHA and actual reviewer identity if available",
            ])

        lines.extend([
            "",
            "**Execution Record**",
            "- Status: `pending`",
            "- Changed files: _(none yet)_",
            "- Tests/checks run: _(none yet)_",
            "- Open questions: _(none yet)_",
            "- Resume note: Start with this part only after listed prerequisites pass.",
            "",
        ])
    return "\n".join(lines)


def build_task_map(tasks: list[dict], all_batches: list[dict]) -> list[dict]:
    """Map all 71 MBBS tasks to primary owner/shared prereq, batch/part IDs, deps, and prompt path."""
    task_to_parts: dict[str, list[str]] = defaultdict(list)
    for b in all_batches:
        for p in b["parts"]:
            for tid in p["parent_task_ids"]:
                task_to_parts[tid].append(p["part_id"])

    prompt_by_stage = {
        "1": "docs/mbbs-implementation/prompts/01_stage_01_03_04_foundation_and_import.md",
        "2": "docs/mbbs-implementation/prompts/00b_academic_review.md",
        "3": "docs/mbbs-implementation/prompts/01_stage_01_03_04_foundation_and_import.md",
        "4": "docs/mbbs-implementation/prompts/01_stage_01_03_04_foundation_and_import.md",
        "5": "docs/mbbs-implementation/prompts/02_stage_05_06_navigation_and_dashboard.md",
        "6": "docs/mbbs-implementation/prompts/02_stage_05_06_navigation_and_dashboard.md",
        "7": "docs/mbbs-implementation/prompts/03_stage_07_anatomy_pilot.md",
        "8": "docs/mbbs-implementation/prompts/04_stage_08a_3d_planes_and_hotspots.md",
        "9": "docs/mbbs-implementation/prompts/06_stage_09_10_assessments_and_progress.md",
        "10": "docs/mbbs-implementation/prompts/06_stage_09_10_assessments_and_progress.md",
        "11": "docs/mbbs-implementation/prompts/07_stage_11_faculty_console_and_admin.md",
        "12": "docs/mbbs-implementation/batches/STAGE12.md",
        "13": "docs/mbbs-implementation/prompts/08_stage_13_clinical_simulations.md",
        "14": "docs/mbbs-implementation/prompts/09_stage_14_digital_logbook.md",
        "15": "docs/mbbs-implementation/prompts/10_stage_15_16_analytics_and_readiness.md",
        "16": "docs/mbbs-implementation/prompts/10_stage_15_16_analytics_and_readiness.md",
    }
    rows = []
    for t in tasks:
        tid = t["task_id"]
        st = t["stage"]
        if tid in ("MBBS-035", "MBBS-036", "MBBS-037", "MBBS-038", "MBBS-039"):
            pp = "docs/mbbs-implementation/prompts/05_stage_08b_non3d_interactive_widgets.md"
        else:
            pp = prompt_by_stage[st]
        if tid == "MBBS-004":
            pp = "docs/mbbs-implementation/prompts/00_baseline.md"
        if st == "12":
            owner_type = "Stage 12 subject expansion (batch-owned)"
        elif tid in ("MBBS-028", "MBBS-029", "MBBS-030", "MBBS-031", "MBBS-032"):
            owner_type = "Initial AN pilot (B03/B04 subset)"
        else:
            owner_type = "Shared platform prerequisite"
        parts_list = sorted(set(task_to_parts.get("MBBS-028" if tid == "MBBS-032" else tid, [])))
        sub_note = (
            f"Decomposed across {len(parts_list)} batch part(s)" if parts_list
            else "Cross-cutting shared task (no single source-page owner)"
        )
        rows.append({
            "task_id": tid,
            "stage": st,
            "stage_name": t["stage_name"],
            "priority": t["priority"],
            "title": t["title"],
            "owner_type": owner_type,
            "related_part_count": len(parts_list),
            "related_part_ids": " ".join(parts_list),
            "dependencies": t["depends_on"],
            "prompt_path": pp,
            "decomposition_note": sub_note,
        })
    return rows


def write_if_missing_or_force(path: Path, content: str, force: bool) -> bool:
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force-authored", action="store_true", help="Overwrite authored Markdown templates (never STATE.json progress)")
    args = ap.parse_args()

    branch_sha, matched = verify_pinned_commit()
    print(f"Pinned commit: {PINNED_COMMIT} | origin/curriculum-analysis: {branch_sha} | match={matched}")

    core, integ, topics, pages_idx, mapping, tasks, features, assets = load_sources()
    BATCHES_ROOT.mkdir(parents=True, exist_ok=True)

    # Build owner lookup: code_norm -> (batch_id, pdf_page, host_code)
    owner_lookup = {r["code_norm"]: (page_to_batch_id(r["page"]), r["page"], r["host_code"]) for r in core}

    all_batches = []
    index_rows = []
    authored_created = 0
    authored_preserved = 0

    for bnum in range(1, 36):
        bid, lo, hi, stem = batch_meta(bnum)
        b_dir = BATCHES_ROOT / stem
        parts_dir = b_dir / "parts"
        parts_dir.mkdir(parents=True, exist_ok=True)

        b_core = [r for r in core if lo <= r["page"] <= hi]
        b_integ = [r for r in integ if lo <= r["page"] <= hi]
        b_topics = [t for t in topics if lo <= t["start_page"] <= hi]
        subjects = sorted({r["host_code"] for r in b_core} | {r["host_code"] for r in b_integ})

        parts, _ = build_parts_for_batch(bid, lo, hi, stem, b_core, b_integ, b_topics, mapping, owner_lookup)

        # Add the other source ranges for topics that cross a batch boundary.
        for part in parts:
            keys = {(r["subject"], r["topic_seq"]) for r in part["owning_records"]}
            part["related_topic_batches"] = sorted({
                page_to_batch_id(r["page"]) for r in core
                if (r["host_code"], r["topic_seq"]) in keys and not lo <= r["page"] <= hi
            })
        # Build page-level manifest covering EVERY page lo..hi
        pages_manifest = []
        for pno in range(lo, hi + 1):
            p_idx_row = next((x for x in pages_idx if x["page"] == pno), None)
            p_parts = [p["part_id"] for p in parts if pno in p["pages"]]
            p_own = sum(1 for r in b_core if r["page"] == pno)
            p_int = sum(1 for r in b_integ if r["page"] == pno)
            p_subjs = sorted({r["host_code"] for r in b_core if r["page"] == pno} | {r["host_code"] for r in b_integ if r["page"] == pno})
            p_flags = []
            if pno == 615:
                p_flags.append("BLANK_PAGE")
            if pno in SPECIAL_PAGE_NOTES:
                note = SPECIAL_PAGE_NOTES[pno]
            elif 265 <= pno <= 303:
                note = f"Repeated Vol I front matter (PDF p. {pno - 263}) — skip import"
                p_flags.append("REPEATED_FRONT_MATTER")
            elif 512 <= pno <= 550:
                note = f"Repeated Vol I front matter (PDF p. {pno - 510}) — skip import"
                p_flags.append("REPEATED_FRONT_MATTER")
            elif p_idx_row:
                note = p_idx_row["section"]
            else:
                note = f"PDF p. {pno}"
            if pno in (264, 511) or pno in range(258, 264) or pno in range(505, 511) or pno in range(685, 691):
                p_flags.append("NON_COMPETENCY_META")
            if any(r["page"] == pno and "UNCLEAR" in r["wording"] for r in b_core):
                p_flags.append("SOURCE_TRUNCATED")
            if any(r["page"] == pno and (host, pno, cn) in UNRESOLVED_INTEG_CANDIDATES for r in b_integ for host, cn in [(r["host_code"], r["code_norm"])]):
                p_flags.append("UNRESOLVED_CROSS_LIST")
            if pno == 226:
                p_flags.append("SOURCE_DUP_IM6_13")

            disposition = (
                "blank_skip" if pno == 615
                else "repeated_skip" if "REPEATED_FRONT_MATTER" in p_flags
                else "policy_reference" if bid in ("B01", "B02")
                else "experts_or_divider_meta" if (p_own == 0 and p_int == 0)
                else "owning_and_integration" if (p_own > 0 and p_int > 0)
                else "owning_competencies" if p_own > 0
                else "integration_cross_listings"
            )
            pages_manifest.append({
                "pdf_page": pno,
                "printed_page": p_idx_row["printed_page"] if p_idx_row else "",
                "volume": p_idx_row["volume"] if p_idx_row else "",
                "section": note,
                "disposition": disposition,
                "part_ids": p_parts,
                "subjects": p_subjs,
                "owning_count": p_own,
                "integration_count": p_int,
                "flags": p_flags,
            })

        # Compute adjacent batch links & external cross-listed owner batch links
        prev_stem = batch_meta(bnum - 1)[3] if bnum > 1 else None
        next_stem = batch_meta(bnum + 1)[3] if bnum < 35 else None
        owner_batches = sorted({
            ir["owner_location"]["batch_id"]
            for p in parts
            for ir in p["integration_records"]
            if ir.get("owner_location")
        })
        manifest_adj = {
            "prev_batch": f"B{bnum-1:02d}" if bnum > 1 else None,
            "prev_manifest": f"../{prev_stem}/manifest.json" if prev_stem else None,
            "next_batch": f"B{bnum+1:02d}" if bnum < 35 else None,
            "next_manifest": f"../{next_stem}/manifest.json" if next_stem else None,
        }

        manifest = {
            "batch_id": bid,
            "source_stem": stem,
            "source_path": f"notes/{stem}.md",
            "source_revision": PINNED_COMMIT,
            "branch_matches_pinned": matched,
            "page_range": [lo, hi],
            "page_count": hi - lo + 1,
            "subjects": subjects,
            "counts": {
                "owning_rows": len(b_core),
                "cross_listings": len(b_integ),
                "topic_starts": len(b_topics),
                "parts": len(parts),
            },
            "part_ids": [p["part_id"] for p in parts],
            "adjacent_batches": manifest_adj,
            "cross_listed_owner_batches": owner_batches,
            "unresolved_reference_count": sum(len(p["unresolved_references"]) for p in parts),
            "pages": pages_manifest,
        }

        # Always regenerate deterministic data: parts/*.json & manifest.json
        # Clean obsolete part JSONs only if re-partitioned
        expected_part_files = {f"{p['part_id']}.json" for p in parts}
        for existing in parts_dir.glob("*.json"):
            if existing.name not in expected_part_files:
                existing.unlink()
        for p in parts:
            (parts_dir / f"{p['part_id']}.json").write_text(
                json.dumps(p, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
            )
        (b_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )

        # Preserve authored PROMPT.md & EXECUTION.md on re-run
        prompt_ok = write_if_missing_or_force(
            b_dir / "PROMPT.md",
            render_prompt_md(bid, stem, lo, hi, subjects, parts, parts[0]["part_id"]),
            args.force_authored,
        )
        exec_ok = write_if_missing_or_force(
            b_dir / "EXECUTION.md",
            render_execution_md(bid, stem, lo, hi, subjects, parts, manifest_adj),
            args.force_authored,
        )
        authored_created += int(prompt_ok) + int(exec_ok)
        authored_preserved += int(not prompt_ok) + int(not exec_ok)

        # Common minimum only. Stage and part gates are checked individually.
        if bid in NON_TABULAR_BATCHES:
            b_deps = " ".join(parts[0]["prerequisites"])
        elif any(p["kind"] == "owning_competencies" for p in parts):
            b_deps = "S4-IMPORT S5-NAV"
        else:
            b_deps = "S4-IMPORT S5-NAV"

        index_rows.append({
            "batch_id": bid,
            "source_stem": stem,
            "source_path": f"notes/{stem}.md",
            "source_revision": PINNED_COMMIT,
            "page_start": lo,
            "page_end": hi,
            "page_count": hi - lo + 1,
            "subjects": ",".join(subjects) or "—",
            "owning_rows": len(b_core),
            "cross_listings": len(b_integ),
            "topic_starts": len(b_topics),
            "part_count": len(parts),
            "part_ids": " ".join(p["part_id"] for p in parts),
            "dependencies": b_deps,
            "prompt_path": f"docs/mbbs-implementation/batches/{stem}/PROMPT.md",
            "execution_path": f"docs/mbbs-implementation/batches/{stem}/EXECUTION.md",
            "manifest_path": f"docs/mbbs-implementation/batches/{stem}/manifest.json",
        })
        all_batches.append({"batch_id": bid, "stem": stem, "lo": lo, "hi": hi, "subjects": subjects, "parts": parts})

    # Write INDEX.csv
    with (BATCHES_ROOT / "INDEX.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(index_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(index_rows)

    # Write TASK_MAP.csv (all 71 task IDs)
    task_map_rows = build_task_map(tasks, all_batches)
    with (BATCHES_ROOT / "TASK_MAP.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(task_map_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(task_map_rows)

    # Safely merge STATE.json (NEVER wipe human progress or review statuses!)
    state_path = BATCHES_ROOT / "STATE.json"
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {
            "schema_version": "1.0",
            "source_revision": PINNED_COMMIT,
            "plan_generation_status": "complete",
            "next_action": "When implementation is requested, use prompts/00_baseline.md for MBBS-004 only.",
            "batches": {},
        }
    state["source_revision"] = PINNED_COMMIT
    state.setdefault("updated_at", datetime.now(timezone.utc).isoformat())
    for t in tasks:
        state.setdefault("tasks", {}).setdefault(t["task_id"], {"status": "pending", "evidence": ""})
    state["branch_matches_pinned"] = matched
    state.setdefault("batches", {})
    for b in all_batches:
        bs = state["batches"].setdefault(b["batch_id"], {
            "source_stem": b["stem"],
            "plan_status": "generated",
            "implementation_status": "not_started",
            "test_status": "not_run",
            "faculty_review_status": "pending",
            "parts": {},
        })
        bs["plan_status"] = "generated"
        bs.setdefault("parts", {})
        for p in b["parts"]:
            bs["parts"].setdefault(p["part_id"], {
                "implementation_status": "pending",
                "test_status": "not_run",
                "faculty_review_status": "pending",
                "notes": "",
            })
    state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Save concise summary for Stage 12 / README authorship
    total_parts = sum(len(b["parts"]) for b in all_batches)
    print(f"DONE: 35 batches | {total_parts} parts | owning={sum(r['owning_rows'] for r in index_rows)} | integ={sum(r['cross_listings'] for r in index_rows)} | topics={sum(r['topic_starts'] for r in index_rows)}")
    print(f"Authored MD files: created={authored_created}, preserved={authored_preserved}")
    print(f"TASK_MAP.csv rows: {len(task_map_rows)}")


if __name__ == "__main__":
    main()
