"""Tests for MBBS-026 (bookmarks), MBBS-042 (practice sets), MBBS-046 (6-state progress), and MBBS-047 (revision queue)."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import (
    Attempt,
    Bookmark,
    Competency,
    CompetencyBookmark,
    CompetencyIntegration,
    Course,
    CurriculumEdition,
    CurriculumLink,
    Lesson,
    LessonProgress,
    PracticeSet,
    PracticeSetAttempt,
    ProfessionalPhase,
    Programme,
    Question,
    RevisionCardState,
    Simulation,
    SimulationAttempt,
    Subject,
    Topic,
)
from .services.competency_progress import summarize_competency_progress
from .services.revision import (
    LEITNER_INTERVALS_DAYS,
    due_revision_cards,
    record_attempt_revision_outcomes,
    record_revision_outcome,
)


class PracticeProgressRevisionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.faculty = users.create_user("fac-m46", is_staff=True)
        cls.s1 = users.create_user("s1-m46")
        cls.s2 = users.create_user("s2-m46")

        cls.prog = Programme.objects.create(slug="mbbs", name="MBBS", short_name="MBBS")
        cls.ed = CurriculumEdition.objects.create(
            programme=cls.prog, slug="cbme-2018", title="CBME 2018", year=2018, issuing_body="MCI"
        )
        p1 = ProfessionalPhase.objects.create(edition=cls.ed, slug="p1", name="Phase I", ordinal=1)
        cls.an = Subject.objects.create(edition=cls.ed, phase=p1, code="AN", name="Anatomy", sort_order=1)
        cls.py = Subject.objects.create(edition=cls.ed, phase=p1, code="PY", name="Physiology", sort_order=2)
        cls.t_an = Topic.objects.create(subject=cls.an, seq=1, title="Planes")
        cls.c1 = Competency.objects.create(
            edition=cls.ed, subject=cls.an, topic=cls.t_an, code="AN1.1", wording="Planes", source_wording="Planes", core_status="Y"
        )
        cls.c2 = Competency.objects.create(
            edition=cls.ed, subject=cls.an, topic=cls.t_an, code="AN1.2", wording="Terms", source_wording="Terms", core_status="N"
        )
        # Cross-listing must NOT count as extra owner
        CompetencyIntegration.objects.create(
            host_subject=cls.py, competency=cls.c1, integration_type=CompetencyIntegration.TYPE_HORIZONTAL
        )

        cls.course = Course.objects.create(title="Synthetic AN", instructor=cls.faculty)
        cls.course.students.add(cls.s1)
        cls.lesson = Lesson.objects.create(course=cls.course, title="Planes", body="Body", published=True)
        cls.sim = Simulation.objects.create(course=cls.course, title="Planes Sim", overview="Sim", published=True)
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=cls.c1, lesson=cls.lesson, status=CurriculumLink.Status.REVIEWED
        )
        CurriculumLink.objects.create(
            unit="cbme-2018:AN1.1", competency=cls.c1, simulation=cls.sim, status=CurriculumLink.Status.REVIEWED
        )

        cls.q_multi = Question.objects.create(
            lesson=cls.lesson,
            question_type=Question.TYPE_MCQ,
            objective="Multi",
            prompt="Multi-tagged question?",
            option_a="A",
            option_b="B",
            option_c="C",
            option_d="D",
            correct="B",
            explanation="B is right.",
        )
        cls.q_multi.competencies.add(cls.c1, cls.c2)

    def test_simulation_competency_tags_are_active_and_separate_from_reviewed_links(self):
        from .roles import ensure_faculty_group

        self.faculty.groups.add(ensure_faculty_group())
        self.client.force_login(self.faculty)
        url = reverse("faculty_simulation_create")
        data = {"title": "Tag exercise", "course": self.course.pk, "discipline": "medicine",
                "mode": "case_study", "overview": "Synthetic", "competencies": [self.c2.pk]}
        self.assertEqual(self.client.post(url, data).status_code, 302)
        sim = Simulation.objects.get(title=data["title"])
        self.assertEqual(list(sim.competencies.all()), [self.c2])
        self.assertFalse(CurriculumLink.objects.filter(simulation=sim).exists())
        detail = reverse("simulation_detail", args=[sim.pk])
        self.assertContains(self.client.get(detail+"?preview=1"), "cbme-2018 · AN1.2")
        self.c2.is_active = False
        self.c2.save(update_fields=["is_active"])
        self.assertNotContains(self.client.get(detail+"?preview=1"), "AN1.2")
        self.assertIn("competencies", self.client.post(url, data).context["form"].errors)
        edit = reverse("faculty_simulation_edit", args=[sim.pk])
        self.assertEqual(self.client.post(edit, {**data, "form_kind": "sim", "competencies": [self.c1.pk]}).status_code, 302)
        self.assertEqual(list(sim.competencies.all()), [self.c1])
        self.client.force_login(self.s1)
        self.assertEqual(self.client.get(detail).status_code, 404)

    def test_competency_bookmarks_isolation_and_idempotency(self):
        # Legacy model Bookmark remains completely separate
        Bookmark.objects.create(student=self.s1, key="heart")
        self.client.force_login(self.s1)
        url = reverse("competency_bookmark_toggle", args=[self.c1.pk])
        self.assertEqual(self.client.post(url, {"action": "save"}).status_code, 302)
        self.assertEqual(self.client.post(url, {"action": "save"}).status_code, 302)
        self.assertEqual(CompetencyBookmark.objects.filter(student=self.s1).count(), 1)
        self.assertEqual(Bookmark.objects.filter(student=self.s1).count(), 1)

        # DB uniqueness constraint enforced
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CompetencyBookmark.objects.create(student=self.s1, competency=self.c1)

        # s2 cannot see or delete s1's bookmark
        self.client.force_login(self.s2)
        page2 = self.client.get(reverse("competency_bookmarks"))
        self.assertEqual(len(page2.context["rows"]), 0)
        self.client.post(url, {"action": "remove"})
        self.assertEqual(CompetencyBookmark.objects.filter(student=self.s1).count(), 1)

    def test_catalogue_search_and_paging_beyond_old_cutoffs(self):
        self.client.force_login(self.s1)
        Competency.objects.bulk_create([
            Competency(
                edition=self.ed, subject=self.an, topic=self.t_an,
                code=f"AN2.{i:03}", wording=f"Synthetic exercise {i}", source_wording="Fixture",
            ) for i in range(1, 212)
        ])
        target = Competency.objects.get(code="AN2.211")
        url = reverse("competency_bookmarks")
        self.assertNotContains(self.client.get(url), target.code)
        self.assertContains(self.client.get(url, {"page": 11}), target.code)
        self.assertContains(self.client.get(url, {"q": "exercise 211"}), target.code)
        self.assertContains(self.client.get(reverse("practice_sets"), {"page": 3}), target.code)
        self.assertContains(self.client.get(reverse("practice_sets"), {"q": "an2.211"}), target.code)
        toggle = reverse("competency_bookmark_toggle", args=[target.pk])
        self.assertRedirects(self.client.post(toggle + "?q=an2.211", {"action": "save"}), url + "?q=an2.211")
        Attempt.objects.create(
            student=self.s1, lesson=self.lesson, score=0,
            answers=[{"competency_keys": [target.stable_key], "passed": False}],
        )
        page = self.client.get(url, {"filter": "missed"})
        self.assertEqual(page.context["missed_count"], 1)
        self.assertEqual(page.context["rows"][0]["competency"], target)
        self.client.force_login(self.s2)
        self.assertEqual(self.client.get(url).context["missed_count"], 0)

    def test_catalogue_subject_filter_count_and_relevance_ranking(self):
        p2 = ProfessionalPhase.objects.create(edition=self.ed, slug="p2", name="Phase II", ordinal=2)
        pa = Subject.objects.create(edition=self.ed, phase=p2, code="PA", name="Pathology", sort_order=3)
        fm = Subject.objects.create(edition=self.ed, phase=p2, code="FM", name="Forensic Medicine", sort_order=4)
        t_pa1 = Topic.objects.create(subject=pa, seq=1, title="Introduction")
        t_pa10 = Topic.objects.create(subject=pa, seq=10, title="Infections")
        t_fm1 = Topic.objects.create(subject=fm, seq=1, title="General")

        pa11 = Competency.objects.create(
            edition=self.ed, subject=pa, topic=t_pa1, code="PA1.1",
            wording="Describe the role of a pathologist", source_wording="Role", core_status="Y",
        )
        pa101 = Competency.objects.create(
            edition=self.ed, subject=pa, topic=t_pa10, code="PA10.1",
            wording="Describe malaria", source_wording="Malaria", core_status="Y",
        )
        fm11 = Competency.objects.create(
            edition=self.ed, subject=fm, topic=t_fm1, code="FM1.1",
            wording="Role of pathology and anatomy in patient care", source_wording="FM", core_status="Y",
        )
        self.an.name = "Human Anatomy"
        self.an.save(update_fields=["name"])

        self.client.force_login(self.s1)
        url = reverse("competency_bookmarks")

        # Subject filter dropdown + exact count (edition-qualified option values)
        resp = self.client.get(url, {"subject": "PA"})
        self.assertContains(resp, '<select id="competency-subject" name="subject"', html=False)
        self.assertContains(resp, f"{self.ed.slug} · PA — Pathology")
        self.assertContains(resp, "<strong>2</strong> matching competencies", html=False)
        self.assertEqual([c.code for c in resp.context["available_competencies"]], ["PA1.1", "PA10.1"])

        # Unknown subject filter returns 0 honestly
        empty_subj = self.client.get(url, {"subject": "ZZZ"})
        self.assertContains(empty_subj, "<strong>0</strong> matching competencies", html=False)
        self.assertEqual(len(empty_subj.context["available_competencies"]), 0)

        # Relevance ranking: exact subject name beats wording match
        path_resp = self.client.get(url, {"q": "Pathology"})
        self.assertEqual(
            [c.code for c in path_resp.context["available_competencies"]],
            [pa11.code, pa101.code, fm11.code],
        )
        self.assertContains(path_resp, "<strong>3</strong> matching competencies", html=False)

        # Relevance ranking: exact subject code "PA" beats wording containing "pa" ("patient")
        pa_code_resp = self.client.get(url, {"q": "PA"})
        self.assertEqual(
            [c.code for c in pa_code_resp.context["available_competencies"]],
            [pa11.code, pa101.code, fm11.code],
        )

        # Relevance ranking: code dot-prefix "PA1" puts PA1.1 before PA10.1
        pa1_resp = self.client.get(url, {"q": "PA1"})
        self.assertEqual(
            [c.code for c in pa1_resp.context["available_competencies"]],
            [pa11.code, pa101.code],
        )

        # Relevance ranking: exact subject name & partial subject name beat wording match
        ha_resp = self.client.get(url, {"q": "Human Anatomy"})
        self.assertEqual(
            [c.code for c in ha_resp.context["available_competencies"]],
            [self.c1.code, self.c2.code],
        )
        anat_resp = self.client.get(url, {"q": "Anatomy"})
        self.assertEqual(
            [c.code for c in anat_resp.context["available_competencies"]],
            [self.c1.code, self.c2.code, fm11.code],
        )

        # Exact code match ranks first
        exact_resp = self.client.get(url, {"q": "AN1.1"})
        self.assertEqual(
            [c.code for c in exact_resp.context["available_competencies"]],
            [self.c1.code],
        )
        self.assertContains(exact_resp, "<strong>1</strong> matching competency", html=False)

        # Combined subject + query
        combo_resp = self.client.get(url, {"subject": "PA", "q": "malaria"})
        self.assertEqual(
            [c.code for c in combo_resp.context["available_competencies"]],
            [pa101.code],
        )

        # Practice sets search does NOT render the duplicate bookmark subject filter dropdown
        ps_resp = self.client.get(reverse("practice_sets"), {"q": "Pathology"})
        self.assertNotContains(ps_resp, 'id="competency-subject"')
        self.assertContains(ps_resp, "<strong>3</strong> matching competencies", html=False)

        # Edition-qualified subject filter isolates repeated subject codes across editions
        alt_ed = CurriculumEdition.objects.create(
            programme=self.ed.programme,
            slug="alt-2025",
            title="Alternate Synthetic Edition",
            year=2025,
            issuing_body="Test Body",
        )
        alt_p1 = ProfessionalPhase.objects.create(edition=alt_ed, slug="p1", name="Phase I", ordinal=1)
        alt_pa = Subject.objects.create(edition=alt_ed, phase=alt_p1, code="PA", name="Pathology (Alt)", sort_order=1)
        alt_t1 = Topic.objects.create(subject=alt_pa, seq=1, title="Alt Intro")
        Competency.objects.create(
            edition=alt_ed, subject=alt_pa, topic=alt_t1, code="PA1.1",
            wording="Alternate edition pathology objective", source_wording="Alt PA", core_status="Y",
        )

        # Selecting cbme-test:PA must NOT include alt-2025:PA1.1
        scoped_resp = self.client.get(url, {"subject": f"{self.ed.slug}:PA"})
        self.assertContains(scoped_resp, f'value="{self.ed.slug}:PA" selected', html=False)
        self.assertContains(scoped_resp, f'value="{alt_ed.slug}:PA"', html=False)
        self.assertEqual(
            [c.stable_key for c in scoped_resp.context["available_competencies"]],
            [f"{self.ed.slug}:PA1.1", f"{self.ed.slug}:PA10.1"],
        )
        # Selecting alt-2025:PA must return only alt-2025:PA1.1
        alt_resp = self.client.get(url, {"subject": f"{alt_ed.slug}:PA"})
        self.assertEqual(
            [c.stable_key for c in alt_resp.context["available_competencies"]],
            [f"{alt_ed.slug}:PA1.1"],
        )
        # themed_select.js?v=2 is loaded exactly once only on pages with themed selects
        prof_resp = self.client.get(reverse("account_profile"))
        self.assertEqual(scoped_resp.content.decode().count("themed_select.js?v=2"), 1)
        self.assertEqual(ps_resp.content.decode().count("themed_select.js?v=2"), 1)
        self.assertEqual(prof_resp.content.decode().count("themed_select.js?v=2"), 1)
        self.assertContains(prof_resp, 'id="id_study_period"')
        self.assertContains(prof_resp, 'data-themed-select="1"')
        self.assertContains(prof_resp, "platform.css?v=11")
        home_resp = self.client.get(reverse("home"))
        self.assertNotContains(home_resp, "themed_select.js")
        dash_resp = self.client.get(reverse("student_dashboard"))
        self.assertNotContains(dash_resp, "themed_select.js")
        self.assertContains(dash_resp, 'aria-label="Study shortcuts"')
        self.assertContains(dash_resp, "dash-quick-actions")
        # Sidebar links & active state indicators
        for nav_label in ("Competency bookmarks", "Practice sets", "Revision queue"):
            self.assertContains(dash_resp, nav_label)
        self.assertContains(scoped_resp, f'href="{url}" class="active"')
        self.assertContains(ps_resp, f'href="{reverse("practice_sets")}" class="active"')
        rev_resp = self.client.get(reverse("revision_queue"))
        self.assertContains(rev_resp, f'href="{reverse("revision_queue")}" class="active"')

    def test_practice_sets_dedup_access_and_no_official_grade_mutation(self):
        self.client.force_login(self.s1)
        # Invalid topic/subject combination rejected
        bad = self.client.post(
            reverse("practice_sets"),
            {"title": "Bad", "subject": self.py.pk, "topic": self.t_an.pk},
        )
        self.assertEqual(bad.status_code, 200)
        self.assertContains(bad, "does not belong")

        # Core-only filter returns deduplicated q_multi once
        resp = self.client.post(
            reverse("practice_sets"),
            {"title": "Core Drill", "subject": self.an.pk, "core_only": "1", "question_count": "5"},
        )
        self.assertEqual(resp.status_code, 302)
        take_url = resp["Location"]
        take_page = self.client.get(take_url)
        self.assertEqual(len(take_page.context["question_items"]), 1)
        self.assertTrue(take_page.context["insufficient"])

        # Submit practice set -> creates PracticeSetAttempt ONLY, NOT Attempt or LessonProgress
        submit = self.client.post(
            take_url,
            {
                str(self.q_multi.pk): "B",
                "question_versions": take_page.context["question_versions_json"],
            },
        )
        self.assertEqual(submit.status_code, 200)
        self.assertContains(submit, "1 of 1 correct")
        self.assertEqual(PracticeSetAttempt.objects.filter(student=self.s1).count(), 1)
        self.assertEqual(Attempt.objects.filter(student=self.s1).count(), 0)
        self.assertEqual(LessonProgress.objects.filter(student=self.s1).count(), 0)

        # s2 is NOT enrolled -> cannot see private course question even via practice builder
        self.client.force_login(self.s2)
        denied = self.client.post(
            reverse("practice_sets"),
            {"title": "Sneaky", "subject": self.an.pk},
        )
        self.assertEqual(denied.status_code, 200)
        self.assertContains(denied, "No accessible published questions")
        # s2 cannot open s1's practice set
        self.assertEqual(self.client.get(take_url).status_code, 404)

    def test_timed_set_keeps_clock_and_allows_late_formative_feedback(self):
        self.client.force_login(self.s1)
        created = self.client.post(reverse("practice_sets"), {"timed_minutes": 2})
        url = created["Location"]
        page = self.client.get(url)
        self.assertContains(page, 'data-seconds="120"')
        token = page.context["timer_token"]
        data = {
            "timer_token": token, "question_versions": page.context["question_versions_json"],
            str(self.q_multi.pk): "B",
        }
        session = self.client.session
        timer = next(iter(session["practice_timers"].values()))
        timer["started"] -= 125
        session.save()
        refreshed = self.client.get(url)
        self.assertEqual(refreshed.context["timer_token"], token)
        self.assertContains(refreshed, 'data-seconds="0"')
        self.assertEqual(self.client.post(url, {**data, "timer_token": "stale"}).status_code, 302)
        self.assertFalse(PracticeSetAttempt.objects.exists())
        result = self.client.post(url, data)
        self.assertContains(result, "Finished after the 2-minute target")
        self.assertContains(result, "1 of 1 correct")
        self.client.post(url, data)
        self.assertEqual(PracticeSetAttempt.objects.count(), 1)
        self.assertFalse(Attempt.objects.exists())
        new_page = self.client.get(url)
        self.assertNotEqual(new_page.context["timer_token"], token)
        data["timer_token"] = new_page.context["timer_token"]
        self.assertContains(self.client.post(url, data), "Finished within")

    def test_practice_set_rejects_stale_or_malformed_filters(self):
        self.client.force_login(self.s1)
        self.c2.is_active = False
        self.c2.save(update_fields=["is_active"])
        for field, value in (
            ("subject", "unknown"),
            ("topic", 999999),
            ("competency", self.c2.pk),
        ):
            with self.subTest(field=field):
                response = self.client.post(reverse("practice_sets"), {field: value})
                self.assertContains(response, "Choose a valid")
        self.assertFalse(PracticeSet.objects.exists())

    def test_practice_set_respects_unchecked_rationale_and_topic_edition(self):
        self.client.force_login(self.s1)
        response = self.client.post(reverse("practice_sets"), {"topic": self.t_an.pk})
        self.assertEqual(response.status_code, 302)
        practice_set = PracticeSet.objects.get(owner=self.s1)
        self.assertEqual(practice_set.edition_id, self.ed.pk)
        self.assertFalse(practice_set.instant_rationale)

    def test_six_state_competency_progress_separation_and_query_count(self):
        # Legacy snapshot without competency_keys stays unmapped
        Attempt.objects.create(
            student=self.s1,
            lesson=self.lesson,
            score=1,
            answers=[{"objective": "Legacy", "passed": True, "prompt": "Old"}],
        )
        # Digital activity: view, complete lesson, complete sim, pass quiz
        LessonProgress.objects.create(student=self.s1, lesson=self.lesson, completed=True)
        SimulationAttempt.objects.create(
            student=self.s1, simulation=self.sim, completed=True, score=10, max_score=10
        )
        Attempt.objects.create(
            student=self.s1,
            lesson=self.lesson,
            score=1,
            answers=[
                {
                    "question_id": self.q_multi.pk,
                    "competency_keys": ["cbme-2018:AN1.1"],
                    "competency_ids": [self.c1.pk],
                    "passed": True,
                }
            ],
        )

        # Verify bounded query count (4 queries: links, lesson_progress, sim_attempts, attempts)
        with self.assertNumQueries(4):
            summary = summarize_competency_progress(self.s1, [self.c1, self.c2])

        c1_state = summary[self.c1.pk]
        self.assertTrue(c1_state["viewed"])
        self.assertTrue(c1_state["lesson_completed"])
        self.assertTrue(c1_state["assessed"])
        self.assertTrue(c1_state["assessed_passed"])
        self.assertEqual(c1_state["assessed_attempts"], 1)
        self.assertTrue(c1_state["simulation_completed"])
        # HARD INVARIANT: digital activity NEVER sets observed or certified!
        self.assertFalse(c1_state["observed"])
        self.assertEqual(c1_state["observed_status"], "unavailable")
        self.assertFalse(c1_state["certified"])
        self.assertEqual(c1_state["certified_status"], "unavailable")

        # s2 sees nothing from s1
        s2_summary = summarize_competency_progress(self.s2, [self.c1, self.c2])
        self.assertFalse(s2_summary[self.c1.pk]["viewed"])
        self.assertFalse(s2_summary[self.c1.pk]["assessed"])
        self.assertFalse(s2_summary[self.c1.pk]["simulation_completed"])

    def test_revision_queue_leitner_schedule_idempotency_and_revocation(self):
        t0 = timezone.now()
        # No fake due items for a fresh learner
        self.assertEqual(due_revision_cards(self.s1, now=t0), [])

        att = Attempt.objects.create(
            student=self.s1,
            lesson=self.lesson,
            score=0,
            answers=[{"question_id": self.q_multi.pk, "passed": False}],
        )
        record_attempt_revision_outcomes(att, now=t0)
        card = RevisionCardState.objects.get(student=self.s1, question=self.q_multi)
        self.assertEqual(card.box, 1)
        self.assertEqual(card.next_due_at, t0 + timedelta(days=LEITNER_INTERVALS_DAYS[1]))

        # Duplicate replay of the SAME attempt MUST NOT advance or shift card
        record_attempt_revision_outcomes(att, now=t0 + timedelta(hours=5))
        card.refresh_from_db()
        self.assertEqual(card.box, 1)
        self.assertEqual(card.next_due_at, t0 + timedelta(days=1))

        # Not yet due at t0 + 12h; due at t0 + 2d
        self.assertEqual(len(due_revision_cards(self.s1, now=t0 + timedelta(hours=12))), 0)
        self.assertEqual(len(due_revision_cards(self.s1, now=t0 + timedelta(days=2))), 1)

        # Correct reviews advance Box 1 -> 2 -> 3 -> 4 -> 5 -> 5 (capped)
        t = t0 + timedelta(days=2)
        for expected_box, i in [(2, 1), (3, 2), (4, 3), (5, 4), (5, 5)]:
            record_revision_outcome(self.s1, self.q_multi.pk, True, token=f"ok-{i}", now=t)
            card.refresh_from_db()
            self.assertEqual(card.box, expected_box)
            self.assertEqual(card.next_due_at, t + timedelta(days=LEITNER_INTERVALS_DAYS[expected_box]))
            t = card.next_due_at + timedelta(hours=1)

        # Incorrect resets back to Box 1
        record_revision_outcome(self.s1, self.q_multi.pk, False, token="miss-again", now=t)
        card.refresh_from_db()
        self.assertEqual(card.box, 1)

        # Revoking enrolment hides the card from due_revision_cards()
        self.course.students.remove(self.s1)
        self.assertEqual(due_revision_cards(self.s1, now=t + timedelta(days=5)), [])
