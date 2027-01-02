"""Tests for the idempotent import_competencies management command.

Uses temporary synthetic CSV fixtures so tests are self-contained in CI.
"""

import csv
import tempfile
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from .models import (
    Competency,
    CurriculumEdition,
    CurriculumImportLog,
    Programme,
    Subject,
    Topic,
)


HEADER = [
    "code",
    "subject",
    "topic",
    "wording",
    "domain",
    "level",
    "core",
    "methods",
    "page",
]


def write_csv(rows):
    tmp = tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8", newline=""
    )
    w = csv.writer(tmp)
    w.writerow(HEADER)
    w.writerows(rows)
    tmp.close()
    return Path(tmp.name)


class ImportCompetenciesCommandTests(TestCase):
    def tearDown(self):
        for p in getattr(self, "_tmp_files", []):
            p.unlink(missing_ok=True)

    def _csv(self, rows):
        p = write_csv(rows)
        self._tmp_files = getattr(self, "_tmp_files", [])
        self._tmp_files.append(p)
        return str(p)

    def _sample_rows(self):
        return [
            [
                "AN1.1",
                "Human Anatomy",
                "Anatomical terminology",
                "Demonstrate normal anatomical position and planes",
                "K/S",
                "SH",
                "Y",
                "T-L: Lecture, DOAP session | Assess: Written/ Viva voce/skills assessment",
                "43",
            ],
            [
                "PF27.21",
                "Pediatrics",
                "Pediatric emergencies",
                "Synthetic prefix mismatch row",
                "K",
                "KH",
                "y",
                "T-L: Lecture | Assess: Written",
                "444",
            ],
            [
                "PA`18.2",
                "Pathology",
                "Leukocyte disorders",
                "Synthetic malformed code row",
                "K",
                "KH",
                "N",
                "T-L: Lecture | Assess: ",
                "172",
            ],
            [
                "EN4.52",
                "Otorhinolaryngology (ENT)",
                "Ear",
                "Synthetic level typo row",
                "K",
                "ENT",
                "",
                "T-L: Lecture | Assess: Written",
                "609",
            ],
            [
                "PS5.2",
                "Psychiatry",
                "Psychotic disorders",
                "Clinical features, positive sy [UNCLEAR: truncated in source PDF]",
                "S",
                "SH",
                "Y",
                "T-L: Bedside clinic | Assess: Skill assessment",
                "473",
            ],
        ]

    def test_dry_run_writes_zero_rows_including_import_log(self):
        path = self._csv(self._sample_rows())
        out = StringIO()
        call_command("import_competencies", path, "--dry-run", stdout=out)

        self.assertIn("[DRY RUN]", out.getvalue())
        self.assertIn("create=5", out.getvalue())
        self.assertEqual(Programme.objects.count(), 0)
        self.assertEqual(CurriculumEdition.objects.count(), 0)
        self.assertEqual(Subject.objects.count(), 0)
        self.assertEqual(Topic.objects.count(), 0)
        self.assertEqual(Competency.objects.count(), 0)
        self.assertEqual(CurriculumImportLog.objects.count(), 0)

    def test_import_populates_models_flags_and_is_idempotent(self):
        path = self._csv(self._sample_rows())
        out1 = StringIO()
        call_command("import_competencies", path, stdout=out1)

        self.assertEqual(Programme.objects.count(), 1)
        ed = CurriculumEdition.objects.get(slug="cbme-2018")
        self.assertFalse(ed.has_policy_hours)
        self.assertTrue(ed.is_default)
        self.assertEqual(len(ed.checksum_sha256), 64)
        self.assertIsNotNone(ed.imported_at)
        self.assertEqual(Subject.objects.count(), 5)
        self.assertEqual(Topic.objects.count(), 5)
        self.assertEqual(Competency.objects.count(), 5)

        an11 = Competency.objects.get(edition=ed, code="AN1.1")
        self.assertEqual(an11.tl_methods, "Lecture, DOAP session")
        self.assertEqual(an11.assessment_methods, "Written/ Viva voce/skills assessment")
        self.assertEqual(an11.source_pdf_page, 43)
        self.assertEqual(an11.defect_flags, [])

        # PF27.21 stays owned by Pediatrics (PE)
        pf = Competency.objects.get(edition=ed, code="PF27.21")
        self.assertEqual(pf.subject.code, "PE")
        self.assertIn("prefix_mismatch:PF!=PE", pf.defect_flags)
        self.assertIn("nonstandard_core:y", pf.defect_flags)
        self.assertEqual(pf.core_raw, "y")

        # Malformed code normalized while keeping code_raw
        pa = Competency.objects.get(edition=ed, code="PA18.2")
        self.assertEqual(pa.code_raw, "PA`18.2")
        self.assertIn("malformed_code", pa.defect_flags)
        self.assertIn("blank_assessment_methods", pa.defect_flags)

        # Level typo and blank core preserved
        en = Competency.objects.get(edition=ed, code="EN4.52")
        self.assertIn("nonstandard_level:ENT", en.defect_flags)
        self.assertIn("blank_core", en.defect_flags)

        # Truncated wording flagged
        ps = Competency.objects.get(edition=ed, code="PS5.2")
        self.assertIn("truncated_in_source", ps.defect_flags)

        log1 = CurriculumImportLog.objects.get()
        self.assertEqual(log1.status, CurriculumImportLog.STATUS_COMPLETED)
        self.assertEqual(log1.created_count, 5)
        self.assertEqual(log1.updated_count, 0)
        self.assertEqual(log1.skipped_count, 0)

        # Re-run must be idempotent
        out2 = StringIO()
        call_command("import_competencies", path, stdout=out2)
        self.assertEqual(Competency.objects.count(), 5)
        self.assertEqual(CurriculumImportLog.objects.count(), 2)
        log2 = CurriculumImportLog.objects.order_by("-pk").first()
        self.assertEqual(log2.created_count, 0)
        self.assertEqual(log2.updated_count, 0)
        self.assertEqual(log2.skipped_count, 5)

    def test_rerun_preserves_immutable_source_wording(self):
        rows = self._sample_rows()[:1]
        p1 = self._csv(rows)
        call_command("import_competencies", p1, stdout=StringIO())

        changed = [list(rows[0])]
        changed[0][3] = "Reviewed display wording for anatomical planes"
        p2 = self._csv(changed)
        call_command("import_competencies", p2, stdout=StringIO())

        comp = Competency.objects.get(code="AN1.1")
        self.assertEqual(comp.wording, "Reviewed display wording for anatomical planes")
        self.assertEqual(
            comp.source_wording, "Demonstrate normal anatomical position and planes"
        )
        log = CurriculumImportLog.objects.order_by("-pk").first()
        self.assertEqual(log.updated_count, 1)
        self.assertGreaterEqual(log.warning_count, 1)

    def test_duplicates_and_unresolved_rows_mark_partial(self):
        rows = [
            self._sample_rows()[0],
            ["AN 1.1", "Human Anatomy", "Anatomical terminology", "Dup row", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "43"],
            ["", "Human Anatomy", "Anatomical terminology", "Missing code", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "43"],
        ]
        path = self._csv(rows)
        call_command("import_competencies", path, stdout=StringIO())

        self.assertEqual(Competency.objects.count(), 1)
        log = CurriculumImportLog.objects.get()
        self.assertEqual(log.status, CurriculumImportLog.STATUS_PARTIAL)
        self.assertEqual(log.created_count, 1)
        self.assertEqual(log.duplicate_count, 1)
        self.assertEqual(log.unresolved_count, 1)

    def test_invalid_file_and_missing_columns_raise_command_error(self):
        with self.assertRaises(CommandError):
            call_command("import_competencies", "does-not-exist.csv", stdout=StringIO())

        bad = tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False, encoding="utf-8", newline=""
        )
        csv.writer(bad).writerow(["code", "subject"])
        bad.close()
        self._tmp_files = getattr(self, "_tmp_files", [])
        self._tmp_files.append(Path(bad.name))
        with self.assertRaises(CommandError):
            call_command("import_competencies", bad.name, stdout=StringIO())

    def test_mismatched_programme_for_existing_edition_errors(self):
        path = self._csv(self._sample_rows()[:1])
        call_command("import_competencies", path, stdout=StringIO())
        with self.assertRaises(CommandError):
            call_command(
                "import_competencies", path, "--programme", "nursing", stdout=StringIO()
            )

    def test_same_topic_title_with_different_seq_creates_distinct_topics(self):
        rows = [
            ["AN13.1", "Human Anatomy", "General Features, Joints, radiographs & surface marking", "Upper limb", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "50"],
            ["AN20.1", "Human Anatomy", "General Features, Joints, radiographs & surface marking", "Lower limb", "K", "KH", "Y", "T-L: Lecture | Assess: Written", "55"],
        ]
        path = self._csv(rows)
        call_command("import_competencies", path, stdout=StringIO())
        seqs = list(Topic.objects.order_by("seq").values_list("seq", flat=True))
        self.assertEqual(seqs, [13, 20])
