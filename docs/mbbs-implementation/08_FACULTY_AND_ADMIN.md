# 08 — Faculty & Administrator Experiences

## 1. Faculty Workflows (`/dashboard/faculty/...`)

```mermaid
flowchart LR
  FD["Faculty Dashboard"] --> COV["Curriculum Coverage & Defect Queue"]
  FD --> CON["Lessons / Resources / Simulations"]
  FD --> QB["Competency Question Bank & CSV Import"]
  FD --> LOGQ["Logbook Verification Queue"]
  FD --> AN["Department Analytics & Exports"]
  COV --> REV["Mark Link Draft → Reviewed → Retired"]
  LOGQ --> SIGN["Observe / Certify / Remediate (Audited)"]
```

| Screen | URL | Capabilities | Reuse |
|---|---|---|---|
| **Curriculum Coverage Console** | `/dashboard/faculty/curriculum/` | Filter by Edition (`cbme-2018` / `kuhs-*`), Subject, Core, Status (`Missing`/`Draft`/`Reviewed`), **Source Defect Queue** (`PS5.2`, `RD1.1–1.13`, 18 `P`-no-cert rows); link owned materials; review/retire | Extend `learning/views/curriculum.py` & `coverage.html` |
| **Department Question Bank** | `/dashboard/faculty/questions/` | Author 3/4/5-opt MCQs, SAQs, image spotters, rubrics; tag M2M competencies; **CSV bulk import with dry-run validation** | Extend `faculty_questions.html` |
| **Logbook Verification Queue** | `/dashboard/faculty/logbook/` | Review student-submitted evidence (no PHI); approve `Observed`/`Certified` or request `Remediation` with mandatory comment; immutable audit | New `logbook_faculty.html` |
| **Rx Audit & Reflection Grading** | `/dashboard/faculty/rubrics/` | Manually score `PH3.1–3.5` prescriptions, `FM14.1` reports, `AETCOM` reflections using criterion rubrics | New `rubric_grading.html` |
| **Dept Analytics & Gap Heatmap** | `/dashboard/faculty/analytics/` | Active vs former cohort completion, topic/competency first-attempt vs retake accuracy, missed objectives, safe CSV export | Extend `learning/services/analytics.py` & `faculty_analytics.html` |

### Faculty Permissions & Safety Rules
- Scope every query & POST handler by `is_faculty_user(user)` AND assigned course/department ownership (`Course.instructor` or assigned `Subject` — **cross-department access returns 403/404**).
- Revoking faculty access (`revoke_faculty_access` in `learning/roles.py`) preserves all student attempts, reviews, and immutable `CompetencySignOff` audit records.
- Faculty cannot publish invalid simulations (`validate_and_score_simulation`) or mark non-public-sample resources as `public` (`validate_resource_relations`).

## 2. Administrator Workflows (`/dashboard/admin/...`)

| Screen | URL | Capabilities | Reuse |
|---|---|---|---|
| **Governance Console** | `/dashboard/admin/` | Pending faculty approvals, revoke access, user/course search, roster management, `public_sample` toggles, last-admin lockout guard | Existing `admin_dashboard` |
| **Edition & Import Console** | `/dashboard/admin/curriculum/` | View editions (`cbme-2018`, `kuhs-2023`, etc.), inspect `CurriculumImportLog` history & SHA-256 checksums, review defect queue resolution status | New template + Django Admin |
| **Asset Attribution Console** | `/dashboard/admin/attributions/` | Manage `AssetAttribution` records (source, licence, DOI, de-identification check, verifier, date); block unverified third-party media from public launch | New template + Django Admin |
| **Audit & Compliance Log** | `/dashboard/admin/audit/` | Unified read-only view of `RoleAuditEntry`, `CurriculumImportLog`, and `CompetencySignOff` counts | Extend `dashboard_admin.html` |

## 3. Text Wireframe — Faculty Coverage Console

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ Curriculum Coverage   [Edition: CBME 2018 ▾] [Subject: AN ▾] [Filter: All ▾]
│ Summary: 409 Competencies · 45 Linked (11%) · 18 Reviewed · 2 Defects Open │
├────────┬──────────────────────────────────┬─────────┬────────────┬─────────┤
│ Code   │ Topic / Title                    │ Status  │ Flags      │ Actions │
├────────┼──────────────────────────────────┼─────────┼────────────┼─────────┤
│ AN1.1  │ Planes, position & movement      │ Reviewed│ 3D: High   │ [Manage]│
│ AN25.1 │ Slide: trachea & lung            │ Draft   │ Cert:1 (SH)│ [Review]│
│ AN51.1 │ Cross-section T8, T10, L1        │ Missing │ 3D + RD    │ [+ Link]│
└────────┴──────────────────────────────────┴─────────┴────────────┴─────────┘
```

## 4. Acceptance Criteria
- [ ] Faculty cannot approve/link another department's courses or certify outside their assigned subject.
- [ ] Every source-PDF defect item (`PS5.2`, `PS19.2`, `RD1.1–1.13`, etc.) appears cleanly in the defect filter.
- [ ] Administrators can trace every imported edition back to its file SHA-256 checksum and every external image/model back to its verified licence record.
- [ ] Mobile views stack cleanly at 390 px with zero horizontal clipping.
