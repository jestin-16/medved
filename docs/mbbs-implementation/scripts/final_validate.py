#!/usr/bin/env python3
"""Phase 15 final validation for docs/mbbs-implementation/."""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DOCS = [
    "README.md", "PROGRESS.md", "ANALYSIS_STATE.json", "SOURCE_INVENTORY.md",
    "00_EXECUTIVE_SUMMARY.md", "01_EXISTING_PROJECT_ANALYSIS.md",
    "02_COMPLETE_CURRICULUM_ANALYSIS.md", "03_DATA_VALIDATION_REPORT.md",
    "04_GAP_ANALYSIS.md", "05_SYSTEM_ARCHITECTURE.md", "06_DATABASE_DESIGN.md",
    "07_STUDENT_EXPERIENCE.md", "08_FACULTY_AND_ADMIN.md",
    "09_3D_AND_SIMULATION_STRATEGY.md", "10_ASSESSMENT_AND_PROGRESS.md",
    "11_CONTENT_CREATION_STRATEGY.md", "12_IMPLEMENTATION_ROADMAP.md",
    "13_MASTER_TASK_CHECKLIST.md", "14_TESTING_STRATEGY.md",
    "15_RISKS_AND_LIMITATIONS.md", "16_FUTURE_ENHANCEMENTS.md",
    "17_FIRST_IMPLEMENTATION_SPRINT.md", "OPEN_QUESTIONS.md",
    "COMPETENCY_MAPPING.csv", "ASSET_REQUIREMENTS.csv",
    "FEATURE_MATRIX.csv", "IMPLEMENTATION_TASKS.csv",
]

def main():
    errors = []

    # 1. Required files
    for name in REQUIRED_DOCS:
        p = ROOT / name
        if not p.is_file():
            errors.append(f"MISSING FILE: {name}")

    # 2. Subdirectory counts
    subjects = sorted((ROOT / "subjects").glob("*.md"))
    prompts = sorted((ROOT / "prompts").glob("*.md"))
    if len(subjects) != 23:
        errors.append(f"Expected 23 subject docs, found {len(subjects)}")
    if len(prompts) < 10:
        errors.append(f"Expected >=10 prompt docs, found {len(prompts)}")

    # 3. Parse all 4 CSVs
    csv_counts = {}
    for cname in ("COMPETENCY_MAPPING.csv", "ASSET_REQUIREMENTS.csv", "FEATURE_MATRIX.csv", "IMPLEMENTATION_TASKS.csv"):
        p = ROOT / cname
        with p.open(newline="", encoding="utf-8") as f:
            r = csv.reader(f)
            hdr = next(r)
            rows = list(r)
            bad = [i for i, row in enumerate(rows, start=2) if len(row) != len(hdr)]
            if bad:
                errors.append(f"CSV column mismatch in {cname}: lines {bad[:5]}")
            csv_counts[cname] = (len(rows), len(hdr))
    if csv_counts["COMPETENCY_MAPPING.csv"][0] != 2947:
        errors.append(f"COMPETENCY_MAPPING.csv has {csv_counts['COMPETENCY_MAPPING.csv'][0]} rows, expected 2947")

    # 4. Validate JSON files
    json_files = list((ROOT / "analysis").glob("*.json")) + [ROOT / "ANALYSIS_STATE.json"]
    for jf in json_files:
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"INVALID JSON {jf.name}: {exc}")

    # 5. Validate internal Markdown links
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
    broken_links = []
    checked_links = 0
    for md in ROOT.rglob("*.md"):
        txt = md.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            checked_links += 1
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                broken_links.append((str(md.relative_to(ROOT)), target))
    if broken_links:
        for b in broken_links[:20]:
            errors.append(f"BROKEN LINK: {b[0]} -> {b[1]}")

    # 6. Verify MBBS task IDs in checklist match CSV
    with (ROOT / "IMPLEMENTATION_TASKS.csv").open(newline="", encoding="utf-8") as f:
        csv_ids = {row["task_id"] for row in csv.DictReader(f)}
    chk_txt = (ROOT / "13_MASTER_TASK_CHECKLIST.md").read_text(encoding="utf-8")
    chk_ids = set(re.findall(r"MBBS-\d{3}", chk_txt))
    if csv_ids != chk_ids:
        errors.append(f"TASK ID MISMATCH: only_csv={sorted(csv_ids-chk_ids)} only_chk={sorted(chk_ids-csv_ids)}")

    # Print report
    print(f"Subject docs: {len(subjects)} | Prompt docs: {len(prompts)} | JSON files: {len(json_files)}")
    print(f"CSV counts (rows, cols): {csv_counts}")
    print(f"Internal links checked: {checked_links} | Broken links: {len(broken_links)}")
    print(f"Checklist/CSV task IDs: {len(csv_ids)} matched")
    print(f"TOTAL ERRORS: {len(errors)}")
    for e in errors:
        print("  ERROR:", e)
    raise SystemExit(1 if errors else 0)

if __name__ == "__main__":
    main()
