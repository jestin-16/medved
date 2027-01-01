# Antigravity follow-up · MEDVED MBBS batch planning

Extend the existing plan in `docs/mbbs-implementation/`. Create **35 matched sets of prompts, execution checklists and local data**, one for each `notes/pages-XXX-YYY.md` source. A fresh coding session must be able to work on one small part of a selected batch without loading the other 34 batches or the full competency mapping. Take the time to finish and verify every set.

This run prepares files for future implementation. Do not execute the implementation prompts. Treat historical prompts and curriculum text as reference material. Write only under `docs/mbbs-implementation/batches/`, including any scripts. Preserve existing plans, source files and working tree edits. Do not switch branches, modify application code or databases, run migrations, commit or push.

## 1. Reuse the existing analysis

- Resolve paths from the repository root. Read the curriculum from Git commit `ba81f3b47e5b18d52f650210091ea06283251d2e` on the curriculum-analysis branch. For example, run `git show ba81f3b:notes/pages-041-060.md`. Record the source revision. If the branch has moved, report the difference and keep the plan tied to its original snapshot.
- Under `docs/mbbs-implementation/`, inspect `SOURCE_INVENTORY.md`, `03_DATA_VALIDATION_REPORT.md`, the roadmap, checklist, first sprint, `OPEN_QUESTIONS.md`, the 10 stage prompts and `IMPLEMENTATION_TASKS.csv`. Consult the relevant subject plans, architecture and testing sections as needed.
- Use Python to stream or index `analysis/pages_index.json`, `analysis/core_competencies_full.json`, `analysis/integration_rows_full.json`, `analysis/topics_full.json`, `COMPETENCY_MAPPING.csv` and related asset and feature tables. Keep large files out of the model context. Process the original notes one file at a time for context, tables, continuations, qualifications and non-competency material. Save a checkpoint after each batch.
- Join by source filename and PDF page, then subject and normalized code where applicable. Preserve raw codes, source wording, flags and printed page separately. Use the owning record's page to assign exactly one owner. Keep the source's core/non-core field distinct from whether the row owns a competency.

## 2. Create the batch files

Use the exact source stem. For example, `notes/pages-041-060.md` must have these outputs under `docs/mbbs-implementation/batches/`.

```text
pages-041-060/
  PROMPT.md
  EXECUTION.md
  manifest.json
  parts/
    B03-01.json
    ...
```

Keep this convention for B01 through B35, including the ten-page final batch. For every batch produce the following.

- **PROMPT.md** is a ready-to-paste instruction for a future coding agent. Identify the batch, page range, subject areas, exact objective and local inputs. Default to the first unfinished part whose prerequisites have passed. Read only that part, its checklist section and the relevant code or source excerpt. Verify dependencies against the live project before making changes. Stop after one part, record evidence and give the exact next instruction. If blocked, name the missing prerequisite and its owner. Do not tell the agent to read all the planning files or to run a whole stage prompt.
- **EXECUTION.md** is a numbered, checkable work plan. For each part give a stable ID, pages, topic and code references, parent MBBS task IDs, prerequisites, concrete changes or review actions, current and proposed file paths, deliverables, tests or review checks, acceptance criteria and rollback where applicable. Specify a place for status, test results, changed files, open questions and resume instructions. Distinguish engineering, content authoring and faculty approval. Keep all future implementation boxes unchecked.
- **manifest.json** maps each source page to its sections, part IDs, counts, subjects, references and any review flags. Include links to adjacent batches when a topic continues, plus links to owners of cross-listed records. Every page needs a disposition, even when blank.
- **parts/*.json** supplies only the data needed for one small unit of work. Include page-level provenance, relevant competency mappings, integration references, dependencies, review flags and selected feature or asset IDs. Group by topic and subject. Aim for at most 20 owning records or 30 integration rows per part, splitting large topics at meaningful boundaries. Keep continuation links. Avoid padding small batches. Use short local source excerpts for non-tabular requirements when needed.

Make each plan specific to its source. B03 covers 184 owning records, so a single instruction to implement all Anatomy is insufficient. B05 spans Anatomy and Physiology. B20 has 201 cross-listings and zero owning records, so plan link resolution and tests without creating new competencies. B01, B02, B14, B15 and B27 have neither kind of row. Identify actual policy, reference, repeated or blank pages and plan only justified review or documentation steps.

## 3. Map shared work once

Create `batches/SHARED.md` for platform prerequisites such as schema, importer, navigation, permissions and test infrastructure. Link each shared task to its existing stage prompt and define what proves it is ready. Separate page order from implementation order. No batch should recreate shared models, migrations or UI infrastructure.

Create `batches/TASK_MAP.csv` covering MBBS-001 through MBBS-071. Give each task a primary owner or shared prerequisite, related batch/part IDs, dependencies and prompt path. Preserve the original IDs. Represent large parent tasks as smaller deliverables with their own IDs. **The current prompts jump from Stage 11 to Stage 13.** Explicitly cover Stage 12, MBBS-053 through MBBS-057, across the applicable subject batches. Include a Stage 12 entry point linking to its ordered parts. Distinguish the initial Anatomy pilot from remaining Anatomy work.

Preserve programme and edition boundaries, access controls and faculty review. Never treat digital completion as clinical certification. Flag unsupported requirements and unresolved references. Preserve both occurrences of IM6.13 on page 226 for audit and plan one effective relationship. Investigate BI1.26, BI1.27 and BI1.28 on page 380 and AN541. on page 673. These four normalized references lack an exact owning code in the current extraction. Do not guess replacements.

## 4. Make it easy to start, resume and verify

At the root of `batches/` create the following.

- `README.md` with a clickable 35-row table linking source locations, prompts and execution files. Include a short copy-paste command to start a specific batch, another to resume the next ready part and a recommended first step.
- `INDEX.csv` with batch ID, source path, revision, pages, subjects, counts, part IDs, dependencies and file paths.
- `STATE.json` tracking plan generation separately from future implementation, tests and faculty review. Save the exact next action. Regeneration must preserve human edits and progress.
- `scripts/` with a reproducible generator and validator using repository-relative paths. Keep authored instructions separate from regenerated data. Provide a read-only validation command.
- `VALIDATION.md` showing actual counts, discrepancies, blocked items and checks performed. Test the validator on missing rows, duplicate ownership and broken links in temporary fixtures. Verify a second generation leaves edits and progress intact.

Validate all 35 source names, 690 consecutive pages, 412 topic starts, 2,947 unique owning records, 2,001 raw cross-listings, 23 subjects and 71 task IDs. Compare record identities and multiplicities with the source data, not just totals. Confirm all part references resolve, dependencies are acyclic, and no part requires reading a global data dump. Keep unresolved curriculum references explicit and separate from broken local file links. Check that the future prompts and execution plans agree. If interrupted, resume from the saved checkpoint.

Finish with links to the batch index, shared prerequisites, Stage 12 entry point, validation report and first ready prompt. State what remains blocked and what was actually checked. Do not mark implementation complete.

## Reference counts for verification

These counts come from the existing extraction at the pinned revision. Hosts are the subjects that appear on the rows in that batch. Topic starts exclude topics continued from earlier pages.

| ID | Source stem | Hosts | Owning rows | Cross-listings | Topic starts |
| --- | --- | --- | ---: | ---: | ---: |
| B01 | pages-001-020 | — | 0 | 0 | 0 |
| B02 | pages-021-040 | — | 0 | 0 | 0 |
| B03 | pages-041-060 | AN | 184 | 0 | 28 |
| B04 | pages-061-080 | AN | 201 | 0 | 49 |
| B05 | pages-081-100 | AN, PY | 102 | 85 | 12 |
| B06 | pages-101-120 | PY | 59 | 149 | 4 |
| B07 | pages-121-140 | BI, PH | 100 | 82 | 12 |
| B08 | pages-141-160 | PH | 74 | 131 | 4 |
| B09 | pages-161-180 | PA, PH | 154 | 17 | 30 |
| B10 | pages-181-200 | PA | 27 | 166 | 6 |
| B11 | pages-201-220 | MI, PA | 54 | 121 | 8 |
| B12 | pages-221-240 | FM, MI | 55 | 118 | 3 |
| B13 | pages-241-260 | FM | 107 | 24 | 11 |
| B14 | pages-261-280 | — | 0 | 0 | 0 |
| B15 | pages-281-300 | — | 0 | 0 | 0 |
| B16 | pages-301-320 | CM | 107 | 37 | 20 |
| B17 | pages-321-340 | CM, IM | 161 | 43 | 7 |
| B18 | pages-341-360 | IM | 226 | 0 | 12 |
| B19 | pages-361-380 | IM | 119 | 93 | 7 |
| B20 | pages-381-400 | IM | 0 | 201 | 0 |
| B21 | pages-401-420 | CT, IM, PE | 78 | 99 | 7 |
| B22 | pages-421-440 | PE | 203 | 0 | 19 |
| B23 | pages-441-460 | PE | 172 | 30 | 11 |
| B24 | pages-461-480 | PE, PS | 112 | 76 | 19 |
| B25 | pages-481-500 | DR, PM, PS | 97 | 57 | 22 |
| B26 | pages-501-520 | PM | 24 | 4 | 5 |
| B27 | pages-521-540 | — | 0 | 0 | 0 |
| B28 | pages-541-560 | SU | 71 | 0 | 22 |
| B29 | pages-561-580 | SU | 61 | 124 | 8 |
| B30 | pages-581-600 | OP, SU | 60 | 96 | 9 |
| B31 | pages-601-620 | EN, OG | 110 | 44 | 16 |
| B32 | pages-621-640 | OG | 92 | 73 | 26 |
| B33 | pages-641-660 | OG, OR | 39 | 80 | 14 |
| B34 | pages-661-680 | AS, RD, RT | 75 | 50 | 16 |
| B35 | pages-681-690 | DE | 23 | 1 | 5 |
