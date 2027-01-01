# MEDVED MBBS 35-Batch Execution Package (`batches/`)

> **Source revision pinned**: `ba81f3b47e5b18d52f650210091ea06283251d2e` (`origin/curriculum-analysis`).  
> **Status**: Plan generation **complete** (35 batches, **293 parts**). Application implementation **not started** (see [`STATE.json`](STATE.json)).

## Key Entry Points
- [`SHARED.md`](SHARED.md) — Platform prerequisites (`S1-BASELINE`–`S16-READY`) separating page order from implementation order
- [`STAGE12.md`](STAGE12.md) — **Stage 12 entry point** (`MBBS-053`–`MBBS-057`, 196 ordered owning parts across Waves 2–5)
- [`TASK_MAP.csv`](TASK_MAP.csv) — All 71 tasks (`MBBS-001`–`MBBS-071`) mapped to owners, parts, deps & prompts
- [`INDEX.csv`](INDEX.csv) — Machine-readable 35-batch index
- [`STATE.json`](STATE.json) — Live plan / implementation / test / faculty-review state (edit-preserving on regeneration)
- [`VALIDATION.md`](VALIDATION.md) — Full identity/multiplicity audit, unresolved anomalies & negative-fixture test report
- [`scripts/`](scripts/) — Reproducible generator (`generate_batches.py`) & read-only validator (`validate_batches.py`)

## First future session

Start with [the delivery plan](../DELIVERY_PLAN.md) and [MBBS-004](../prompts/00_baseline.md). For review only, read [the audit](VALIDATION.md). An empty progress record cannot satisfy a prerequisite. Use the exact task or part under review. The first learner activity after the catalogue, explorer and syllabus gates is [B03-01](pages-041-060/PROMPT.md).

## Read-only checks from the repository root

```bash
python3 docs/mbbs-implementation/batches/scripts/review_plan.py
python3 docs/mbbs-implementation/batches/scripts/validate_batches.py --run-fixture-tests
```

The generator preserves the Markdown and progress by default. Its force option replaces authored prompts and execution records. Review any planned regeneration in a disposable copy before replacing human edits.

## All 35 Batches (Exact Source Stems)

| ID | Source | PDF pp. | Hosts | Owning | Cross-List | Topics | Parts | Prompt | Execution |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| **B01** | `notes/pages-001-020.md` | 1–20 | — | 0 | 0 | 0 | 2 | [PROMPT](pages-001-020/PROMPT.md) | [EXECUTION](pages-001-020/EXECUTION.md) |
| **B02** | `notes/pages-021-040.md` | 21–40 | — | 0 | 0 | 0 | 3 | [PROMPT](pages-021-040/PROMPT.md) | [EXECUTION](pages-021-040/EXECUTION.md) |
| **B03** | `notes/pages-041-060.md` | 41–60 | AN | 184 | 0 | 28 | 14 | [PROMPT](pages-041-060/PROMPT.md) | [EXECUTION](pages-041-060/EXECUTION.md) |
| **B04** | `notes/pages-061-080.md` | 61–80 | AN | 201 | 0 | 49 | 15 | [PROMPT](pages-061-080/PROMPT.md) | [EXECUTION](pages-061-080/EXECUTION.md) |
| **B05** | `notes/pages-081-100.md` | 81–100 | AN,PY | 102 | 85 | 12 | 11 | [PROMPT](pages-081-100/PROMPT.md) | [EXECUTION](pages-081-100/EXECUTION.md) |
| **B06** | `notes/pages-101-120.md` | 101–120 | PY | 59 | 149 | 4 | 9 | [PROMPT](pages-101-120/PROMPT.md) | [EXECUTION](pages-101-120/EXECUTION.md) |
| **B07** | `notes/pages-121-140.md` | 121–140 | BI,PH | 100 | 82 | 12 | 10 | [PROMPT](pages-121-140/PROMPT.md) | [EXECUTION](pages-121-140/EXECUTION.md) |
| **B08** | `notes/pages-141-160.md` | 141–160 | PH | 74 | 131 | 4 | 10 | [PROMPT](pages-141-160/PROMPT.md) | [EXECUTION](pages-141-160/EXECUTION.md) |
| **B09** | `notes/pages-161-180.md` | 161–180 | PA,PH | 154 | 17 | 30 | 11 | [PROMPT](pages-161-180/PROMPT.md) | [EXECUTION](pages-161-180/EXECUTION.md) |
| **B10** | `notes/pages-181-200.md` | 181–200 | PA | 27 | 166 | 6 | 8 | [PROMPT](pages-181-200/PROMPT.md) | [EXECUTION](pages-181-200/EXECUTION.md) |
| **B11** | `notes/pages-201-220.md` | 201–220 | MI,PA | 54 | 121 | 8 | 8 | [PROMPT](pages-201-220/PROMPT.md) | [EXECUTION](pages-201-220/EXECUTION.md) |
| **B12** | `notes/pages-221-240.md` | 221–240 | FM,MI | 55 | 118 | 3 | 8 | [PROMPT](pages-221-240/PROMPT.md) | [EXECUTION](pages-221-240/EXECUTION.md) |
| **B13** | `notes/pages-241-260.md` | 241–260 | FM | 107 | 24 | 11 | 9 | [PROMPT](pages-241-260/PROMPT.md) | [EXECUTION](pages-241-260/EXECUTION.md) |
| **B14** | `notes/pages-261-280.md` | 261–280 | — | 0 | 0 | 0 | 1 | [PROMPT](pages-261-280/PROMPT.md) | [EXECUTION](pages-261-280/EXECUTION.md) |
| **B15** | `notes/pages-281-300.md` | 281–300 | — | 0 | 0 | 0 | 1 | [PROMPT](pages-281-300/PROMPT.md) | [EXECUTION](pages-281-300/EXECUTION.md) |
| **B16** | `notes/pages-301-320.md` | 301–320 | CM | 107 | 37 | 20 | 8 | [PROMPT](pages-301-320/PROMPT.md) | [EXECUTION](pages-301-320/EXECUTION.md) |
| **B17** | `notes/pages-321-340.md` | 321–340 | CM,IM | 161 | 43 | 7 | 14 | [PROMPT](pages-321-340/PROMPT.md) | [EXECUTION](pages-321-340/EXECUTION.md) |
| **B18** | `notes/pages-341-360.md` | 341–360 | IM | 226 | 0 | 12 | 16 | [PROMPT](pages-341-360/PROMPT.md) | [EXECUTION](pages-341-360/EXECUTION.md) |
| **B19** | `notes/pages-361-380.md` | 361–380 | IM | 119 | 93 | 7 | 12 | [PROMPT](pages-361-380/PROMPT.md) | [EXECUTION](pages-361-380/EXECUTION.md) |
| **B20** | `notes/pages-381-400.md` | 381–400 | IM | 0 | 201 | 0 | 7 | [PROMPT](pages-381-400/PROMPT.md) | [EXECUTION](pages-381-400/EXECUTION.md) |
| **B21** | `notes/pages-401-420.md` | 401–420 | CT,IM,PE | 78 | 99 | 7 | 9 | [PROMPT](pages-401-420/PROMPT.md) | [EXECUTION](pages-401-420/EXECUTION.md) |
| **B22** | `notes/pages-421-440.md` | 421–440 | PE | 203 | 0 | 19 | 12 | [PROMPT](pages-421-440/PROMPT.md) | [EXECUTION](pages-421-440/EXECUTION.md) |
| **B23** | `notes/pages-441-460.md` | 441–460 | PE | 172 | 30 | 11 | 13 | [PROMPT](pages-441-460/PROMPT.md) | [EXECUTION](pages-441-460/EXECUTION.md) |
| **B24** | `notes/pages-461-480.md` | 461–480 | PE,PS | 112 | 76 | 19 | 10 | [PROMPT](pages-461-480/PROMPT.md) | [EXECUTION](pages-461-480/EXECUTION.md) |
| **B25** | `notes/pages-481-500.md` | 481–500 | DR,PM,PS | 97 | 57 | 22 | 10 | [PROMPT](pages-481-500/PROMPT.md) | [EXECUTION](pages-481-500/EXECUTION.md) |
| **B26** | `notes/pages-501-520.md` | 501–520 | PM | 24 | 4 | 5 | 3 | [PROMPT](pages-501-520/PROMPT.md) | [EXECUTION](pages-501-520/EXECUTION.md) |
| **B27** | `notes/pages-521-540.md` | 521–540 | — | 0 | 0 | 0 | 1 | [PROMPT](pages-521-540/PROMPT.md) | [EXECUTION](pages-521-540/EXECUTION.md) |
| **B28** | `notes/pages-541-560.md` | 541–560 | SU | 71 | 0 | 22 | 5 | [PROMPT](pages-541-560/PROMPT.md) | [EXECUTION](pages-541-560/EXECUTION.md) |
| **B29** | `notes/pages-561-580.md` | 561–580 | SU | 61 | 124 | 8 | 9 | [PROMPT](pages-561-580/PROMPT.md) | [EXECUTION](pages-561-580/EXECUTION.md) |
| **B30** | `notes/pages-581-600.md` | 581–600 | OP,SU | 60 | 96 | 9 | 8 | [PROMPT](pages-581-600/PROMPT.md) | [EXECUTION](pages-581-600/EXECUTION.md) |
| **B31** | `notes/pages-601-620.md` | 601–620 | EN,OG | 110 | 44 | 16 | 9 | [PROMPT](pages-601-620/PROMPT.md) | [EXECUTION](pages-601-620/EXECUTION.md) |
| **B32** | `notes/pages-621-640.md` | 621–640 | OG | 92 | 73 | 26 | 9 | [PROMPT](pages-621-640/PROMPT.md) | [EXECUTION](pages-621-640/EXECUTION.md) |
| **B33** | `notes/pages-641-660.md` | 641–660 | OG,OR | 39 | 80 | 14 | 6 | [PROMPT](pages-641-660/PROMPT.md) | [EXECUTION](pages-641-660/EXECUTION.md) |
| **B34** | `notes/pages-661-680.md` | 661–680 | AS,RD,RT | 75 | 50 | 16 | 9 | [PROMPT](pages-661-680/PROMPT.md) | [EXECUTION](pages-661-680/EXECUTION.md) |
| **B35** | `notes/pages-681-690.md` | 681–690 | DE | 23 | 1 | 5 | 3 | [PROMPT](pages-681-690/PROMPT.md) | [EXECUTION](pages-681-690/EXECUTION.md) |
