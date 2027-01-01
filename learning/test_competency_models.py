"""Tests for MBBS-011 Competency, CompetencyIntegration, and CurriculumImportLog models.

Uses synthetic fixtures only; does not import real curriculum datasets.
"""

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase

from .models import (
    Competency,
    CompetencyIntegration,
    CurriculumEdition,
    CurriculumImportLog,
    ProfessionalPhase,
    Programme,
    Subject,
    Topic,
)


class CompetencyFixtureMixin:
    @classmethod
    def make_hierarchy(cls, suffix="a", year=2018):
        prog, _ = Programme.objects.get_or_create(
            slug="mbbs",
            defaults={"name": "Synthetic MBBS", "short_name": "MBBS"},
        )
        ed = CurriculumEdition.objects.create(
            programme=prog,
            slug=f"cbme-{year}-{suffix}",
            title=f"Synthetic Edition {year} {suffix}",
            year=year,
            issuing_body="Synthetic Council",
        )
        phase = ProfessionalPhase.objects.create(
            edition=ed, slug="phase-1", name="Phase I", ordinal=1, is_approximate=True
        )
        an = Subject.objects.create(
            edition=ed, phase=phase, code="AN", name="Anatomy", sort_order=1
        )
        im = Subject.objects.create(
            edition=ed, phase=phase, code="IM", name="General Medicine", sort_order=2
        )
        mi = Subject.objects.create(
            edition=ed, phase=phase, code="MI", name="Microbiology", sort_order=3
        )
        pe = Subject.objects.create(
            edition=ed, phase=phase, code="PE", name="Pediatrics", sort_order=4
        )
        t_an = Topic.objects.create(subject=an, seq=1, title="Terminology")
        t_im = Topic.objects.create(subject=im, seq=6, title="Infectious diseases")
        t_pe = Topic.objects.create(subject=pe, seq=27, title="Pediatric emergencies")
        return {
            "prog": prog,
            "ed": ed,
            "phase": phase,
            "an": an,
            "im": im,
            "mi": mi,
            "pe": pe,
            "t_an": t_an,
            "t_im": t_im,
            "t_pe": t_pe,
        }

    @classmethod
    def make_competency(
        cls,
        edition,
        subject,
        topic,
        code="AN1.1",
        wording="Synthetic wording",
        **kwargs,
    ):
        defaults = {
            "code_raw": code,
            "source_wording": wording,
            "domain": "K/S",
            "level": "SH",
            "core_status": "Y",
            "core_raw": "Y",
        }
        defaults.update(kwargs)
        return Competency.objects.create(
            edition=edition,
            subject=subject,
            topic=topic,
            code=code,
            wording=wording,
            **defaults,
        )


class CompetencyModelTests(CompetencyFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.h1 = cls.make_hierarchy(suffix="one", year=2018)
        cls.h2 = cls.make_hierarchy(suffix="two", year=2023)

    def test_create_full_competency_and_stable_key(self):
        comp = self.make_competency(
            self.h1["ed"],
            self.h1["an"],
            self.h1["t_an"],
            code="AN1.1",
            code_raw="AN 1.1",
            wording="Display wording reviewed by faculty.",
            source_wording="Original source wording preserved.",
            tl_methods="Lecture, DOAP",
            assessment_methods="Written/Viva/Skills",
            cert_required_raw="1 x 2",
            cert_required_count=2,
            is_aetcom_linked=True,
            aetcom_ref="AETCOM 1.1",
            suitability_3d="High",
            simulation_suitability="Low",
            defect_flags=["CERT_CHECK"],
            source_pdf_page=43,
            source_printed_page="41",
            notes_file="pages-041-060.md",
        )
        self.assertEqual(comp.stable_key, f"{self.h1['ed'].slug}:AN1.1")
        self.assertEqual(comp.code_raw, "AN 1.1")
        self.assertNotEqual(comp.wording, comp.source_wording)
        self.assertTrue(comp.is_aetcom_linked)
        self.assertEqual(comp.aetcom_ref, "AETCOM 1.1")
        self.assertEqual(comp.defect_flags, ["CERT_CHECK"])
        self.assertTrue(comp.is_active)
        self.assertIn("AN1.1", str(comp))

    def test_non_matching_prefix_and_missing_source_values_preserved(self):
        # Source quirk: PF27.21 owned by PE must be preserved verbatim.
        pf = self.make_competency(
            self.h1["ed"],
            self.h1["pe"],
            self.h1["t_pe"],
            code="PF27.21",
            code_raw="PF27.21",
            wording="Synthetic pediatric quirk wording.",
            core_status="",
            core_raw="",
            tl_methods="",
            assessment_methods="",
            cert_required_raw="",
            cert_required_count=None,
            defect_flags=["PREFIX_MISMATCH", "BLANK_CORE"],
        )
        pf.full_clean()
        self.assertEqual(pf.subject.code, "PE")
        self.assertEqual(pf.code, "PF27.21")
        self.assertEqual(pf.core_raw, "")
        self.assertIsNone(pf.cert_required_count)

    def test_unique_code_per_edition_and_same_code_across_editions(self):
        c1 = self.make_competency(self.h1["ed"], self.h1["an"], self.h1["t_an"], code="AN1.1")
        c2 = self.make_competency(self.h2["ed"], self.h2["an"], self.h2["t_an"], code="AN1.1")
        self.assertNotEqual(c1.pk, c2.pk)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_competency(
                    self.h1["ed"], self.h1["an"], self.h1["t_an"], code="AN1.1"
                )

    def test_defect_flags_must_be_list(self):
        with self.assertRaises(ValidationError) as ctx:
            self.make_competency(
                self.h1["ed"],
                self.h1["an"],
                self.h1["t_an"],
                code="AN1.2",
                defect_flags={"bad": True},
            )
        self.assertIn("defect_flags", ctx.exception.message_dict)

    def test_cross_edition_subject_and_topic_ownership_rejected(self):
        # Subject from h2 in h1 edition.
        with self.assertRaises(ValidationError) as ctx:
            self.make_competency(
                self.h1["ed"], self.h2["an"], self.h2["t_an"], code="BAD1"
            )
        self.assertIn("subject", ctx.exception.message_dict)

        # Topic from IM attached to AN subject in same edition.
        with self.assertRaises(ValidationError) as ctx:
            self.make_competency(
                self.h1["ed"], self.h1["an"], self.h1["t_im"], code="BAD2"
            )
        self.assertIn("topic", ctx.exception.message_dict)

    def test_competency_partial_updates_validate_effective_persisted_relations(self):
        comp = self.make_competency(
            self.h1["ed"], self.h1["an"], self.h1["t_an"], code="AN2.1"
        )
        # Mutate all three in memory to h2, save only edition -> must reject.
        comp.edition = self.h2["ed"]
        comp.subject = self.h2["an"]
        comp.topic = self.h2["t_an"]
        with self.assertRaises(ValidationError):
            comp.save(update_fields=["edition"])
        with self.assertRaises(ValidationError):
            comp.save(update_fields=["edition_id"])
        with self.assertRaises(ValidationError):
            comp.save(update_fields=["subject"])
        with self.assertRaises(ValidationError):
            comp.save(update_fields=["topic_id"])

        # Unrelated field save must succeed even when in-memory FKs changed.
        comp.wording = "Updated wording only"
        comp.save(update_fields=["wording"])
        comp.refresh_from_db()
        self.assertEqual(comp.wording, "Updated wording only")
        self.assertEqual(comp.edition_id, self.h1["ed"].pk)
        self.assertEqual(comp.subject_id, self.h1["an"].pk)
        self.assertEqual(comp.topic_id, self.h1["t_an"].pk)

        # Moving all three together via generator update_fields succeeds.
        comp.edition = self.h2["ed"]
        comp.subject = self.h2["an"]
        comp.topic = self.h2["t_an"]
        comp.save(update_fields=(f for f in ("edition", "subject", "topic")))
        comp.refresh_from_db()
        self.assertEqual(comp.edition_id, self.h2["ed"].pk)
        self.assertEqual(comp.subject_id, self.h2["an"].pk)
        self.assertEqual(comp.topic_id, self.h2["t_an"].pk)

    def test_parent_reparenting_blocked_when_competencies_exist(self):
        self.make_competency(
            self.h1["ed"], self.h1["an"], self.h1["t_an"], code="AN3.1"
        )
        self.h1["an"].edition = self.h2["ed"]
        self.h1["an"].phase = self.h2["phase"]
        with self.assertRaises(ValidationError) as ctx:
            self.h1["an"].save()
        self.assertIn("edition", ctx.exception.message_dict)
        self.h1["an"].refresh_from_db()
        self.assertEqual(self.h1["an"].edition_id, self.h1["ed"].pk)

        self.h1["t_an"].subject = self.h1["im"]
        with self.assertRaises(ValidationError) as ctx:
            self.h1["t_an"].save()
        self.assertIn("subject", ctx.exception.message_dict)
        self.h1["t_an"].refresh_from_db()
        self.assertEqual(self.h1["t_an"].subject_id, self.h1["an"].pk)


class CompetencyIntegrationAndImportLogTests(CompetencyFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.h1 = cls.make_hierarchy(suffix="int1", year=2018)
        cls.h2 = cls.make_hierarchy(suffix="int2", year=2023)
        cls.im6_13 = cls.make_competency(
            cls.h1["ed"],
            cls.h1["im"],
            cls.h1["t_im"],
            code="IM6.13",
            wording="Synthetic IM6.13 infectious disease competency.",
            source_pdf_page=338,
        )
        cls.other_ed_comp = cls.make_competency(
            cls.h2["ed"],
            cls.h2["im"],
            cls.h2["t_im"],
            code="IM6.13",
            wording="Synthetic 2023 edition IM6.13.",
        )

    def test_valid_integration_and_duplicate_host_competency_rejected(self):
        link = CompetencyIntegration.objects.create(
            host_subject=self.h1["mi"],
            competency=self.im6_13,
            integration_type=CompetencyIntegration.TYPE_BOTH,
            raw_code="IM6.13",
            vertical_raw="General Medicine",
            horizontal_raw="Microbiology",
            source_pdf_page=226,
            source_flag="DUP_IN_SOURCE_IM6_13",
            audit_notes="Two occurrences in MI p.226 collapsed to one effective link.",
        )
        self.assertIn("IM6.13", str(link))
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CompetencyIntegration.objects.create(
                    host_subject=self.h1["mi"],
                    competency=self.im6_13,
                    integration_type=CompetencyIntegration.TYPE_VERTICAL,
                    source_pdf_page=226,
                )

    def test_cross_edition_and_self_hosted_integration_rejected(self):
        with self.assertRaises(ValidationError):
            CompetencyIntegration.objects.create(
                host_subject=self.h2["mi"],
                competency=self.im6_13,
                integration_type=CompetencyIntegration.TYPE_HORIZONTAL,
            )
        with self.assertRaises(ValidationError):
            CompetencyIntegration.objects.create(
                host_subject=self.h1["im"],
                competency=self.im6_13,
                integration_type=CompetencyIntegration.TYPE_VERTICAL,
            )

    def test_integration_partial_updates_and_competency_reparenting(self):
        link = CompetencyIntegration.objects.create(
            host_subject=self.h1["mi"],
            competency=self.im6_13,
            integration_type=CompetencyIntegration.TYPE_VERTICAL,
        )
        # Mutate both to h2, save only host_subject -> rejected (cross-edition).
        link.host_subject = self.h2["mi"]
        link.competency = self.other_ed_comp
        with self.assertRaises(ValidationError):
            link.save(update_fields=["host_subject"])
        with self.assertRaises(ValidationError):
            link.save(update_fields=["competency_id"])
        # Saving unrelated field succeeds.
        link.source_flag = "CHECKED"
        link.save(update_fields=["source_flag"])
        link.refresh_from_db()
        self.assertEqual(link.host_subject_id, self.h1["mi"].pk)
        self.assertEqual(link.source_flag, "CHECKED")

        # Cannot reassign owning subject of IM6.13 to MI while MI hosts it as integration.
        t_mi = Topic.objects.create(subject=self.h1["mi"], seq=1, title="MI Topic")
        self.im6_13.subject = self.h1["mi"]
        self.im6_13.topic = t_mi
        with self.assertRaises(ValidationError) as ctx:
            self.im6_13.save(update_fields=["subject", "topic"])
        self.assertIn("subject", ctx.exception.message_dict)

        # Cannot move IM6.13 to h2 edition while h1 MI integration references it.
        self.im6_13.edition = self.h2["ed"]
        self.im6_13.subject = self.h2["im"]
        self.im6_13.topic = self.h2["t_im"]
        with self.assertRaises(ValidationError) as ctx:
            self.im6_13.save(update_fields=["edition", "subject", "topic"])
        self.assertIn("edition", ctx.exception.message_dict)

        # Moving MI subject to h2 edition while hosting h1 IM6.13 integration fails.
        self.h1["mi"].edition = self.h2["ed"]
        self.h1["mi"].phase = self.h2["phase"]
        with self.assertRaises(ValidationError) as ctx:
            self.h1["mi"].save(update_fields=["edition", "phase"])
        self.assertIn("edition", ctx.exception.message_dict)

    def test_synthetic_source_cases_preserved_in_import_log_without_fake_owners(self):
        user = get_user_model().objects.create_user("importer-actor")
        # 1 effective link for IM6.13 in MI; second occurrence + 4 unresolved refs in audit log.
        CompetencyIntegration.objects.create(
            host_subject=self.h1["mi"],
            competency=self.im6_13,
            integration_type=CompetencyIntegration.TYPE_BOTH,
            raw_code="IM6.13",
            source_pdf_page=226,
            source_flag="DUP_IN_SOURCE_IM6_13",
        )
        log = CurriculumImportLog.objects.create(
            edition=self.h1["ed"],
            actor=user,
            source_revision="ba81f3b47e5b18d52f650210091ea06283251d2e",
            checksum_sha256="b" * 64,
            status=CurriculumImportLog.STATUS_PARTIAL,
            dry_run=False,
            created_count=1,
            duplicate_count=1,
            unresolved_count=4,
            warning_count=5,
            report_json={
                "duplicate_occurrences": [
                    {"raw_code": "IM6.13", "host_subject": "MI", "page": 226, "action": "audit_only_duplicate"}
                ],
                "unresolved_references": [
                    {"raw_code": "BI1.26", "host_subject": "IM", "page": 380, "action": "unresolved_hold"},
                    {"raw_code": "BI1.27", "host_subject": "IM", "page": 380, "action": "unresolved_hold"},
                    {"raw_code": "BI1.28", "host_subject": "IM", "page": 380, "action": "unresolved_hold"},
                    {"raw_code": "AN541.", "host_subject": "RD", "page": 673, "action": "unresolved_hold"},
                ],
            },
        )
        log.full_clean()
        self.assertEqual(log.duplicate_count, 1)
        self.assertEqual(log.unresolved_count, 4)
        self.assertEqual(CompetencyIntegration.objects.filter(host_subject=self.h1["mi"], competency=self.im6_13).count(), 1)
        for missing in ("BI1.26", "BI1.27", "BI1.28", "AN541."):
            self.assertFalse(Competency.objects.filter(edition=self.h1["ed"], code=missing).exists())

        # Checksum validation rejects invalid values.
        log.checksum_sha256 = "invalid"
        with self.assertRaises(ValidationError) as ctx:
            log.full_clean()
        self.assertIn("checksum_sha256", ctx.exception.message_dict)

        # Deleting edition with import logs is protected.
        with self.assertRaises(ProtectedError):
            self.h1["ed"].delete()

        # Deleting actor preserves audit log with actor=None.
        user.delete()
        log.refresh_from_db()
        self.assertIsNone(log.actor)

    def test_defect_3b_source_wording_immutable_on_ordinary_edits(self):
        """Regression test for Defect 3B: Competency.source_wording must remain immutable after creation."""
        comp = self.make_competency(
            self.h1["ed"],
            self.h1["an"],
            self.h1["t_an"],
            code="AN9.9",
            wording="Original source wording",
            source_wording="Original source wording",
        )
        original = comp.source_wording

        # Partial save mutating source_wording must fail.
        comp.source_wording = "Tampered source wording"
        with self.assertRaises(ValidationError) as ctx:
            comp.save(update_fields=["source_wording"])
        self.assertIn("source_wording", ctx.exception.message_dict)

        # Full save and full_clean must also fail.
        with self.assertRaises(ValidationError) as ctx:
            comp.full_clean()
        self.assertIn("source_wording", ctx.exception.message_dict)
        with self.assertRaises(ValidationError) as ctx:
            comp.save()
        self.assertIn("source_wording", ctx.exception.message_dict)

        # Mixed valid display wording + invalid source_wording must NOT leave partial writes.
        comp.wording = "Reviewed display wording"
        comp.source_wording = "Tampered source wording"
        with self.assertRaises(ValidationError) as ctx:
            comp.save(update_fields=["wording", "source_wording"])
        self.assertIn("source_wording", ctx.exception.message_dict)
        comp.refresh_from_db()
        self.assertEqual(comp.wording, original)
        self.assertEqual(comp.source_wording, original)

        # update_or_create changing source_wording must fail cleanly.
        with self.assertRaises(ValidationError):
            Competency.objects.update_or_create(
                edition=self.h1["ed"],
                code="AN9.9",
                defaults={"source_wording": "Tampered via update_or_create"},
            )
        comp.refresh_from_db()
        self.assertEqual(comp.source_wording, original)

        # Editing separately reviewed display wording MUST succeed (full and partial saves, deferred source_wording).
        deferred = Competency.objects.only("wording").get(pk=comp.pk)
        deferred.wording = "Reviewed display wording"
        deferred.save()
        deferred.refresh_from_db()
        self.assertEqual(deferred.wording, "Reviewed display wording")
        self.assertEqual(deferred.source_wording, original)

        deferred.wording = "Reviewed display wording v2"
        deferred.save(update_fields=["wording"])
        deferred.refresh_from_db()
        self.assertEqual(deferred.wording, "Reviewed display wording v2")
        self.assertEqual(deferred.source_wording, original)

        # Saving identical source_wording is a no-op and allowed.
        deferred.source_wording = original
        deferred.save(update_fields=["source_wording"])
        deferred.refresh_from_db()
        self.assertEqual(deferred.source_wording, original)
