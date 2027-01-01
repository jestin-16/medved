# 07 — Student Experience Design

## 1. End-to-End Student Flow

```mermaid
flowchart LR
  D["Student Dashboard"] --> E["MBBS Edition Selector (CBME 2018 / KUHS 2023)"]
  E --> P["Phase / Volume Overview"]
  P --> S["Subject Dashboard (23 subjects)"]
  S --> T["Topic View (412 topics)"]
  T --> C["Competency Detail (2,947 codes)"]
  C --> L["Lesson + Visual/3D/Chart"]
  C --> SIM["Clinical Simulation"]
  C --> Q["Formative Quiz / OSPE"]
  C --> LOG["Digital Logbook Entry (pre-cert)"]
  Q --> R["Result + Weak Objectives"]
  R --> REV["Revision Queue / Bookmarks"]
```

## 2. Core Screens, Reuse & Acceptance Criteria

| Screen | Proposed URL | Purpose & Key Components | Reuse |
|---|---|---|---|
| **MBBS Explorer Home** | `/curriculum/mbbs/<edition>/` | Edition badge & non-equivalence banner, global search, 3 Volumes / 23 Subject cards with Core/Cert/Progress counters | Extend `kerala_map.html` + `kerala.css` |
| **Subject Dashboard** | `/curriculum/mbbs/<edition>/<subject_code>/` | Topic list, filter chips (`Core Y`, `Non-Core`, `SH`, `Cert`, `AETCOM`, `3D`, `Flagged`), inbound/outbound integration summary | New `mbbs_subject.html` |
| **Topic & Competency Detail** | `/curriculum/mbbs/<edition>/<subject_code>/<code_slug>/` | Verbatim wording, Domain/Level/Core/Cert pills, T-L/Assess suggestions, defect/edition banner, linked lessons/resources/sims/3D models, **Harden integration chips**, **6-state progress bar**, Bookmark button | Reuse `unit_material.html` |
| **Student Dashboard** | `/dashboard/student/` | Add MBBS Subject Progress rings, "Continue learning", due spaced-repetition cards, bookmarked competencies, weak-area jump links, logbook status summary | Extend `dashboard_student.html` |
| **Practice / Quiz Builder** | `/practice/mbbs/` | Filter by Subject, Topic, Core=Y, 3D-eligible, or Image Spotter; instant rationale or timed formative modes | Extend `practice.html` & `quiz.html` |
| **Digital Logbook** | `/logbook/` | Submit non-PHI procedure/skill evidence (date, setting, role), track count (`e.g. 2/5 ECGs`), printable summary | New `logbook_student.html` |
| **Offline Saved Packs** | `/offline/` | Show storage meter (25 MB soft cap), toggle heavy media off, keep account-isolated queue | Extend `offline.html` + `offline.js` |

## 3. Text Wireframe — Competency Detail Page (`/curriculum/mbbs/cbme-2018/AN/AN44.1/`)

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ ← Human Anatomy · Anterior abdominal wall   [Edition: CBME 2018 ⓘ] [☆ Save]│
├────────────────────────────────────────────────────────────────────────────┤
│ AN44.1   [Core: Y]  [Domain: K/S]  [Level: SH]  [3D: High]  [PDF p. 67]    │
│ [Official AN44.1 competency statement — loaded locally from authorised     │
│  cbme-2018 source; omitted from this public-safe planning branch]          │
├────────────────────────────────────────────────────────────────────────────┤
│ Progress: [● Viewed] [● Lesson] [◐ Assessed 2/3] [○ Sim] [○ Observed] [○ Cert]
│ ⓘ Digital progress never grants clinical certification or university credit.│
├─────────────────────────────────────┬──────────────────────────────────────┤
│ Learning Materials                  │ Cross-Subject Integration            │
│ • [Lesson] Abdominal Planes (3D)    │ Vertical: → General Surgery (SU)     │
│ • [3D Task] Slice L1 Transpyloric   │   Cross-listed on PDF p. 571         │
│ • [Quiz] 4 MCQs + 1 Surface Hotspot │ Horizontal: —                        │
│ • [Pre-Lab] Palpation DOAP Checklist│                                      │
├─────────────────────────────────────┴──────────────────────────────────────┤
│ Practical Requirement: In-person surface-palpation DOAP session required.  │
│ Suggested (2018 PDF): Practical, Lecture, SGD, DOAP | Written/Viva/Skill   │
└────────────────────────────────────────────────────────────────────────────┘
```

## 4. Mobile, Empty, Error & Accessibility States

- **Mobile (390 px)**: Collapsible filter drawer, single-column competency cards, ≥44×44 px touch targets on 3D/spotter pins, horizontal scroll-safe tables.
- **Empty states**: Subjects with 0 authored lessons yet show syllabus details + *"Faculty content pending — ask your instructor or try AI-free revision notes"* + open links to related 3D atlas views.
- **Error states**: Missing/invalid competency codes return clean 404; offline uncached pages show retry card without losing queued progress; WebGL-unavailable browsers show static WebP posters + structured text reading.
- **Accessibility (WCAG 2.1 AA)**: Visible focus rings, semantic `<nav aria-label>`, `aria-pressed` toggles, skip link (already in `base.html`), `alt` text describing morphology (without giving away quiz answers!), keyboard orbit/zoom (`organ.js` pattern), `prefers-reduced-motion` compliance on animations.
- **Permissions**: Guests browse `public_sample` lessons and syllabus metadata freely; enrolled students save progress/bookmarks/attempts/logbooks; access strictly follows `learning/services/access.py`.
