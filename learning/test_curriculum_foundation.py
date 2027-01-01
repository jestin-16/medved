"""Tests for the MBBS-010 curriculum foundation models.

Uses synthetic fixtures only; does not import real curriculum datasets.
"""

from io import StringIO

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .anatomy import STUDIES
from .curriculum import EDITIONS, PERIODS, PROGRAMMES
from .models import (
    Course,
    CurriculumEdition,
    CurriculumLink,
    Lesson,
    ProfessionalPhase,
    Programme,
    Subject,
    Topic,
)
from .services.curriculum import visible_links


class CurriculumFoundationFixtureMixin:
    """Synthetic helpers shared across foundation model test cases."""

    @classmethod
    def make_programme(cls, slug="mbbs", name="Synthetic MBBS", short_name="MBBS", **kwargs):
        return Programme.objects.create(
            slug=slug, name=name, short_name=short_name, **kwargs
        )

    @classmethod
    def make_edition(
        cls,
        programme,
        slug="cbme-2018-synth",
        title="Synthetic CBME 2018",
        year=2018,
        issuing_body="Synthetic Council",
        **kwargs,
    ):
        return CurriculumEdition.objects.create(
            programme=programme,
            slug=slug,
            title=title,
            year=year,
            issuing_body=issuing_body,
            **kwargs,
        )

    @classmethod
    def make_phase(cls, edition, slug="phase-1", name="Phase I", ordinal=1, **kwargs):
        return ProfessionalPhase.objects.create(
            edition=edition, slug=slug, name=name, ordinal=ordinal, **kwargs
        )

    @classmethod
    def make_subject(
        cls, edition, code="AN", name="Synthetic Anatomy", sort_order=1, **kwargs
    ):
        return Subject.objects.create(
            edition=edition, code=code, name=name, sort_order=sort_order, **kwargs
        )

    @classmethod
    def make_topic(cls, subject, seq=1, title="Synthetic Topic", **kwargs):
        return Topic.objects.create(subject=subject, seq=seq, title=title, **kwargs)


class ProgrammeModelTests(CurriculumFoundationFixtureMixin, TestCase):
    def test_create_and_string_representation(self):
        mbbs = self.make_programme(
            slug="mbbs",
            name="Bachelor of Medicine and Bachelor of Surgery",
            short_name="MBBS",
            description="Undergraduate medical degree.",
        )
        self.assertTrue(mbbs.is_active)
        self.assertEqual(str(mbbs), "Bachelor of Medicine and Bachelor of Surgery")
        # Compatible with existing static catalogue keys.
        for slug in PROGRAMMES:
            obj, _ = Programme.objects.get_or_create(
                slug=slug,
                defaults={
                    "name": PROGRAMMES[slug].name,
                    "short_name": PROGRAMMES[slug].name,
                },
            )
            self.assertEqual(obj.slug, slug)

    def test_duplicate_slug_rejected(self):
        self.make_programme(slug="nursing", name="Nursing A", short_name="NURS")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_programme(
                    slug="nursing", name="Nursing B", short_name="NURS"
                )

    def test_active_and_inactive_programmes(self):
        active = self.make_programme(slug="bpt", name="Physiotherapy", short_name="BPT")
        inactive = self.make_programme(
            slug="legacy-prog",
            name="Legacy Programme",
            short_name="LEG",
            is_active=False,
        )
        self.assertEqual(
            list(Programme.objects.filter(is_active=True)), [active]
        )
        self.assertEqual(
            list(Programme.objects.filter(is_active=False)), [inactive]
        )
        active.is_active = False
        active.save(update_fields=["is_active"])
        self.assertFalse(Programme.objects.filter(is_active=True).exists())


class CurriculumEditionModelTests(CurriculumFoundationFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.mbbs = cls.make_programme(slug="mbbs", name="MBBS", short_name="MBBS")
        cls.nursing = cls.make_programme(
            slug="nursing", name="B.Sc. Nursing", short_name="Nursing"
        )

    def test_multiple_editions_under_one_programme(self):
        cbme = self.make_edition(
            self.mbbs, slug="cbme-2018", title="CBME 2018", year=2018, is_default=False
        )
        kuhs = self.make_edition(
            self.mbbs,
            slug="kuhs-mbbs-2023",
            title="KUHS MBBS 2023",
            year=2023,
            is_default=True,
        )
        self.assertEqual(list(self.mbbs.editions.all()), [kuhs, cbme])
        self.assertEqual(str(cbme), "CBME 2018 (cbme-2018)")

    def test_duplicate_edition_slug_rejected_within_and_across_programmes(self):
        self.make_edition(self.mbbs, slug="shared-slug")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_edition(self.mbbs, slug="shared-slug", title="Duplicate A")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_edition(self.nursing, slug="shared-slug", title="Duplicate B")

    def test_default_edition_uniqueness_per_programme(self):
        self.make_edition(self.mbbs, slug="mbbs-v1", is_default=True)
        # Multiple non-default editions are allowed.
        self.make_edition(self.mbbs, slug="mbbs-v2", is_default=False)
        self.make_edition(self.mbbs, slug="mbbs-v3", is_default=False)
        # A different programme can have its own default edition.
        self.make_edition(self.nursing, slug="nursing-v1", is_default=True)
        # A second default edition for the same programme must fail.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_edition(self.mbbs, slug="mbbs-v4", is_default=True)

    def test_programme_deletion_protected(self):
        edition = self.make_edition(self.mbbs, slug="mbbs-protected")
        with self.assertRaises(ProtectedError):
            self.mbbs.delete()
        self.assertTrue(Programme.objects.filter(pk=self.mbbs.pk).exists())
        edition.delete()
        # Removing the dependent edition permits deleting a disposable programme.
        temp = self.make_programme(slug="temp", name="Temp", short_name="TMP")
        temp_ed = self.make_edition(temp, slug="temp-2025")
        with self.assertRaises(ProtectedError):
            temp.delete()
        temp_ed.delete()
        temp.delete()
        self.assertFalse(Programme.objects.filter(slug="temp").exists())

    def test_optional_import_metadata_and_checksum_validation(self):
        draft = self.make_edition(self.mbbs, slug="unimported-2026")
        draft.full_clean()
        self.assertEqual(draft.checksum_sha256, "")
        self.assertIsNone(draft.imported_at)
        self.assertEqual(draft.source_url, "")
        self.assertEqual(draft.source_notes, "")
        self.assertFalse(draft.has_policy_hours)

        draft.checksum_sha256 = "not-a-valid-sha256"
        with self.assertRaises(ValidationError) as ctx:
            draft.full_clean()
        self.assertIn("checksum_sha256", ctx.exception.message_dict)

        digest = "a" * 64
        now = timezone.now()
        draft.checksum_sha256 = digest
        draft.imported_at = now
        draft.source_url = "https://example.org/syllabus.pdf"
        draft.source_notes = "Synthetic provenance note."
        draft.disclaimer = "Synthetic reference disclaimer."
        draft.has_policy_hours = True
        draft.full_clean()
        draft.save()
        draft.refresh_from_db()
        self.assertEqual(draft.checksum_sha256, digest)
        self.assertIsNotNone(draft.imported_at)
        self.assertTrue(draft.has_policy_hours)


class ProfessionalPhaseModelTests(CurriculumFoundationFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        prog = cls.make_programme()
        cls.ed1 = cls.make_edition(prog, slug="ed-1", year=2018)
        cls.ed2 = cls.make_edition(prog, slug="ed-2", year=2023)

    def test_ordering_and_approximate_flag(self):
        p3 = self.make_phase(
            self.ed1, slug="phase-3", name="Phase III", ordinal=3, is_approximate=True
        )
        p1 = self.make_phase(
            self.ed1, slug="phase-1", name="Phase I", ordinal=1, is_approximate=True
        )
        p2 = self.make_phase(
            self.ed1,
            slug="phase-2",
            name="Phase II",
            ordinal=2,
            notes="Grouped provisionally.",
        )
        self.assertEqual(list(self.ed1.phases.all()), [p1, p2, p3])
        self.assertTrue(p1.is_approximate)
        self.assertFalse(p2.is_approximate)
        self.assertEqual(str(p1), "ed-1 · Phase I")

    def test_duplicate_ordinal_and_slug_rejected_within_edition(self):
        self.make_phase(self.ed1, slug="phase-1", name="Phase I", ordinal=1)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_phase(
                    self.ed1, slug="phase-1-dup", name="Phase I Dup", ordinal=1
                )
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_phase(
                    self.ed1, slug="phase-1", name="Phase I Slug Dup", ordinal=2
                )

    def test_same_ordinal_and_slug_allowed_across_editions(self):
        p1 = self.make_phase(self.ed1, slug="phase-1", name="Phase I", ordinal=1)
        p2 = self.make_phase(self.ed2, slug="phase-1", name="Year 1", ordinal=1)
        self.assertNotEqual(p1.pk, p2.pk)

    def test_zero_ordinal_rejected_by_check_constraint(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_phase(self.ed1, slug="zero", name="Zero", ordinal=0)

    def test_cannot_reparent_phase_with_assigned_subjects(self):
        phase = self.make_phase(self.ed1, slug="phase-1", name="Phase I", ordinal=1)
        self.make_subject(self.ed1, phase=phase, code="AN", sort_order=1)
        phase.edition = self.ed2
        with self.assertRaises(ValidationError) as ctx:
            phase.save()
        self.assertIn("edition", ctx.exception.message_dict)
        with self.assertRaises(ValidationError):
            phase.save(update_fields=["edition"])
        with self.assertRaises(ValidationError):
            phase.save(update_fields=["edition_id"])
        # Saving only an unrelated field must not trigger a spurious edition error.
        phase.name = "Phase I Renamed"
        phase.save(update_fields=["name"])
        phase.refresh_from_db()
        self.assertEqual(phase.edition_id, self.ed1.pk)
        self.assertEqual(phase.name, "Phase I Renamed")


class SubjectModelTests(CurriculumFoundationFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        prog = cls.make_programme()
        cls.ed1 = cls.make_edition(prog, slug="ed-1", year=2018)
        cls.ed2 = cls.make_edition(prog, slug="ed-2", year=2023)
        cls.p1 = cls.make_phase(cls.ed1, slug="phase-1", name="Phase I", ordinal=1)
        cls.p2 = cls.make_phase(cls.ed2, slug="phase-1", name="Phase I", ordinal=1)

    def test_unique_code_per_edition_and_same_code_across_editions(self):
        s1 = self.make_subject(
            self.ed1,
            phase=self.p1,
            code="AN",
            name="Human Anatomy",
            volume="Vol I",
            sort_order=2,
            source_pages="41–80",
            department_label="Anatomy",
        )
        s2 = self.make_subject(
            self.ed1, code="PY", name="Physiology", sort_order=1
        )
        s3 = self.make_subject(
            self.ed2, phase=self.p2, code="AN", name="Anatomy 2023", sort_order=1
        )
        self.assertEqual(list(self.ed1.subjects.all()), [s2, s1])
        self.assertEqual(str(s1), "AN — Human Anatomy")
        self.assertNotEqual(s1.pk, s3.pk)

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_subject(self.ed1, code="AN", name="Duplicate AN", sort_order=3)

    def test_nullable_phase_allowed(self):
        subj = self.make_subject(
            self.ed1, phase=None, code="BI", name="Biochemistry", sort_order=3
        )
        subj.full_clean()
        self.assertIsNone(subj.phase)

    def test_cross_edition_phase_rejected_on_create_update_and_clean(self):
        with self.assertRaises(ValidationError) as ctx:
            self.make_subject(
                self.ed1, phase=self.p2, code="PA", name="Pathology", sort_order=4
            )
        self.assertIn("phase", ctx.exception.message_dict)

        subj = self.make_subject(
            self.ed1, phase=self.p1, code="PH", name="Pharmacology", sort_order=5
        )
        subj.phase = self.p2
        with self.assertRaises(ValidationError):
            subj.full_clean()
        with self.assertRaises(ValidationError):
            subj.save()
        with self.assertRaises(ValidationError):
            subj.save(update_fields=["phase"])
        subj.refresh_from_db()
        self.assertEqual(subj.phase_id, self.p1.pk)

    def test_partial_update_prevents_cross_edition_inconsistency(self):
        subj = self.make_subject(
            self.ed1, phase=self.p1, code="PU1", name="Partial Update", sort_order=10
        )
        # Confirmed bug reproduction: mutate both edition and phase in memory,
        # then save only edition (so DB keeps Phase A while moving to Edition B).
        subj.edition = self.ed2
        subj.phase = self.p2
        with self.assertRaises(ValidationError) as ctx:
            subj.save(update_fields=["edition"])
        self.assertIn("phase", ctx.exception.message_dict)
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertEqual(subj.phase_id, self.p1.pk)

        # Same check using attname edition_id.
        subj.edition_id = self.ed2.pk
        subj.phase = self.p2
        with self.assertRaises(ValidationError) as ctx:
            subj.save(update_fields=["edition_id"])
        self.assertIn("phase", ctx.exception.message_dict)
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertEqual(subj.phase_id, self.p1.pk)

        # Same check when mutating both in memory and saving only phase/phase_id.
        subj.edition = self.ed2
        subj.phase = self.p2
        with self.assertRaises(ValidationError):
            subj.save(update_fields=["phase"])
        with self.assertRaises(ValidationError):
            subj.save(update_fields=["phase_id"])
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertEqual(subj.phase_id, self.p1.pk)

        # Changing only an unrelated field must succeed even if in-memory edition/phase differ.
        subj.edition = self.ed2
        subj.phase = self.p2
        subj.name = "Partial Update Renamed"
        subj.save(update_fields=["name"])
        subj.refresh_from_db()
        self.assertEqual(subj.name, "Partial Update Renamed")
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertEqual(subj.phase_id, self.p1.pk)

        # Changing both together (using field names or attnames or generator) must succeed.
        subj.edition = self.ed2
        subj.phase = self.p2
        subj.save(update_fields=(f for f in ("edition_id", "phase_id")))
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed2.pk)
        self.assertEqual(subj.phase_id, self.p2.pk)

        # Clearing phase to None while moving edition together must succeed.
        subj.edition = self.ed1
        subj.phase = None
        subj.save(update_fields=["edition", "phase"])
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertIsNone(subj.phase_id)

        # Moving edition when persisted phase is None must succeed even with partial update.
        subj.edition = self.ed2
        subj.save(update_fields=["edition"])
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed2.pk)
        self.assertIsNone(subj.phase_id)

    def test_cached_related_phase_and_update_or_create_validation(self):
        # Cached stale in-memory phase mutation must not fool save() validation.
        subj = self.make_subject(
            self.ed1, phase=self.p1, code="CACHE1", name="Cached", sort_order=11
        )
        # Mutate cached related object in memory without saving it to DB.
        subj.phase.edition = self.ed2
        subj.edition = self.ed2
        with self.assertRaises(ValidationError):
            subj.save()
        subj.refresh_from_db()
        self.assertEqual(subj.edition_id, self.ed1.pk)
        self.assertEqual(subj.phase_id, self.p1.pk)

        # update_or_create must reject invalid edition/phase combinations and accept valid ones.
        with self.assertRaises(ValidationError):
            Subject.objects.update_or_create(
                edition=self.ed1,
                code="UOC1",
                defaults={"name": "Invalid UOC", "sort_order": 12, "phase": self.p2},
            )
        self.assertFalse(Subject.objects.filter(edition=self.ed1, code="UOC1").exists())

        obj, created = Subject.objects.update_or_create(
            edition=self.ed1,
            code="UOC1",
            defaults={"name": "Valid UOC", "sort_order": 12, "phase": self.p1},
        )
        self.assertTrue(created)
        with self.assertRaises(ValidationError):
            Subject.objects.update_or_create(
                edition=self.ed1,
                code="UOC1",
                defaults={"phase": self.p2},
            )
        obj.refresh_from_db()
        self.assertEqual(obj.phase_id, self.p1.pk)

    def test_phase_deletion_preserves_subject(self):
        disposable_phase = self.make_phase(
            self.ed1, slug="phase-temp", name="Temp Phase", ordinal=9
        )
        subj = self.make_subject(
            self.ed1,
            phase=disposable_phase,
            code="FM",
            name="Forensic Medicine",
            sort_order=6,
        )
        disposable_phase.delete()
        subj.refresh_from_db()
        self.assertIsNone(subj.phase)
        self.assertTrue(Subject.objects.filter(pk=subj.pk).exists())


class TopicModelTests(CurriculumFoundationFixtureMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        prog = cls.make_programme()
        ed = cls.make_edition(prog, slug="ed-1")
        cls.an = cls.make_subject(ed, code="AN", name="Anatomy", sort_order=1)
        cls.py = cls.make_subject(ed, code="PY", name="Physiology", sort_order=2)

    def test_unique_seq_per_subject_and_same_seq_across_subjects(self):
        t1 = self.make_topic(self.an, seq=1, title="Anatomical terminology")
        t2 = self.make_topic(self.py, seq=1, title="General physiology")
        self.assertNotEqual(t1.pk, t2.pk)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                self.make_topic(self.an, seq=1, title="Duplicate seq")

    def test_duplicate_titles_allowed_with_distinct_sequences(self):
        first = self.make_topic(
            self.an,
            seq=10,
            title="Osteology",
            title_raw="Topic 10: Osteology (Upper Limb)",
        )
        second = self.make_topic(
            self.an,
            seq=20,
            title="Osteology",
            title_raw="Topic 20: Osteology (Lower Limb)",
        )
        self.assertEqual(first.title, second.title)
        self.assertNotEqual(first.seq, second.seq)
        self.assertNotEqual(first.title_raw, second.title_raw)

    def test_source_pages_missing_counts_and_ordering(self):
        later = self.make_topic(
            self.an,
            seq=3,
            title="Joints",
            declared_competencies=None,
            declared_certifications="",
            source_pdf_page=45,
            source_printed_page="43",
        )
        earlier = self.make_topic(
            self.an,
            seq=1,
            title="General Introduction",
            title_raw="General Introduction (original wording)",
            declared_competencies=5,
            declared_certifications="1",
            source_pdf_page=43,
            source_printed_page="iv",
        )
        self.assertEqual(list(self.an.topics.all()), [earlier, later])
        self.assertIsNone(later.declared_competencies)
        self.assertEqual(later.declared_certifications, "")
        self.assertEqual(earlier.source_pdf_page, 43)
        self.assertEqual(earlier.source_printed_page, "iv")
        self.assertEqual(str(earlier), "1. General Introduction")


class BackwardCompatibilityTests(CurriculumFoundationFixtureMixin, TestCase):
    def test_existing_kuhs_catalogue_unchanged(self):
        self.assertEqual(set(PROGRAMMES.keys()), {"nursing", "mbbs", "bpt", "mlt"})
        self.assertEqual(
            EDITIONS,
            {"nursing": "2021", "mbbs": "2023", "bpt": "2024", "mlt": "2024"},
        )
        self.assertEqual(len(PERIODS), 22)
        self.assertIn("mbbs-2023-p01", PERIODS)
        self.assertIn("nursing-2021-p01", PERIODS)

    def test_nursing_pilot_and_curriculum_links_unaffected_by_foundation_models(self):
        # Create synthetic MBBS edition records alongside existing KUHS pilot data.
        mbbs = self.make_programme(slug="mbbs", name="MBBS", short_name="MBBS")
        self.make_edition(
            mbbs,
            slug="cbme-2018",
            title="CBME 2018 Reference",
            year=2018,
            issuing_body="MCI/BoG",
        )
        call_command("seed_kerala", stdout=StringIO())
        self.assertEqual(CurriculumLink.objects.count(), 10)
        self.assertEqual(
            set(CurriculumLink.objects.values_list("unit", flat=True)),
            {study.unit_key for study in STUDIES},
        )
        response = self.client.get(reverse("kerala_map"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, STUDIES[0].title)
        mbbs_page = self.client.get(reverse("kerala_stage", args=["mbbs", 1]))
        self.assertEqual(mbbs_page.status_code, 200)
        self.assertContains(mbbs_page, "2023 regulations")

    def test_curriculum_link_access_control_preserved(self):
        users = get_user_model().objects
        owner = users.create_user("owner-cf", is_staff=True)
        student = users.create_user("student-cf")
        course = Course.objects.create(title="Private Course", instructor=owner)
        lesson = Lesson.objects.create(
            course=course, title="Private Lesson", body="Body", published=True
        )
        unit = "nursing-2021-p01-anat105-u01"
        CurriculumLink.objects.create(
            unit=unit, lesson=lesson, status=CurriculumLink.Status.REVIEWED
        )
        self.assertFalse(visible_links(student, [unit]).exists())
        course.students.add(student)
        self.assertTrue(visible_links(student, [unit]).exists())
        # Adding foundation records never alters CurriculumLink visibility.
        prog = self.make_programme(slug="mbbs", name="MBBS", short_name="MBBS")
        self.make_edition(prog, slug="cbme-2018")
        self.assertEqual(visible_links(owner, [unit]).count(), 1)
