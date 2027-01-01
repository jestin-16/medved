# 06 — Database Design & Schema Evolution

## 1. Entity-Relationship Diagram (Proposed Additive Schema)

```mermaid
erDiagram
  Programme ||--o{ CurriculumEdition : "has editions"
  CurriculumEdition ||--o{ ProfessionalPhase : "organises"
  CurriculumEdition ||--o{ Subject : "contains"
  ProfessionalPhase ||--o{ Subject : "groups (optional)"
  Subject ||--o{ Topic : "contains"
  Topic ||--o{ Competency : "lists"
  Competency ||--o{ CompetencyIntegration : "source/target"
  Competency ||--o{ CurriculumLink : "maps (nullable)"
  CurriculumLink }o--o| Lesson : "targets"
  CurriculumLink }o--o| CourseResource : "targets"
  CurriculumLink }o--o| Simulation : "targets"
  Competency }o--o{ Question : "assesses (M2M)"
  Competency }o--o{ Simulation : "trains (M2M)"
  Competency ||--o{ LogbookEntry : "logged for"
  LogbookEntry ||--o| CompetencySignOff : "verified by"
  Competency ||--o{ CompetencyBookmark : "saved by"
  Course ||--o{ Lesson : "owns"
  Lesson ||--o{ Question : "contains"
  Lesson ||--o{ Attempt : "records snapshot"
  Lesson ||--o{ LessonProgress : "tracks viewed/done"
  AssetAttribution }o--o{ CourseResource : "documents"
```

## 2. Detailed Model Specifications (All Additive — Migrations `0009+`)

### A. `Programme` *(new)*
- **Purpose**: Top-level academic programme (`mbbs`, `nursing`, `bpt`, `mlt`).
- **Fields**: `slug` (SlugField, unique), `name` (CharField 120), `short_name` (CharField 40), `description` (TextField, blank), `is_active` (bool, default True).
- **Example**: `slug="mbbs"`, `name="Bachelor of Medicine and Bachelor of Surgery"`.

### B. `CurriculumEdition` *(new)*
- **Purpose**: Immutable regulatory/syllabus edition (`cbme-2018`, `kuhs-mbbs-2023`, `kuhs-nursing-2021`).
- **Fields**: `programme` (FK PROTECT), `slug` (SlugField, unique), `title` (CharField 180), `year` (PositiveSmallIntegerField), `issuing_body` (CharField 160), `source_url` (URLField blank), `source_notes` (TextField blank), `has_policy_hours` (bool default False), `disclaimer` (TextField), `is_default` (bool default False), `checksum_sha256` (CharField 64 blank), `imported_at` (DateTimeField nullable).
- **Constraint**: Unique `(programme, slug)`.

### C. `ProfessionalPhase` *(new)*
- **Purpose**: Phase/Year/Semester grouping within an edition (`Phase I`, `Semester 1`, `Year 1`).
- **Fields**: `edition` (FK CASCADE), `slug` (SlugField), `name` (CharField 80), `ordinal` (PositiveSmallIntegerField), `is_approximate` (bool default False — **True for 2018 CBME** because PDF omits phase assignments!), `notes` (TextField blank).
- **Constraint**: Unique `(edition, slug)` and `(edition, ordinal)`.

### D. `Subject` *(new)*
- **Purpose**: The 23 MBBS subjects (`AN`, `PY`, ..., `DE`) or KUHS subjects.
- **Fields**: `edition` (FK CASCADE), `phase` (FK SET_NULL nullable), `code` (CharField 16), `name` (CharField 140), `volume` (CharField 16 blank), `sort_order` (PositiveSmallIntegerField), `source_pages` (CharField 40 blank), `department_label` (CharField 120 blank).
- **Constraint**: Unique `(edition, code)`. Index `(edition, sort_order)`.

### E. `Topic` *(new)*
- **Purpose**: The 412 CBME topics (handling duplicate names within `AN` cleanly via `seq`!).
- **Fields**: `subject` (FK CASCADE), `seq` (PositiveSmallIntegerField), `title` (CharField 240), `title_raw` (TextField blank), `declared_competencies` (PositiveSmallIntegerField nullable), `declared_certifications` (CharField 32 blank), `source_pdf_page` (PositiveSmallIntegerField nullable), `source_printed_page` (CharField 16 blank).
- **Constraint**: Unique `(subject, seq)`.

### F. `Competency` *(new)*
- **Purpose**: Canonical record for each of the 2,947 owning competencies (plus future NMC/KUHS codes).
- **Fields**: `edition` (FK CASCADE), `subject` (FK CASCADE), `topic` (FK CASCADE), `code` (CharField 24 — normalized, e.g. `AN1.1`), `code_raw` (CharField 32 — preserves source typo e.g. `PF27.21`), `wording` (TextField), `source_wording` (TextField — immutable imported text), `domain` (CharField 32), `level` (CharField 24), `core_status` (CharField 8 — `Y`/`N`/`blank`/`other`), `core_raw` (CharField 8), `tl_methods` (TextField blank), `assessment_methods` (TextField blank), `cert_required_raw` (CharField 64 blank), `cert_required_count` (PositiveSmallIntegerField nullable), `is_aetcom_linked` (bool default False), `suitability_3d` (CharField 12 blank), `simulation_suitability` (CharField 12 blank), `defect_flags` (JSONField default=list — e.g. `["SOURCE_TRUNCATED"]`, `["BLANK_ASSESS"]`, `["LEVEL_P_NO_CERT_COUNT"]`, `["EDITION_CHECK"]`), `source_pdf_page` (PositiveSmallIntegerField), `source_printed_page` (CharField 16 blank), `notes_file` (CharField 40 blank), `is_active` (bool default True).
- **Constraints & Indexes**: Unique `(edition, code)`. Indexes on `(subject, topic)`, `(edition, core_status)`, `(edition, level)`, `(edition, is_aetcom_linked)`, `(edition, domain)`.
- **Example**: `edition="cbme-2018"`, `code="AN25.1"`, `level="SH"`, `cert_required_raw="1"`, `cert_required_count=1`, `defect_flags=["CERT_WITH_NON_P_LEVEL"]`, `source_pdf_page=58`.

### G. `CompetencyIntegration` *(new — M2M Through Model)*
- **Purpose**: Stores **1,996** resolved link candidates from 2,001 raw occurrences. Keep four unresolved codes and one duplicate occurrence in the import audit. Record relation type (`vertical`, `horizontal`, `hosted_in`).
- **Fields**: `host_subject` (FK Subject, CASCADE), `competency` (FK Competency, CASCADE), `integration_type` (CharField 16: `vertical`/`horizontal`/`hosted`), `vertical_raw` (TextField blank), `horizontal_raw` (TextField blank), `source_pdf_page` (PositiveSmallIntegerField nullable), `source_flag` (CharField 64 blank — e.g. `DUP_IN_SOURCE_IM6_13`).
- **Constraint**: Unique `(host_subject, competency)` within the same edition. Retain both raw integration columns and audit occurrences including both versions of `IM6.13` on p. 226.

### H. `CurriculumLink` *(extend existing `learning/models.py`)*
- **Migration**: Add a nullable `competency` FK with PROTECT. Keep the required `unit` key. Derive a stable edition-scoped key for each MBBS link, e.g. `cbme-2018:AN1.1`. Validate it against the FK.
- **Backward Compatibility**: Preserve the `one_curriculum_target` check and existing per-unit uniqueness constraints. Keep all 10 existing `ANAT 105` Nursing links (`unit="nursing-2021-p01-anat105-uXX"`, `competency=None`) intact! Add conditional unique constraints `(competency, lesson)`, `(competency, resource)`, `(competency, simulation)`.
- **Risk**: PostgreSQL unique constraints treat `NULL` distinctly — verify `condition=Q(competency__isnull=False)` cleanly on both SQLite and Postgres 15!

### I. Extensions to Existing Models (Additive, Nullable/Defaulted)
- **`UserProfile`**: add `curriculum_edition` (FK SET_NULL nullable), `current_phase` (FK SET_NULL nullable). Keep `study_period` untouched.
- **`Course`**: add `curriculum_subject` (FK Subject SET_NULL nullable) for optional department scoping.
- **`Question`**: add `option_d` (CharField 200 blank), `option_e` (CharField 200 blank), alter `correct` choices to `A–E` (existing `A–C` unchanged!), add `image` (FileField/ImageField blank, validated via `resources.py`), `hotspot_json` (JSONField default=dict blank), `rubric_json` (JSONField default=dict blank), `competencies` (M2M Competency blank). **Zero change to `Attempt.answers` JSON snapshot!**
- **`Simulation`**: add `competencies` (M2M Competency blank).
- **`SimulationStep`**: add `chart_tabs` (JSONField default=dict blank — History/Exam/Labs/Imaging tabs), `media_url` (CharField 255 blank).

### J. Governance, Attribution, Logbook & Revision *(Stages 3, 10, 14)*
- **`AssetAttribution`**: `title`, `asset_type`, `storage_path`, `source_name`, `source_url`, `doi`, `licence_code`, `licence_verified` (bool), `verified_by` (FK User SET_NULL), `verified_at`, `deidentification_confirmed` (bool), `modification_notes`, `checksum_sha256`.
- **`CompetencyBookmark`**: `student` (FK User CASCADE), `competency` (FK Competency CASCADE), `created`. Unique `(student, competency)`.
- **`RevisionCardState`**: `student`, `question`, `box` (1–5 Leitner), `next_due_at`, `last_result`, `updated`. Unique `(student, question)`.
- **`LogbookEntry`** *(Stage 14)*: `student` (FK User CASCADE), `competency` (FK Competency PROTECT), `entry_date`, `setting` (choices: `skills_lab`, `opd`, `ward`, `ot`, `field`, `manikin`, `lab`), `role_performed` (`observed`/`assisted`/`performed_supervised`), `reflection` (TextField), `status` (`submitted`/`approved`/`remediation`/`rejected`), `created`. **Zero auto-approve path; never accepts real PHI.**
- **`CompetencySignOff`** *(Stage 14)*: `entry` (1:1 LogbookEntry PROTECT) OR `competency` + `student`, `reviewer` (FK User PROTECT), `decision` (`observed`/`certified`/`remediation`/`rejected`), `comment` (TextField), `decided_at` (DateTimeField). **Immutable append-only audit history.**
- **`CurriculumImportLog`**: `edition`, `actor` (nullable), `checksum_sha256`, `dry_run`, `created_count`, `updated_count`, `warning_count`, `report_json`, `created`.

## 3. Migration & Rollback Safety Rules

- Every migration is **strictly additive** (new tables, nullable FKs, blank/default fields).
- Zero destructive `RemoveField`/`RenameField` on existing live tables.
- Always back up `db.sqlite3` (or `pg_dump -Fc`) and test `migrate` + `migrate learning <prev>` on a copy before touching real data.
