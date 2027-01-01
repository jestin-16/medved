"""Tests for MBBS-012 CurriculumLink competency FK integration and access control."""

from io import StringIO

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .anatomy import STUDIES
from .models import (
    Attempt,
    Competency,
    Course,
    CourseResource,
    CurriculumEdition,
    CurriculumLink,
    Lesson,
    ProfessionalPhase,
    Programme,
    Simulation,
    Subject,
    Topic,
)
from .roles import ensure_faculty_group
from .services.curriculum import (
    owned_links,
    unit_key_for_competency,
    visible_competency_links,
    visible_links,
)


class CurriculumLinkCompetencyTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.admin = users.create_superuser("admin-m12", "a@example.org", "pw")
        cls.owner = users.create_user("owner-m12", is_staff=True)
        cls.other_faculty = users.create_user("other-m12", is_staff=True)
        for fac in (cls.owner, cls.other_faculty):
            fac.groups.add(ensure_faculty_group())
        cls.enrolled = users.create_user("enrolled-m12")
        cls.outsider = users.create_user("outsider-m12")

        cls.prog = Programme.objects.create(slug="mbbs", name="MBBS", short_name="MBBS")
        cls.ed1 = CurriculumEdition.objects.create(
            programme=cls.prog, slug="cbme-2018", title="CBME 2018", year=2018, issuing_body="MCI"
        )
        cls.ed2 = CurriculumEdition.objects.create(
            programme=cls.prog, slug="kuhs-mbbs-2023", title="KUHS 2023", year=2023, issuing_body="KUHS"
        )
        p1 = ProfessionalPhase.objects.create(edition=cls.ed1, slug="p1", name="Phase I", ordinal=1)
        s1 = Subject.objects.create(edition=cls.ed1, phase=p1, code="AN", name="Anatomy", sort_order=1)
        t1 = Topic.objects.create(subject=s1, seq=1, title="Terminology")
        cls.c1 = Competency.objects.create(
            edition=cls.ed1, subject=s1, topic=t1, code="AN1.1", wording="Planes 1", source_wording="Planes 1"
        )
        cls.c2 = Competency.objects.create(
            edition=cls.ed1, subject=s1, topic=t1, code="AN1.2", wording="Planes 2", source_wording="Planes 2"
        )
        s2 = Subject.objects.create(edition=cls.ed2, code="AN", name="Anatomy 2023", sort_order=1)
        t2 = Topic.objects.create(subject=s2, seq=1, title="Terminology")
        cls.c_ed2 = Competency.objects.create(
            edition=cls.ed2, subject=s2, topic=t2, code="AN1.1", wording="KUHS Planes", source_wording="KUHS Planes"
        )

        cls.course = Course.objects.create(title="Anatomy Course", instructor=cls.owner)
        cls.course.students.add(cls.enrolled)
        cls.pub_lesson = Lesson.objects.create(
            course=cls.course, title="Shared Planes Lesson", body="Body", published=True, public_sample=False
        )
        cls.draft_lesson = Lesson.objects.create(
            course=cls.course, title="Unpublished Lesson", body="Body", published=False, public_sample=False
        )
        cls.sample_lesson = Lesson.objects.create(
            course=cls.course, title="Public Sample Lesson", body="Body", published=True, public_sample=True
        )
        cls.private_res = CourseResource.objects.create(
            course=cls.course, lesson=cls.pub_lesson, title="Enrolled Handout", content="Secret note",
            visibility=CourseResource.VISIBILITY_ENROLLED,
        )
        cls.active_sim = Simulation.objects.create(
            course=cls.course, title="Active Sim", overview="Case", published=True, is_archived=False
        )
        cls.archived_sim = Simulation.objects.create(
            course=cls.course, title="Archived Sim", overview="Case", published=True, is_archived=True
        )

    def test_nursing_pilot_links_preserved_with_null_competency(self):
        call_command("seed_kerala", stdout=StringIO())
        self.assertEqual(CurriculumLink.objects.filter(competency__isnull=True).count(), 10)
        self.assertEqual(
            set(CurriculumLink.objects.values_list("unit", flat=True)),
            {s.unit_key for s in STUDIES},
        )
        # Existing Nursing page still serves cleanly.
        self.assertEqual(self.client.get(reverse("kerala_map")).status_code, 200)

    def test_stable_unit_key_validation_and_partial_updates(self):
        key = unit_key_for_competency(self.c1)
        self.assertEqual(key, "cbme-2018:AN1.1")
        # Mismatched unit key rejected on create.
        with self.assertRaises(ValidationError) as ctx:
            CurriculumLink.objects.create(unit="cbme-2018:WRONG", competency=self.c1, lesson=self.pub_lesson)
        self.assertIn("unit", ctx.exception.message_dict)
        # Cross-edition unit key rejected.
        with self.assertRaises(ValidationError):
            CurriculumLink.objects.create(unit="kuhs-mbbs-2023:AN1.1", competency=self.c1, lesson=self.pub_lesson)

        link = CurriculumLink.objects.create(
            unit=key, competency=self.c1, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )
        # Partial update mutating both in memory but saving only unit -> rejected.
        link.unit = "kuhs-mbbs-2023:AN1.1"
        link.competency = self.c_ed2
        with self.assertRaises(ValidationError):
            link.save(update_fields=["unit"])
        with self.assertRaises(ValidationError):
            link.save(update_fields=["competency"])
        with self.assertRaises(ValidationError):
            link.save(update_fields=["competency_id"])
        # Saving both together succeeds.
        link.save(update_fields=["unit", "competency"])
        link.refresh_from_db()
        self.assertEqual(link.unit, "kuhs-mbbs-2023:AN1.1")
        self.assertEqual(link.competency_id, self.c_ed2.pk)

        # Cannot delete a competency referenced by CurriculumLink.
        with self.assertRaises(ProtectedError):
            self.c_ed2.delete()

        # Cannot rename competency code while linked.
        self.c_ed2.code = "AN1.99"
        with self.assertRaises(ValidationError) as ctx:
            self.c_ed2.save(update_fields=["code"])
        self.assertIn("code", ctx.exception.message_dict)

    def test_one_material_constraint_and_shared_lesson_multiple_competencies(self):
        # One lesson supports two competencies without duplicating lesson or attempts.
        attempt = Attempt.objects.create(student=self.enrolled, lesson=self.pub_lesson, score=2, answers=[])
        l1 = CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )
        l2 = CurriculumLink.objects.create(
            unit="cbme-2018:AN1.2", competency=self.c2, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )
        self.assertEqual(l1.lesson_id, l2.lesson_id)
        self.assertEqual(Lesson.objects.filter(title="Shared Planes Lesson").count(), 1)
        self.assertEqual(Attempt.objects.filter(pk=attempt.pk).count(), 1)

        # Duplicate (competency, lesson) rejected even with different unit attempted.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CurriculumLink.objects.create(
                    unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.pub_lesson
                )
        # Multiple material targets rejected by one_curriculum_target check constraint.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CurriculumLink.objects.create(
                    unit="cbme-2018:AN1.1",
                    competency=self.c1,
                    lesson=self.draft_lesson,
                    resource=self.private_res,
                )

    def test_access_control_boundaries_and_direct_urls(self):
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.draft_lesson, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.sample_lesson, status=CurriculumLink.Status.SAMPLE
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, resource=self.private_res, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, simulation=self.active_sim, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, simulation=self.archived_sim, status=CurriculumLink.Status.REVIEWED
        )
        draft_link = CurriculumLink.objects.create(
            unit="cbme-2018:AN1.2", competency=self.c2, lesson=self.sample_lesson, status=CurriculumLink.Status.DRAFT
        )

        # Anonymous user: sees NOTHING by default (include_samples=False); sees only public sample if opted in.
        self.assertEqual(visible_competency_links(None, [self.c1, self.c2]).count(), 0)
        sample_vis = list(visible_competency_links(None, [self.c1, self.c2], include_samples=True))
        self.assertEqual([l.lesson_id for l in sample_vis], [self.sample_lesson.pk])
        # Direct URL: private lesson returns 404 to anonymous users (no existence leak); public sample returns 200.
        self.assertEqual(self.client.get(reverse("lesson", args=[self.pub_lesson.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("lesson", args=[self.sample_lesson.pk])).status_code, 200)

        # Non-enrolled student: denied private lesson, resource, active sim; sees none of reviewed private links.
        self.client.force_login(self.outsider)
        self.assertEqual(visible_competency_links(self.outsider, [self.c1, self.c2]).count(), 0)
        self.assertEqual(self.client.get(reverse("lesson", args=[self.pub_lesson.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("lesson", args=[self.draft_lesson.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("resource_download", args=[self.private_res.pk])).status_code, 404)

        # Enrolled student: sees reviewed published lesson + enrolled resource + active sim; NOT draft lesson, archived sim, or draft link.
        self.client.force_login(self.enrolled)
        enrolled_links = list(visible_competency_links(self.enrolled, [self.c1, self.c2]))
        self.assertEqual(len(enrolled_links), 3)
        self.assertNotIn(draft_link.pk, [l.pk for l in enrolled_links])
        self.assertEqual(self.client.get(reverse("lesson", args=[self.pub_lesson.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("lesson", args=[self.draft_lesson.pk])).status_code, 404)

        # Other faculty (non-owner): cannot see owner's links in owned_links() or private materials.
        self.assertEqual(owned_links(self.other_faculty).count(), 0)
        self.assertEqual(owned_links(self.owner).count(), 7)
        self.assertEqual(owned_links(self.admin).count(), 7)

        # Existing visible_links() with unit key also respects draft/archived/unpublished rules.
        self.assertEqual(visible_links(self.enrolled, ["cbme-2018:AN1.1"]).count(), 4)  # includes sample
        self.assertEqual(visible_links(self.outsider, ["cbme-2018:AN1.1"]).count(), 1)  # sample only

    def test_defect_3a_edition_slug_immutable_keeps_link_keys_consistent(self):
        """Regression test for Defect 3A: editing CurriculumEdition.slug must not leave stale CurriculumLink keys."""
        key = unit_key_for_competency(self.c1)
        self.assertEqual(key, "cbme-2018:AN1.1")
        link = CurriculumLink.objects.create(
            unit=key, competency=self.c1, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )

        # Partial save attempting to mutate edition slug must be rejected.
        self.ed1.slug = "changed-edition"
        with self.assertRaises(ValidationError) as ctx:
            self.ed1.save(update_fields=["slug"])
        self.assertIn("slug", ctx.exception.message_dict)

        # Full save and full_clean must also reject slug mutation.
        with self.assertRaises(ValidationError) as ctx:
            self.ed1.full_clean()
        self.assertIn("slug", ctx.exception.message_dict)
        with self.assertRaises(ValidationError) as ctx:
            self.ed1.save()
        self.assertIn("slug", ctx.exception.message_dict)

        # update_or_create changing slug via defaults is rejected (lookup by pk).
        with self.assertRaises(ValidationError):
            CurriculumEdition.objects.update_or_create(
                pk=self.ed1.pk, defaults={"slug": "changed-edition-uoc"}
            )

        self.ed1.refresh_from_db()
        link.refresh_from_db()
        self.assertEqual(self.ed1.slug, "cbme-2018")
        self.assertEqual(link.unit, "cbme-2018:AN1.1")
        self.assertEqual(unit_key_for_competency(link.competency), link.unit)

        # Unrelated metadata edits (including with deferred slug) must succeed.
        deferred = CurriculumEdition.objects.only("title").get(pk=self.ed1.pk)
        deferred.title = "CBME 2018 Updated Title"
        deferred.save()
        deferred.refresh_from_db()
        self.assertEqual(deferred.title, "CBME 2018 Updated Title")
        self.assertEqual(deferred.slug, "cbme-2018")

        deferred2 = CurriculumEdition.objects.only("title").get(pk=self.ed1.pk)
        deferred2.title = "CBME 2018 Partial Metadata"
        deferred2.save(update_fields=["title"])
        deferred2.refresh_from_db()
        self.assertEqual(deferred2.title, "CBME 2018 Partial Metadata")

        # Stale in-memory edition slug mutation must not fool CurriculumLink validation.
        stale_comp = Competency.objects.select_related("edition").get(pk=self.c1.pk)
        stale_comp.edition.slug = "stale-in-memory"
        with self.assertRaises(ValidationError):
            CurriculumLink.objects.create(
                unit="stale-in-memory:AN1.1", competency=stale_comp, lesson=self.draft_lesson
            )

        # Programme reassignment on an edition with dependent records must be rejected.
        other_prog = Programme.objects.create(slug="nursing", name="Nursing", short_name="NURS")
        self.ed1.programme = other_prog
        with self.assertRaises(ValidationError) as ctx:
            self.ed1.save(update_fields=["programme"])
        self.assertIn("programme", ctx.exception.message_dict)
        with self.assertRaises(ValidationError) as ctx:
            self.ed1.full_clean()
        self.assertIn("programme", ctx.exception.message_dict)
        self.ed1.refresh_from_db()
        self.assertEqual(self.ed1.programme_id, self.prog.pk)

        # Deletion of edition with linked Competency/CurriculumLink is blocked by PROTECT.
        with self.assertRaises(ProtectedError):
            self.ed1.delete()

    def test_inactive_competency_hidden_from_learner_link_services(self):
        """Regression test for 3C: inactive competencies must not surface in visible_competency_links or visible_links."""
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=self.c1, lesson=self.pub_lesson, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.2", competency=self.c2, lesson=self.sample_lesson, status=CurriculumLink.Status.SAMPLE
        )
        # Legacy Nursing link (competency=None) remains visible.
        CurriculumLink.objects.create(
            unit="nursing-2021-p01-anat105-u01", lesson=self.sample_lesson, status=CurriculumLink.Status.SAMPLE
        )
        self.c1.is_active = False
        self.c1.save(update_fields=["is_active"])
        self.c2.is_active = False
        self.c2.save(update_fields=["is_active"])

        self.assertEqual(visible_competency_links(self.enrolled, [self.c1, self.c2], include_samples=True).count(), 0)
        self.assertEqual(visible_links(self.enrolled, ["cbme-2018:AN1.1", "cbme-2018:AN1.2"]).count(), 0)
        self.assertEqual(visible_links(self.outsider, ["nursing-2021-p01-anat105-u01"]).count(), 1)
