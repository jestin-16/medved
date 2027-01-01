"""Read-only cross-check of the planning files against Git and the shared backlog."""
import csv
import io
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[2]
REV = "ba81f3b47e5b18d52f650210091ea06283251d2e"
FIELDS = ("code_raw", "wording", "domain", "level", "core_source_field", "tl_methods",
          "assessment_methods", "cert_required_col_h", "vertical_integration", "horizontal_integration")
WAVES = {"053":"AN", "054":"PY BI", "055":"PA PH MI", "056":"IM PE SU OG CM CT OR OP DR",
         "057":"FM PS EN AS PM RD RT DE"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def read(path):
    return json.loads((BASE / path).read_text())


def rows(name):
    with (BASE / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def same(actual, expected, label):
    if actual != expected:
        if isinstance(actual, Counter):
            actual, expected = list((actual-expected).elements())[:2], list((expected-actual).elements())[:2]
        raise ValueError(f"{label} mismatch: {str(actual)[:250]} vs {str(expected)[:250]}")


def main():
    files = git("ls-tree", "-r", "--name-only", REV, "notes").splitlines()
    index = rows("INDEX.csv")
    same([r["source_path"] for r in index], files, "source inventory")
    same(len(files), 35, "batch count")
    state = read("STATE.json")
    tasks = {r["task_id"]: r for r in rows("../IMPLEMENTATION_TASKS.csv")}
    same(set(tasks), set(state["tasks"]), "task tracking")
    same(len(tasks), 71, "task count")
    mapping = rows("../COMPETENCY_MAPPING.csv")
    source = list(csv.DictReader(io.StringIO(git("show", REV + ":competencies.csv"))))
    maps = {r["competency_code"]:r for r in mapping}
    same((len(mapping), len(maps)), (2947,2947), "mapping cardinality")
    features = {r["feature_id"] for r in rows("../FEATURE_MATRIX.csv")}
    assets = {r["asset_name"] for r in rows("../ASSET_REQUIREMENTS.csv")}
    parts, owners, topics = {}, {}, []
    by_task = defaultdict(set)
    source_rows, part_rows, raw_codes = Counter(), Counter(), Counter()
    all_pages = []
    for i, row in enumerate(index, 1):
        stem, batch = row["source_stem"], f"B{i:02}"
        manifest = read(stem + "/manifest.json")
        ids = row["part_ids"].split()
        same((batch, ids, len(ids)), (manifest["batch_id"], manifest["part_ids"], int(row["part_count"])), stem)
        same(set(ids), set(state["batches"][batch]["parts"]), batch + " state")
        same(row["source_revision"], REV, stem)
        for key in ("prompt_path","execution_path","manifest_path"):
            same((ROOT / row[key]).parent, BASE / stem, key)
            same((ROOT / row[key]).is_file(), True, key)
        prompt = (BASE / stem / "PROMPT.md").read_text()
        execution = (BASE / stem / "EXECUTION.md").read_text()
        same(re.findall(r"^(B\d+-\d+) \|",prompt,re.M), ids, batch + " prompt")
        same(re.findall(r"^## Part `(B\d+-\d+)`",execution,re.M), ids, batch + " checklist")
        pages = []
        for line in git("show", REV + ":" + row["source_path"]).splitlines():
            if match := re.match(r"## PDF Page (\d+)",line):
                pages.append(int(match[1]))
            if re.match(r"^\|\s*[A-Z]{2}[\s.`]*\d",line):
                cells = tuple(c.strip().replace(r"\|","|") for c in re.split(r"(?<!\\)\|",line.strip()[1:-1]))
                source_rows[stem, pages[-1], cells] += 1
        same(pages, list(range(int(row["page_start"]),int(row["page_end"])+1)), stem+" page range")
        same([p["pdf_page"] for p in manifest["pages"]],pages,stem+" manifest pages")
        all_pages.extend(pages)
        for pid in ids:
            p = read(f"{stem}/parts/{pid}.json")
            same((p["part_id"],p["source_revision"],p["source_stem"],p["batch_id"]),(pid,REV,stem,batch),pid)
            parts[pid] = p
            same(set(p["feature_ids"])-features,set(),pid+" features")
            same(set(p["asset_refs"])-assets,set(),pid+" assets")
            same(set(p["pages"])-set(pages),set(),pid+" range")
            gates = ", ".join(p["prerequisites"])
            same(next(l for l in prompt.splitlines() if l.startswith(pid+" |")).endswith("| "+gates),True,pid+" gates")
            block = execution.split("## Part `"+pid+"`")[1].split("## Part `")[0]
            for tid in p["parent_task_ids"]:
                by_task[tid].add(pid)
                same(tid in tasks and tid in block,True,pid+" task")
            for dep in p["prerequisites"]:
                same(dep in block,True,pid+" checklist gate "+dep)
                if dep.startswith("MBBS-"):
                    same(dep in tasks,True,dep)
                elif dep.startswith("S"):
                    same("| `"+dep+"` |" in (BASE/"SHARED.md").read_text(),True,dep)
                else:
                    same(dep in parts and dep!=pid,True,dep)
            for t in p["topic_starts"]:
                topics.append((t["host"], t["seq"], t["page"],t["topic"]))
            for r in p["owning_records"] + p["integration_records"]:
                part_rows[stem,r["pdf_page"],tuple(r[k] for k in FIELDS)] += 1
                same(r["code_norm"],re.sub(r"\s+","",r["code_raw"].replace("`","")),pid+" code")
            for r in p["owning_records"]:
                code,host = r["code_norm"], r["subject"]
                same(code in owners,False,code+" duplicate")
                owners[code] = (batch,r["pdf_page"],host)
                raw_codes[r["pdf_page"],r["code_raw"],r["wording"]] += 1
                m = maps[code]
                same((host,r["pdf_page"],r["wording"]),(m["subject_code"],int(m["source_pdf_page"]),m["competency_description"]),code)
                same(str(r["topic_seq"]),m["topic_seq"],code+" topic sequence")
                same(r["core_source_field"],m["core_status"],code+" core flag")
                for field in ("topic","domain","level","tl_methods","assessment_methods","cert_required_col_h",
                              "vertical_integration","horizontal_integration","existing_content_reference","recommended_learning_format","recommended_medved_feature",
                              "practical_training_req","faculty_supervision_req","required_educational_assets"):
                    same(r[field],m[field],code+" "+field)
                pilot = bool(re.fullmatch(r"AN(?:1\.1|2[1-5]\.\d+|44\.1|51\.[12]|55\.1)",code))
                same(p["is_pilot_slice"],pilot,pid+" mixed pilot "+code)
                task = "MBBS-028" if pilot else next("MBBS-"+k for k,v in WAVES.items() if host in v.split())
                same(task in p["parent_task_ids"],True,code+" track")
                same("`"+code+"`" in block,True,pid+" checklist code "+code)
        for page in manifest["pages"]:
            n = page["pdf_page"]
            same(page["part_ids"],[pid for pid in ids if n in parts[pid]["pages"]],f"p.{n} parts")
            for kind in ("owning","integration"):
                same(page[kind+"_count"],sum(r["pdf_page"]==n for pid in ids for r in parts[pid][kind+"_records"]),f"p.{n} {kind}")
        for key,field in (("owning_rows","owning_records"),("cross_listings","integration_records"),("topic_starts","topic_starts")):
            total = sum(len(parts[pid][field]) for pid in ids)
            same((int(row[key]),manifest["counts"][key]),(total,total),batch+" "+key)
    same(all_pages,list(range(1,691)),"pages")
    same(part_rows,source_rows,"raw 10-column Git tables")
    same(raw_codes,Counter((int(r["page"]),r["code"],r["wording"]) for r in source),"source CSV")
    same(Counter(topics),Counter((t["host_code"],t["topic_seq"],t["start_page"],t["topic"]) for t in read("../analysis/topics_full.json")),"topics")
    outcomes, seen = Counter(), set()
    for pid,p in parts.items():
        for r in p["integration_records"]:
            code = r["code_norm"]
            loc = owners.get(code)
            same(r["owner_location"],dict(zip(("batch_id","pdf_page","subject"),loc)) if loc else None,pid+" owner "+code)
            key = (r["host_subject"],code)
            action = "unresolved_hold" if not loc else "audit_only_duplicate" if key in seen else "create_link"
            same(r["effective_relationship"],action,pid+" "+code)
            seen.add(key)
            outcomes[action] += 1
    same(outcomes,Counter(create_link=1996,unresolved_hold=4,audit_only_duplicate=1),"link handling")
    by_task["MBBS-032"] = by_task["MBBS-028"]
    for row in rows("TASK_MAP.csv"):
        same(row["title"],tasks[row["task_id"]]["title"],row["task_id"]+" title")
        for dep in row["dependencies"].split():
            same(dep == "None" or dep in tasks,True,dep+" dependency")
        tid = row["task_id"]
        same(row["related_part_ids"].split(),sorted(by_task[tid]),tid+" parts")
        same(row["dependencies"],tasks[tid]["depends_on"],tid+" dependencies")
        same((ROOT/row["prompt_path"]).is_file(),True,tid+" prompt")
    pilot = [r for p in parts.values() if p["is_pilot_slice"] for r in p["owning_records"]]
    same(Counter(r["core_source_field"] for r in pilot),Counter(Y=38,N=7),"pilot scope")
    stage = (BASE/"STAGE12.md").read_text()
    for k in WAVES:
        tid = "MBBS-"+k
        block = stage.split("## "+tid+" ")[1].split("\n## ")[0]
        same(Counter(re.findall(r"`(B\d+-\d+)`",block)),Counter(by_task[tid]),tid+" expansion")
    same((len(parts),len(owners),len(topics)),(293,2947,412),"plan totals")
    print("PASS | 35 batches | 690 pages | 293 parts | 412 topics | 71 tasks")
    print("Matched 4,948 full Markdown table rows and 2,947 CSV owner codes, pages and descriptions")
    print("Cross-listings:",dict(outcomes))
    print("Verified pilot separation, Stage 12 membership, prompt gates, state IDs, assets and features")


if __name__ == "__main__":
    main()
