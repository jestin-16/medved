#!/usr/bin/env python3
"""Parse all 35 MBBS curriculum batch notes (PDF pp. 1-690) and audit against competencies.csv.

Reads strictly from a read-only extracted copy of origin/curriculum-analysis
(pass path via MBBS_SOURCE_DIR environment variable).
Writes structured JSON datasets into docs/mbbs-implementation/analysis/.
Never modifies source files or MEDVED application code.
"""

from __future__ import annotations

import csv
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = Path(
    os.environ.get(
        "MBBS_SOURCE_DIR",
        str(ROOT / "batches" / "_curriculum_source_not_checked_in"),
    )
)
OUT_DIR = ROOT / "analysis"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SUBJECT_CODES = {
    "AN": ("Human Anatomy", "Vol I"),
    "PY": ("Physiology", "Vol I"),
    "BI": ("Biochemistry", "Vol I"),
    "PH": ("Pharmacology", "Vol I"),
    "PA": ("Pathology", "Vol I"),
    "MI": ("Microbiology", "Vol I"),
    "FM": ("Forensic Medicine & Toxicology", "Vol I"),
    "CM": ("Community Medicine", "Vol II"),
    "IM": ("General Medicine", "Vol II"),
    "CT": ("Respiratory Medicine", "Vol II"),
    "PE": ("Pediatrics", "Vol II"),
    "PS": ("Psychiatry", "Vol II"),
    "DR": ("Dermatology, Venereology & Leprosy", "Vol II"),
    "PM": ("Physical Medicine & Rehabilitation", "Vol II"),
    "SU": ("General Surgery", "Vol III"),
    "OP": ("Ophthalmology", "Vol III"),
    "EN": ("Otorhinolaryngology (ENT)", "Vol III"),
    "OG": ("Obstetrics & Gynaecology", "Vol III"),
    "OR": ("Orthopaedics", "Vol III"),
    "AS": ("Anaesthesiology", "Vol III"),
    "RD": ("Radiodiagnosis", "Vol III"),
    "RT": ("Radiotherapy", "Vol III"),
    "DE": ("Dentistry", "Vol III"),
}

PAGE_HDR_RE = re.compile(
    r"^## PDF Page (\d+) \(Printed:\s*([^)]*)\)\s*—\s*(?:(Vol [IVX]+)\s*\|\s*)?(.+?)\s*$"
)
CODE_PREFIX_RE = re.compile(r"^([A-Z]{2})\s*\.?\s*(\d+)\s*\.?\s*(\d+)?")
TOPIC_BANNER_RE = re.compile(
    r"^(?:Topic|Toic)\s*:?\s*(.+?)(?:\s+Number of competenc(?:ies|y)\s*:\s*\(([^)]*)\))?(?:\s+Number of (?:procedures|competencies) for certification\s*:\s*\(([^)]*)\))?\s*$",
    re.IGNORECASE,
)


def parse_md_row(line: str) -> list[str] | None:
    s = line.strip()
    if not s.startswith("|") or not s.endswith("|"):
        return None
    inner = s[1:-1]
    cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", inner)]
    return cells


def is_separator_row(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-+:?", c.replace(" ", "")) for c in cells)


def is_header_row(cells: list[str]) -> bool:
    joined = " ".join(cells).lower()
    return "competency" in joined and "domain" in joined and "level" in joined


def infer_subject_from_section(section: str) -> str | None:
    if "Divider" in section or "Front Matter" in section or "Experts" in section:
        return None
    m = re.search(r"\(([A-Z]{2})\)\s*$", section)
    if m and m.group(1) in SUBJECT_CODES:
        return m.group(1)
    return None


def normalize_code(raw: str) -> str:
    s = raw.replace("`", "").strip()
    s = re.sub(r"\s+", "", s)
    return s


def parse_all_notes():
    note_files = sorted((SCRATCH / "notes").glob("pages-*.md"))
    pages = []
    core_rows = []
    integ_rows = []
    topics = []
    anomalies = []
    file_stats = []

    current_core_subject = None
    current_topic_by_host: dict[str, str] = {}
    current_topic_meta_by_host: dict[str, dict] = {}
    host_mode: dict[str, str] = {}
    topic_seq: Counter = Counter()

    # First pass: collect page sections
    for nf in note_files:
        text = nf.read_text(encoding="utf-8")
        lines = text.splitlines()
        nf_pages = 0
        nf_core = 0
        nf_integ = 0
        nf_topics = 0

        cur_page = None
        cur_printed = ""
        cur_vol = ""
        cur_section = ""
        cur_host = None
        cur_mode = "core"
        table_idx = 0
        table_header_seen = False

        def handle_table_row(cells: list[str], line_no: int):
            nonlocal current_topic_by_host, current_topic_meta_by_host, nf_core, nf_integ, nf_topics, cur_mode, table_idx

            if is_separator_row(cells):
                return
            if is_header_row(cells):
                return
            non_empty = [c for c in cells if c]
            if not non_empty:
                return

            # Pad to 10 cols if needed
            if len(cells) != 10:
                if cur_page and cur_page >= 43 and cur_mode in ("core", "integ", "core+integ"):
                    anomalies.append({
                        "type": "non_10_col_row",
                        "file": nf.name,
                        "page": cur_page,
                        "line": line_no,
                        "cols": len(cells),
                        "preview": cells[:3],
                    })
                while len(cells) < 10:
                    cells.append("")

            c0 = cells[0].strip()
            rest_empty = all(c.strip() == "" for c in cells[1:])

            # Banner rows (subject title, integration title, topic line)
            if rest_empty or (c0 and all(c.strip() == "" for c in cells[1:8])):
                low = c0.lower()
                if low == "integration" or low == "integration:" or low.startswith("integration "):
                    cur_mode = "integ"
                    return
                if low.startswith("number of competencies"):
                    return
                if "column c:" in low and "column d:" in low:
                    return
                if (
                    low.startswith("topic")
                    or low.startswith("toic")
                    or "number of competen" in low
                ):
                    if cur_mode == "integ":
                        nf_topics += 1
                        return
                    nf_topics += 1
                    m_topic = re.match(
                        r"^(?:Topic|Toic)\s*:?\s*(.+?)(?:\s+Number of competen.*)?$",
                        c0,
                        re.IGNORECASE,
                    )
                    t_name = (m_topic.group(1).strip() if m_topic else c0).strip()
                    m_cnt = re.search(r"Number of competen\w*\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    m_cert = re.search(r"for certification\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    decl_count = m_cnt.group(1).strip() if m_cnt else ""
                    decl_cert = m_cert.group(1).strip() if m_cert else ""
                    t_name = re.sub(r"\s*Number of competen.*$", "", t_name, flags=re.IGNORECASE).strip()
                    t_name = re.sub(r"\s+", " ", t_name)
                    topic_seq[cur_host] += 1
                    t_info = {
                        "host_code": cur_host,
                        "topic_seq": topic_seq[cur_host],
                        "subject": SUBJECT_CODES[cur_host][0] if cur_host in SUBJECT_CODES else cur_section,
                        "volume": cur_vol,
                        "topic_raw": c0,
                        "topic": t_name,
                        "declared_competencies": decl_count,
                        "declared_certifications": decl_cert,
                        "start_page": cur_page,
                        "printed_page": cur_printed,
                        "notes_file": nf.name,
                        "is_integration_banner": False,
                    }
                    topics.append(t_info)
                    current_topic_by_host[cur_host] = t_name
                    current_topic_meta_by_host[cur_host] = t_info
                    return
                if low.startswith("features of individual bones (lower limb)"):
                    t_name = "Features of individual bones (Lower Limb)"
                    m_cnt = re.search(r"Number of competenc\w*\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    m_cert = re.search(r"for certification\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    topic_seq[cur_host] += 1
                    t_info = {
                        "host_code": cur_host,
                        "topic_seq": topic_seq[cur_host],
                        "subject": SUBJECT_CODES[cur_host][0] if cur_host in SUBJECT_CODES else cur_section,
                        "volume": cur_vol,
                        "topic_raw": c0,
                        "topic": t_name,
                        "declared_competencies": m_cnt.group(1).strip() if m_cnt else "",
                        "declared_certifications": m_cert.group(1).strip() if m_cert else "",
                        "start_page": cur_page,
                        "printed_page": cur_printed,
                        "notes_file": nf.name,
                        "is_integration_banner": False,
                    }
                    topics.append(t_info)
                    current_topic_by_host[cur_host] = t_name
                    current_topic_meta_by_host[cur_host] = t_info
                    nf_topics += 1
                    return
                if len(c0) < 80 and not re.match(r"^[A-Z]{2}\s*\d", c0):
                    return

            # Skip front-matter tables (pp. 1-42) and expert lists (258-263, 505-510, 685-690)
            if cur_host is None or cur_page is None:
                return
            if cur_page < 43 or (258 <= cur_page <= 305) or (505 <= cur_page <= 552) or (cur_page >= 685):
                return

            # Check if competency code row
            code_raw = c0
            code_norm = normalize_code(code_raw)
            m_code = re.match(r"^([A-Z]{2})", code_norm)
            prefix = m_code.group(1) if m_code else ""
            # Handle known typo PF27.21 in PE
            effective_prefix = prefix
            if code_norm.startswith("PF27.") and cur_host == "PE":
                effective_prefix = "PE"

            is_comp_like = bool(re.match(r"^[A-Z]{2}\.?\d", code_norm))
            if not is_comp_like:
                if c0.lower().startswith("topic") or c0.lower().startswith("toic"):
                    m_cnt = re.search(r"Number of competenc\w*\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    m_cert = re.search(r"for certification\s*:\s*\(([^)]*)\)", c0, re.IGNORECASE)
                    t_name = re.sub(r"^(?:Topic|Toic)\s*:?\s*", "", c0, flags=re.IGNORECASE)
                    t_name = re.sub(r"\s*Number of competenc.*$", "", t_name, flags=re.IGNORECASE).strip()
                    if cur_mode != "integ":
                        topics.append({
                            "host_code": cur_host,
                            "subject": SUBJECT_CODES[cur_host][0],
                            "volume": cur_vol,
                            "topic_raw": c0,
                            "topic": t_name,
                            "declared_competencies": m_cnt.group(1).strip() if m_cnt else "",
                            "declared_certifications": m_cert.group(1).strip() if m_cert else "",
                            "start_page": cur_page,
                            "printed_page": cur_printed,
                            "notes_file": nf.name,
                            "is_integration_banner": False,
                        })
                        current_topic_by_host[cur_host] = t_name
                        nf_topics += 1
                    return
                if c0.lower().startswith("integration"):
                    cur_mode = "integ"
                    return
                if "features of individual bones (lower limb)" in c0.lower():
                    t_name = "Features of individual bones (Lower Limb)"
                    topics.append({
                        "host_code": cur_host,
                        "subject": SUBJECT_CODES[cur_host][0],
                        "volume": cur_vol,
                        "topic_raw": c0,
                        "topic": t_name,
                        "declared_competencies": "4",
                        "declared_certifications": "NIL",
                        "start_page": cur_page,
                        "printed_page": cur_printed,
                        "notes_file": nf.name,
                        "is_integration_banner": False,
                    })
                    current_topic_by_host[cur_host] = t_name
                    nf_topics += 1
                    return
                if len(non_empty) == 1 and re.match(r"^[A-Za-z &(),-]+$", c0):
                    return
                # Unusual row
                anomalies.append({
                    "type": "unclassified_table_row",
                    "file": nf.name,
                    "page": cur_page,
                    "line": line_no,
                    "host": cur_host,
                    "mode": cur_mode,
                    "cells": cells,
                })
                return

            rec = {
                "code_raw": code_raw,
                "code_norm": code_norm,
                "host_code": cur_host,
                "host_subject": SUBJECT_CODES[cur_host][0],
                "volume": cur_vol,
                "topic": current_topic_by_host.get(cur_host, "") if effective_prefix == cur_host and cur_mode != "integ" else "",
                "topic_seq": topic_seq[cur_host] if effective_prefix == cur_host and cur_mode != "integ" else None,
                "wording": cells[1].strip(),
                "domain": cells[2].strip(),
                "level": cells[3].strip(),
                "core": cells[4].strip(),
                "tl_methods": cells[5].strip(),
                "assessment_methods": cells[6].strip(),
                "cert_required": cells[7].strip(),
                "vertical_integration": cells[8].strip(),
                "horizontal_integration": cells[9].strip(),
                "page": cur_page,
                "printed_page": cur_printed,
                "notes_file": nf.name,
                "source_prefix": prefix,
            }

            if cur_mode == "integ":
                integ_rows.append(rec)
                nf_integ += 1
            elif effective_prefix == cur_host:
                core_rows.append(rec)
                nf_core += 1
            else:
                cur_mode = "integ"
                host_mode[cur_host] = "integ"
                integ_rows.append(rec)
                nf_integ += 1

        # Rejoin wrapped Markdown table rows (e.g. Topic banners spanning 2 lines)
        joined_lines: list[tuple[int, str]] = []
        i = 0
        while i < len(lines):
            raw = lines[i]
            if raw.strip().startswith("|") and not raw.strip().endswith("|"):
                buf = raw
                start_no = i + 1
                while i + 1 < len(lines) and not buf.strip().endswith("|"):
                    i += 1
                    buf += " " + lines[i].strip()
                joined_lines.append((start_no, buf))
            else:
                joined_lines.append((i + 1, raw))
            i += 1

        for idx, line in joined_lines:
            mh = PAGE_HDR_RE.match(line)
            if mh:
                cur_page = int(mh.group(1))
                cur_printed = mh.group(2).strip()
                cur_vol = (mh.group(3) or "Vol I").strip()
                cur_section = mh.group(4).strip()
                new_host = infer_subject_from_section(cur_section)
                if new_host != cur_host:
                    cur_host = new_host
                    if cur_host:
                        cur_mode = host_mode.get(cur_host, "core")
                    else:
                        cur_mode = "other"
                elif cur_host:
                    cur_mode = host_mode.get(cur_host, "core")
                pages.append({
                    "page": cur_page,
                    "printed_page": cur_printed,
                    "volume": cur_vol,
                    "section": cur_section,
                    "host_code": cur_host,
                    "mode": cur_mode,
                    "notes_file": nf.name,
                })
                nf_pages += 1
                table_idx = 0
                table_header_seen = False
                continue

            if cur_host and line.strip().startswith("### ") and "integration" in line.lower():
                cur_mode = "integ"
                host_mode[cur_host] = "integ"
                continue
            if line.strip().startswith("|") and line.strip().endswith("|"):
                cells = parse_md_row(line)
                if cells is not None:
                    # Also handle "Integration" table header row resetting mode for this host
                    handle_table_row(cells, idx)
                    if cur_host and cur_mode == "integ":
                        host_mode[cur_host] = "integ"

        file_stats.append({
            "file": nf.name,
            "pages": nf_pages,
            "core_rows": nf_core,
            "integ_rows": nf_integ,
            "topics": nf_topics,
            "bytes": nf.stat().st_size,
            "lines": len(lines),
        })

    return pages, core_rows, integ_rows, topics, anomalies, file_stats


def load_csv():
    p = SCRATCH / "competencies.csv"
    with p.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return list(r)


def reconcile(core_rows, integ_rows, csv_rows, topics):
    # Index CSV
    csv_by_code = defaultdict(list)
    csv_by_norm = defaultdict(list)
    for idx, row in enumerate(csv_rows, start=2):
        csv_by_code[row["code"]].append((idx, row))
        csv_by_norm[normalize_code(row["code"])].append((idx, row))

    md_by_code = defaultdict(list)
    md_by_norm = defaultdict(list)
    for row in core_rows:
        md_by_code[row["code_raw"]].append(row)
        md_by_norm[row["code_norm"]].append(row)

    csv_dups = {k: len(v) for k, v in csv_by_code.items() if len(v) > 1}
    md_dups = {k: len(v) for k, v in md_by_code.items() if len(v) > 1}
    md_norm_dups = {k: len(v) for k, v in md_by_norm.items() if len(v) > 1}

    only_in_csv = sorted(set(csv_by_norm) - set(md_by_norm))
    only_in_md = sorted(set(md_by_norm) - set(csv_by_norm))

    field_diffs = []
    for norm_code in sorted(set(csv_by_norm) & set(md_by_norm)):
        csv_item = csv_by_norm[norm_code][0][1]
        md_item = md_by_norm[norm_code][0]
        diffs = {}
        if csv_item["wording"].strip() != md_item["wording"].strip():
            # Check whitespace-normalized diff
            w1 = re.sub(r"\s+", " ", csv_item["wording"].strip())
            w2 = re.sub(r"\s+", " ", md_item["wording"].strip())
            if w1 != w2:
                diffs["wording"] = {"csv": w1[:120], "md": w2[:120]}
            else:
                diffs["wording_ws_only"] = True
        if csv_item["domain"].strip() != md_item["domain"].strip():
            diffs["domain"] = {"csv": csv_item["domain"], "md": md_item["domain"]}
        if csv_item["level"].strip() != md_item["level"].strip():
            diffs["level"] = {"csv": csv_item["level"], "md": md_item["level"]}
        if csv_item["core"].strip() != md_item["core"].strip():
            diffs["core"] = {"csv": csv_item["core"], "md": md_item["core"]}
        if str(csv_item["page"]).strip() != str(md_item["page"]).strip():
            diffs["page"] = {"csv": csv_item["page"], "md": str(md_item["page"])}
        if csv_item["subject"].strip() != md_item["host_subject"].strip():
            diffs["subject"] = {"csv": csv_item["subject"], "md": md_item["host_subject"]}
        if csv_item["topic"].strip() != md_item["topic"].strip():
            t1 = re.sub(r"\s+", " ", csv_item["topic"].strip())
            t2 = re.sub(r"\s+", " ", md_item["topic"].strip())
            if t1 != t2:
                diffs["topic"] = {"csv": t1, "md": t2}
        # Check methods string matches T-L + Assess
        expected_methods = []
        if md_item["tl_methods"]:
            expected_methods.append(f"T-L: {md_item['tl_methods']}")
        if md_item["assessment_methods"]:
            expected_methods.append(f"Assess: {md_item['assessment_methods']}")
        if not diffs:
            continue
        field_diffs.append({"code": norm_code, "page": md_item["page"], "diffs": diffs})

    # Integration duplicates within same host
    integ_by_host_code = defaultdict(list)
    for r in integ_rows:
        integ_by_host_code[(r["host_code"], r["code_norm"])].append(r["page"])
    integ_dups = [
        {"host": h, "code": c, "pages": ps}
        for (h, c), ps in integ_by_host_code.items()
        if len(ps) > 1
    ]

    # Blank / malformed core field checks
    blank_core = [r["code_norm"] for r in core_rows if not r["core"]]
    weird_core = [
        {"code": r["code_norm"], "core": r["core"], "page": r["page"]}
        for r in core_rows
        if r["core"] not in ("Y", "N")
    ]
    blank_tl = [r["code_norm"] for r in core_rows if not r["tl_methods"]]
    blank_assess = [r["code_norm"] for r in core_rows if not r["assessment_methods"]]
    blank_wording = [r["code_norm"] for r in core_rows if not r["wording"]]
    cert_rows = [
        {
            "code": r["code_norm"],
            "subject": r["host_code"],
            "page": r["page"],
            "domain": r["domain"],
            "level": r["level"],
            "core": r["core"],
            "cert": r["cert_required"],
            "wording": r["wording"],
        }
        for r in core_rows
        if r["cert_required"].strip()
        and r["cert_required"].strip().upper() not in ("NIL", "NONE", "-", "N/A")
    ]
    truncated_markers = [
        {"code": r["code_norm"], "page": r["page"], "wording": r["wording"]}
        for r in core_rows
        if "UNCLEAR" in r["wording"] or r["wording"].endswith("positive sy") or r["wording"].endswith("Menta")
    ]
    malformed_codes = [
        {"raw": r["code_raw"], "norm": r["code_norm"], "page": r["page"], "host": r["host_code"]}
        for r in core_rows
        if not re.fullmatch(r"[A-Z]{2}\d+\.\d+", r["code_raw"])
    ]
    standard_levels = {"K", "KH", "S", "SH", "P"}
    nonstandard_levels = [
        {"code": r["code_norm"], "level": r["level"], "page": r["page"]}
        for r in core_rows
        if r["level"] not in standard_levels
    ]
    standard_domains = {"K", "S", "A", "C"}
    nonstandard_domains = Counter(
        r["domain"] for r in core_rows if r["domain"] not in standard_domains
    )

    # Subject counts
    subj_summary = []
    for code, (name, vol) in SUBJECT_CODES.items():
        c_rows = [r for r in core_rows if r["host_code"] == code]
        i_rows = [r for r in integ_rows if r["host_code"] == code]
        t_rows = [t for t in topics if t["host_code"] == code]
        outbound = [r for r in integ_rows if r["source_prefix"] == code]
        c_cert = [r for r in cert_rows if r["subject"] == code]
        subj_summary.append({
            "code": code,
            "name": name,
            "volume": vol,
            "topics_extracted": len(t_rows),
            "core_count": len(c_rows),
            "core_y": sum(1 for r in c_rows if r["core"] == "Y"),
            "core_n": sum(1 for r in c_rows if r["core"] == "N"),
            "core_other": sum(1 for r in c_rows if r["core"] not in ("Y", "N")),
            "cert_rows": len(c_cert),
            "integ_hosted": len(i_rows),
            "integ_outbound": len(outbound),
            "domains": dict(Counter(r["domain"] for r in c_rows).most_common()),
            "levels": dict(Counter(r["level"] for r in c_rows).most_common()),
        })

    # Topic declared vs actual counts (by monotonic topic_seq)
    topic_counts = Counter((r["host_code"], r["topic_seq"]) for r in core_rows)
    topic_discrepancies = []
    for t in topics:
        decl = t["declared_competencies"]
        actual = topic_counts[(t["host_code"], t["topic_seq"])]
        if decl.isdigit() and int(decl) != actual:
            topic_discrepancies.append({
                "host": t["host_code"],
                "topic_seq": t["topic_seq"],
                "topic": t["topic"],
                "page": t["start_page"],
                "declared": int(decl),
                "actual": actual,
            })

    # Check page coverage 1..690
    return {
        "csv_row_count": len(csv_rows),
        "md_core_row_count": len(core_rows),
        "md_integ_row_count": len(integ_rows),
        "md_topic_count": len(topics),
        "csv_duplicates": csv_dups,
        "md_duplicates": md_dups,
        "md_norm_duplicates": md_norm_dups,
        "only_in_csv": only_in_csv,
        "only_in_md": only_in_md,
        "field_diff_count": len(field_diffs),
        "field_diffs_sample": field_diffs[:40],
        "integ_duplicates_within_host": integ_dups,
        "blank_core": blank_core,
        "weird_core": weird_core,
        "blank_tl": blank_tl,
        "blank_assess": blank_assess,
        "blank_wording": blank_wording,
        "cert_row_count": len(cert_rows),
        "cert_rows": cert_rows,
        "truncated_markers": truncated_markers,
        "malformed_codes": malformed_codes,
        "nonstandard_levels_count": len(nonstandard_levels),
        "nonstandard_levels": nonstandard_levels,
        "nonstandard_domains": dict(nonstandard_domains.most_common()),
        "topic_discrepancies": topic_discrepancies,
        "subject_summary": subj_summary,
    }


def main():
    pages, core_rows, integ_rows, topics, anomalies, file_stats = parse_all_notes()
    csv_rows = load_csv()
    audit = reconcile(core_rows, integ_rows, csv_rows, topics)

    # Check exact page coverage
    page_nums = sorted(p["page"] for p in pages)
    missing_pages = sorted(set(range(1, 691)) - set(page_nums))
    dup_pages = [p for p, c in Counter(page_nums).items() if c > 1]

    # Save structured JSON artifacts
    (OUT_DIR / "file_stats.json").write_text(json.dumps(file_stats, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "pages_index.json").write_text(json.dumps(pages, indent=2) + "\n", encoding="utf-8")
    (OUT_DIR / "core_competencies_full.json").write_text(json.dumps(core_rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT_DIR / "integration_rows_full.json").write_text(json.dumps(integ_rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT_DIR / "topics_full.json").write_text(json.dumps(topics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT_DIR / "parser_anomalies.json").write_text(json.dumps(anomalies, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    audit["missing_pages"] = missing_pages
    audit["duplicate_pages"] = dup_pages
    (OUT_DIR / "validation_audit.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Print summary
    print(f"Files parsed: {len(file_stats)} | Pages found: {len(page_nums)} | Missing pages: {missing_pages} | Dup pages: {dup_pages}")
    print(f"Topics extracted: {len(topics)} | Core rows (MD): {len(core_rows)} | Core rows (CSV): {len(csv_rows)} | Integ rows (MD): {len(integ_rows)}")
    print(f"Parser anomalies: {len(anomalies)}")
    print(f"Only in CSV: {audit['only_in_csv']}")
    print(f"Only in MD: {audit['only_in_md']}")
    print(f"CSV dups: {audit['csv_duplicates']} | MD dups: {audit['md_duplicates']}")
    print(f"Field diffs (CSV vs MD): {audit['field_diff_count']}")
    print(f"Topic count discrepancies: {len(audit['topic_discrepancies'])}")
    for td in audit["topic_discrepancies"][:15]:
        print("  TOPIC DIFF:", td)
    print(f"Cert rows (non-NIL col H): {audit['cert_row_count']}")
    print(f"Malformed codes: {len(audit['malformed_codes'])}")
    print(f"Blank Core: {audit['blank_core']}")
    print(f"Weird Core: {audit['weird_core']}")
    print(f"Blank T-L: {audit['blank_tl']}")
    print(f"Blank Assess ({len(audit['blank_assess'])}): {audit['blank_assess']}")
    print(f"Integ dups within host: {audit['integ_duplicates_within_host']}")
    print(f"Truncated markers: {audit['truncated_markers']}")
    if anomalies:
        print("ANOMALIES SAMPLE:")
        for a in anomalies[:10]:
            print(" ", a)
    print("\n--- SUBJECT SUMMARY ---")
    print(f"{'Code':4s} {'Topics':>6s} {'Core':>5s} {'Y':>4s} {'N':>4s} {'Oth':>3s} {'Cert':>4s} {'InH':>4s} {'Out':>4s}")
    for s in audit["subject_summary"]:
        print(f"{s['code']:4s} {s['topics_extracted']:6d} {s['core_count']:5d} {s['core_y']:4d} {s['core_n']:4d} {s['core_other']:3d} {s['cert_rows']:4d} {s['integ_hosted']:4d} {s['integ_outbound']:4d}")


if __name__ == "__main__":
    main()
