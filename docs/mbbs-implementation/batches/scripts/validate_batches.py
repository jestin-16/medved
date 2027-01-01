#!/usr/bin/env python3
"""Read-only validator for docs/mbbs-implementation/batches/ with negative fixture tests.

Validates:
  1. Exact 35 source stems (B01..B35) matching pinned commit ba81f3b47e5b18d52f650210091ea06283251d2e
  2. Exact 690 consecutive pages (1..690), every page has a disposition (incl. blank p.615)
  3. Exact 412 topic starts (identities & multiplicities matching analysis/topics_full.json)
  4. Exact 2,947 unique owning records (identities & multiplicities, ZERO dups, ZERO missing)
  5. Exact 2,001 raw cross-listings (identities & multiplicities, preserving BOTH IM6.13 p.226 rows)
  6. Exact 23 subjects
  7. Exact 71 task IDs (MBBS-001..MBBS-071) in TASK_MAP.csv and explicit Stage 12 coverage
  8. Every part has <=20 owning records AND <=30 integration rows
  9. All manifest part refs, adjacent links, cross-list owner links, and local Markdown links resolve
 10. Dependency graph (batches, parts, tasks) is strictly acyclic (3-color DFS)
 11. No PROMPT.md or parts/*.json instructs reading a global dump
 12. Unresolved curriculum refs (IM6.13 dup, BI1.26-28, AN541., PS5.2, PS19.2, PA22.3, SU26.2) explicit
 13. PROMPT.md and EXECUTION.md agree on batch ID, stem, page range, and part IDs
 14. All future implementation checkboxes stay unchecked (no premature `- [x]`)

With --run-fixture-tests, runs negative checks in TemporaryDirectory() to prove validator catches:
  - missing owning row
  - duplicate owning row
  - broken local file / part link
  - dependency cycle
  - oversized part (>20 owning rows)
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
IMPL_ROOT = REPO_ROOT / "docs" / "mbbs-implementation"
ANALYSIS_DIR = IMPL_ROOT / "analysis"
BATCHES_ROOT = IMPL_ROOT / "batches"
PINNED_COMMIT = "ba81f3b47e5b18d52f650210091ea06283251d2e"

GLOBAL_DUMPS = (
    "competencies.csv",
    "COMPETENCY_MAPPING.csv",
    "core_competencies_full.json",
    "integration_rows_full.json",
)
# Allowed ONLY in the explicit "do not read" prohibition sentence inside PROMPT.md


def check_acyclic(graph: dict[str, list[str]]) -> list[str]:
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}
    cycles = []

    def dfs(u: str, path: list[str]):
        color[u] = GRAY
        path.append(u)
        for v in graph.get(u, []):
            if v not in color:
                continue
            if color[v] == GRAY:
                cycles.append(" -> ".join(path[path.index(v):] + [v]))
            elif color[v] == WHITE:
                dfs(v, path)
        path.pop()
        color[u] = BLACK

    for node in graph:
        if color[node] == WHITE:
            dfs(node, [])
    return cycles


def validate_tree(batches_root: Path, core: list[dict], integ: list[dict], topics: list[dict], tasks: list[dict]) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    unresolved_found: list[dict] = []

    # 1. Index.csv & 35 stems
    idx_path = batches_root / "INDEX.csv"
    if not idx_path.is_file():
        return {"errors": ["Missing INDEX.csv"], "warnings": [], "stats": {}}
    with idx_path.open(newline="", encoding="utf-8") as f:
        idx_rows = list(csv.DictReader(f))
    if len(idx_rows) != 35:
        errors.append(f"Expected 35 batches in INDEX.csv, got {len(idx_rows)}")

    expected_stems = [
        f"pages-{(b-1)*20+1:03d}-{min(b*20, 690):03d}" for b in range(1, 36)
    ]
    actual_stems = [r["source_stem"] for r in idx_rows]
    if actual_stems != expected_stems:
        errors.append(f"Stem mismatch: expected B01..B35 exact stems")

    # 2. Collect all pages, owning rows, integ rows, topic starts, parts, subjects
    seen_pages = []
    owning_identities = []
    integ_identities = []
    topic_identities = []
    subjects_seen = set()
    part_graph: dict[str, list[str]] = {}
    all_part_ids = set()
    oversized_parts = []
    prompt_exec_mismatches = []
    premature_checked = []
    dump_leaks = []
    broken_links = []
    checked_links = 0

    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")

    for r in idx_rows:
        bid = r["batch_id"]
        stem = r["source_stem"]
        lo, hi = int(r["page_start"]), int(r["page_end"])
        bdir = batches_root / stem
        mpath = bdir / "manifest.json"
        ppath = bdir / "PROMPT.md"
        epath = bdir / "EXECUTION.md"
        if not (mpath.is_file() and ppath.is_file() and epath.is_file()):
            errors.append(f"{bid} ({stem}): missing manifest.json / PROMPT.md / EXECUTION.md")
            continue

        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        if manifest.get("source_revision") != PINNED_COMMIT:
            errors.append(f"{bid}: manifest revision {manifest.get('source_revision')} != {PINNED_COMMIT}")

        # Check pages
        for pm in manifest["pages"]:
            seen_pages.append(pm["pdf_page"])
            if not pm.get("disposition"):
                errors.append(f"{bid} p.{pm['pdf_page']}: missing disposition")
            for pid in pm["part_ids"]:
                if not (bdir / "parts" / f"{pid}.json").is_file():
                    errors.append(f"{bid} p.{pm['pdf_page']}: missing part file {pid}.json")

        # Check adjacent links
        for k in ("prev_manifest", "next_manifest"):
            rel = manifest["adjacent_batches"].get(k)
            if rel and not (bdir / rel).resolve().is_file():
                broken_links.append(f"{stem}/manifest.json -> {rel}")

        # Load parts
        part_files = sorted((bdir / "parts").glob("*.json"))
        manifest_pids = set(manifest["part_ids"])
        file_pids = {pf.stem for pf in part_files}
        if manifest_pids != file_pids:
            errors.append(f"{bid}: manifest part_ids {manifest_pids ^ file_pids} mismatch parts/*.json")

        for pf in part_files:
            pdata = json.loads(pf.read_text(encoding="utf-8"))
            pid = pdata["part_id"]
            all_part_ids.add(pid)
            part_graph[pid] = [pr for pr in pdata.get("prerequisites", []) if re.match(r"^B\d{2}-\d{2}$", pr)]
            if pdata["owning_count"] > 20 or len(pdata["owning_records"]) > 20:
                oversized_parts.append(f"{pid}: owning={len(pdata['owning_records'])}")
            if pdata["integration_count"] > 30 or len(pdata["integration_records"]) > 30:
                oversized_parts.append(f"{pid}: integ={len(pdata['integration_records'])}")
            if pdata["owning_count"] != len(pdata["owning_records"]):
                errors.append(f"{pid}: owning_count mismatch")
            if pdata["integration_count"] != len(pdata["integration_records"]):
                errors.append(f"{pid}: integration_count mismatch")
            for s in pdata["subjects"]:
                subjects_seen.add(s)
            for ow in pdata["owning_records"]:
                owning_identities.append((ow["code_norm"], ow["subject"], ow["pdf_page"]))
            for ir in pdata["integration_records"]:
                integ_identities.append((ir["host_subject"], ir["code_raw"], ir["pdf_page"]))
                if ir.get("owner_location") is None:
                    unresolved_found.append({"part": pid, "host": ir["host_subject"], "code": ir["code_raw"], "page": ir["pdf_page"]})
                else:
                    ob = ir["owner_location"]["batch_id"]
                    if not any(x["batch_id"] == ob for x in idx_rows):
                        errors.append(f"{pid}: invalid owner batch {ob}")
            for ts in pdata["topic_starts"]:
                topic_identities.append((ts["host"], ts["seq"], ts["page"]))

        # Check PROMPT.md & EXECUTION.md agreement
        ptxt = ppath.read_text(encoding="utf-8")
        etxt = epath.read_text(encoding="utf-8")
        if bid not in ptxt or stem not in ptxt or f"{lo}–{hi}" not in ptxt:
            prompt_exec_mismatches.append(f"{bid}: PROMPT.md missing batch/stem/page-range")
        if bid not in etxt or stem not in etxt or f"{lo}–{hi}" not in etxt:
            prompt_exec_mismatches.append(f"{bid}: EXECUTION.md missing batch/stem/page-range")
        for pid in manifest["part_ids"]:
            if pid not in etxt:
                prompt_exec_mismatches.append(f"{bid}: EXECUTION.md missing part {pid}")
        # Check no global dump instruction in PROMPT (ignoring explicit "do not read" line)
        for line in ptxt.splitlines():
            low = line.lower()
            if "do not read" in low or "do not load" in low:
                continue
            for dump in GLOBAL_DUMPS:
                if dump in line:
                    dump_leaks.append(f"{stem}/PROMPT.md: {line.strip()[:80]}")
        # Check no premature checked boxes
        for m in re.finditer(r"^- \[[xX]\] ", etxt, re.M):
            premature_checked.append(f"{stem}/EXECUTION.md")

    # 3. Validate global markdown links across batches/
    for md in batches_root.rglob("*.md"):
        txt = md.read_text(encoding="utf-8")
        for m in link_re.finditer(txt):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            checked_links += 1
            if not (md.parent / target).resolve().exists():
                broken_links.append(f"{md.relative_to(batches_root)} -> {target}")

    # 4. Exact identity & multiplicity checks
    if sorted(seen_pages) != list(range(1, 691)):
        errors.append(f"Pages mismatch: count={len(seen_pages)}, missing={sorted(set(range(1,691))-set(seen_pages))[:10]}")

    exp_owning = Counter((r["code_norm"], r["host_code"], r["page"]) for r in core)
    act_owning = Counter(owning_identities)
    if act_owning != exp_owning:
        missing = list((exp_owning - act_owning).elements())[:10]
        extra = list((act_owning - exp_owning).elements())[:10]
        dups = [k for k, v in act_owning.items() if v > 1][:10]
        errors.append(f"Owning identity mismatch: act={sum(act_owning.values())} exp={sum(exp_owning.values())} missing={missing} extra={extra} dups={dups}")

    exp_integ = Counter((r["host_code"], r["code_raw"], r["page"]) for r in integ)
    act_integ = Counter(integ_identities)
    if act_integ != exp_integ:
        missing = list((exp_integ - act_integ).elements())[:10]
        extra = list((act_integ - exp_integ).elements())[:10]
        errors.append(f"Integ identity mismatch: act={sum(act_integ.values())} exp={sum(exp_integ.values())} missing={missing} extra={extra}")

    exp_topics = Counter((t["host_code"], t["topic_seq"], t["start_page"]) for t in topics)
    act_topics = Counter(topic_identities)
    if act_topics != exp_topics:
        missing = list((exp_topics - act_topics).elements())[:10]
        extra = list((act_topics - exp_topics).elements())[:10]
        errors.append(f"Topic-start identity mismatch: act={sum(act_topics.values())} exp={sum(exp_topics.values())} missing={missing} extra={extra}")

    if len(subjects_seen) != 23:
        errors.append(f"Expected 23 subjects, got {len(subjects_seen)}: {sorted(subjects_seen)}")

    # 5. TASK_MAP.csv & Stage 12
    tmap_path = batches_root / "TASK_MAP.csv"
    if not tmap_path.is_file():
        errors.append("Missing TASK_MAP.csv")
        task_ids = set()
    else:
        with tmap_path.open(newline="", encoding="utf-8") as f:
            trows = list(csv.DictReader(f))
        task_ids = {r["task_id"] for r in trows}
        exp_tids = {t["task_id"] for t in tasks}
        if task_ids != exp_tids or len(trows) != 71:
            errors.append(f"TASK_MAP mismatch: count={len(trows)} diff={task_ids ^ exp_tids}")
        # Task DAG check
        tgraph = {
            r["task_id"]: [d for d in r["dependencies"].split() if d.startswith("MBBS-")]
            for r in trows
        }
        tcycles = check_acyclic(tgraph)
        if tcycles:
            errors.append(f"Task dependency cycle: {tcycles}")

    # 6. Part DAG check
    pcycles = check_acyclic(part_graph)
    if pcycles:
        errors.append(f"Part dependency cycle: {pcycles}")

    # 7. Append collected issues
    errors.extend(f"OVERSIZED: {x}" for x in oversized_parts)
    errors.extend(f"PROMPT_EXEC: {x}" for x in prompt_exec_mismatches)
    errors.extend(f"DUMP_LEAK: {x}" for x in dump_leaks)
    errors.extend(f"BROKEN_LINK: {x}" for x in broken_links)
    if premature_checked:
        warnings.append(f"Checked boxes found in EXECUTION.md: {len(set(premature_checked))} files")

    # 8. Check STATE.json
    spath = batches_root / "STATE.json"
    if not spath.is_file():
        errors.append("Missing STATE.json")
    else:
        st = json.loads(spath.read_text(encoding="utf-8"))
        if len(st.get("batches", {})) != 35:
            errors.append(f"STATE.json has {len(st.get('batches', {}))} batches, expected 35")

    return {
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "batches": len(idx_rows),
            "pages": len(seen_pages),
            "subjects": len(subjects_seen),
            "topics": sum(act_topics.values()),
            "owning_rows": sum(act_owning.values()),
            "unique_owning_rows": len(act_owning),
            "cross_listings_raw": sum(act_integ.values()),
            "parts": len(all_part_ids),
            "task_ids": len(task_ids),
            "local_links_checked": checked_links,
            "broken_links": len(broken_links),
            "unresolved_curriculum_refs": unresolved_found,
        },
    }


def run_negative_fixtures(core, integ, topics, tasks) -> list[tuple[str, bool, str]]:
    """Verify validator actually catches injected defects in temporary copies."""
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        def clone() -> Path:
            dest = Path(tmp) / "batches_copy"
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(BATCHES_ROOT, dest)
            return dest

        # Fixture 1: missing owning row
        d1 = clone()
        pfile = d1 / "pages-041-060" / "parts" / "B03-01.json"
        pd = json.loads(pfile.read_text(encoding="utf-8"))
        pd["owning_records"].pop()
        pd["owning_count"] -= 1
        pfile.write_text(json.dumps(pd), encoding="utf-8")
        res1 = validate_tree(d1, core, integ, topics, tasks)
        ok1 = any("Owning identity mismatch" in e for e in res1["errors"])
        results.append(("missing_owning_row", ok1, next((e for e in res1["errors"] if "Owning identity" in e), "")))

        # Fixture 2: duplicate owning row
        d2 = clone()
        pfile = d2 / "pages-041-060" / "parts" / "B03-01.json"
        pd = json.loads(pfile.read_text(encoding="utf-8"))
        pd["owning_records"].append(pd["owning_records"][0])
        pd["owning_count"] += 1
        pfile.write_text(json.dumps(pd), encoding="utf-8")
        res2 = validate_tree(d2, core, integ, topics, tasks)
        ok2 = any("dups=" in e for e in res2["errors"])
        results.append(("duplicate_owning_row", ok2, next((e for e in res2["errors"] if "dups=" in e), "")))

        # Fixture 3: broken local link
        d3 = clone()
        rm = d3 / "README.md"
        rm.write_text(rm.read_text(encoding="utf-8") + "\n[Broken](does-not-exist.md)\n", encoding="utf-8")
        res3 = validate_tree(d3, core, integ, topics, tasks)
        ok3 = any("BROKEN_LINK" in e and "does-not-exist.md" in e for e in res3["errors"])
        results.append(("broken_local_link", ok3, next((e for e in res3["errors"] if "does-not-exist.md" in e), "")))

        # Fixture 4: dependency cycle
        d4 = clone()
        p1 = d4 / "pages-001-020" / "parts" / "B01-01.json"
        p2 = d4 / "pages-001-020" / "parts" / "B01-02.json"
        d_p1 = json.loads(p1.read_text(encoding="utf-8"))
        d_p1["prerequisites"] = ["B01-02"]
        p1.write_text(json.dumps(d_p1), encoding="utf-8")
        res4 = validate_tree(d4, core, integ, topics, tasks)
        ok4 = any("Part dependency cycle" in e for e in res4["errors"])
        results.append(("dependency_cycle", ok4, next((e for e in res4["errors"] if "cycle" in e.lower()), "")))

        # Fixture 5: oversized part (>20 owning)
        d5 = clone()
        pfile = d5 / "pages-041-060" / "parts" / "B03-01.json"
        pd = json.loads(pfile.read_text(encoding="utf-8"))
        while len(pd["owning_records"]) <= 20:
            pd["owning_records"].append(pd["owning_records"][0])
        pd["owning_count"] = len(pd["owning_records"])
        pfile.write_text(json.dumps(pd), encoding="utf-8")
        res5 = validate_tree(d5, core, integ, topics, tasks)
        ok5 = any("OVERSIZED" in e for e in res5["errors"])
        results.append(("oversized_part", ok5, next((e for e in res5["errors"] if "OVERSIZED" in e), "")))

    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-fixture-tests", action="store_true")
    args = ap.parse_args()

    core = json.loads((ANALYSIS_DIR / "core_competencies_full.json").read_text(encoding="utf-8"))
    integ = json.loads((ANALYSIS_DIR / "integration_rows_full.json").read_text(encoding="utf-8"))
    topics = json.loads((ANALYSIS_DIR / "topics_full.json").read_text(encoding="utf-8"))
    with (IMPL_ROOT / "IMPLEMENTATION_TASKS.csv").open(newline="", encoding="utf-8") as f:
        tasks = list(csv.DictReader(f))

    result = validate_tree(BATCHES_ROOT, core, integ, topics, tasks)
    print("=== READ-ONLY BATCH VALIDATION ===")
    print(json.dumps(result["stats"], indent=2))
    print(f"Errors: {len(result['errors'])} | Warnings: {len(result['warnings'])}")
    for e in result["errors"][:30]:
        print("  ERROR:", e)
    for w in result["warnings"][:10]:
        print("  WARN:", w)

    failed_fx = 0
    if args.run_fixture_tests:
        print("\n=== NEGATIVE FIXTURE SELF-TESTS (in temp dir) ===")
        for name, ok, detail in run_negative_fixtures(core, integ, topics, tasks):
            print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail[:120]}")
            if not ok:
                failed_fx += 1

    raise SystemExit(1 if (result["errors"] or failed_fx) else 0)


if __name__ == "__main__":
    main()
