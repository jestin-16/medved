"""Cohort-accurate faculty analytics and assessment reporting helpers."""

from collections import Counter, defaultdict

from ..models import Attempt, Course, LessonProgress, Simulation, SimulationAttempt
from ..roles import is_admin_user


def first_attempt_stats(attempts_qs):
    """Return (first_student_count, missed_counter, annotated_attempts)."""
    seen = {}
    missed = Counter()
    ordered = list(attempts_qs.select_related("student", "lesson").order_by("pk"))
    counts = Counter()
    annotated = []
    for attempt in ordered:
        counts[attempt.student_id] += 1
        attempt_num = counts[attempt.student_id]
        if attempt.student_id not in seen:
            seen[attempt.student_id] = attempt
            missed.update(
                a["objective"] for a in attempt.answers if not a.get("passed")
            )
        annotated.append({"attempt": attempt, "number": attempt_num})
    annotated.reverse()
    return len(seen), missed, annotated


def _safe_pct(num, denom):
    if not denom:
        return 0
    return round((num / denom) * 100)


def compute_faculty_analytics(user):
    """Compute current-cohort and historical metrics with minimal database queries."""
    courses_qs = Course.objects.prefetch_related("lessons", "students", "simulations")
    if not is_admin_user(user):
        courses_qs = courses_qs.filter(instructor=user)
    courses_list = list(courses_qs.order_by("title"))

    lesson_ids = []
    lesson_to_course = {}
    pub_lessons_by_course = {}
    active_students_by_course = {}
    sim_ids = []

    for c in courses_list:
        active_students_by_course[c.pk] = {s.pk for s in c.students.all()}
        pub_ids = set()
        for l in c.lessons.all():
            lesson_ids.append(l.pk)
            lesson_to_course[l.pk] = c.pk
            if l.published:
                pub_ids.add(l.pk)
        pub_lessons_by_course[c.pk] = pub_ids
        for sim in c.simulations.all():
            sim_ids.append(sim.pk)

    attempts = (
        list(
            Attempt.objects.filter(lesson_id__in=lesson_ids)
            .select_related("lesson", "student")
            .order_by("pk")
        )
        if lesson_ids
        else []
    )
    progress_rows = (
        list(LessonProgress.objects.filter(lesson_id__in=lesson_ids))
        if lesson_ids
        else []
    )
    sim_attempts = (
        list(
            SimulationAttempt.objects.filter(simulation_id__in=sim_ids)
            .select_related("simulation")
            .order_by("pk")
        )
        if sim_ids
        else []
    )

    # Index progress & attempts by course
    progress_by_course = defaultdict(list)
    for p in progress_rows:
        cid = lesson_to_course.get(p.lesson_id)
        if cid is not None:
            progress_by_course[cid].append(p)

    attempts_by_course = defaultdict(list)
    for att in attempts:
        cid = lesson_to_course.get(att.lesson_id)
        if cid is not None:
            attempts_by_course[cid].append(att)

    # Course completion metrics strictly bounded to active students × published lessons
    course_metrics = []
    for c in courses_list:
        active_ids = active_students_by_course[c.pk]
        pub_ids = pub_lessons_by_course[c.pk]
        possible = len(pub_ids) * len(active_ids)

        active_completed_pairs = set()
        former_student_ids = set()
        historical_completed_pairs = set()

        for p in progress_by_course[c.pk]:
            if p.lesson_id not in pub_ids:
                continue
            if p.student_id in active_ids:
                if p.completed:
                    active_completed_pairs.add((p.student_id, p.lesson_id))
            else:
                former_student_ids.add(p.student_id)
                if p.completed:
                    historical_completed_pairs.add((p.student_id, p.lesson_id))

        for att in attempts_by_course[c.pk]:
            if att.student_id not in active_ids:
                former_student_ids.add(att.student_id)

        completed = len(active_completed_pairs)
        pct = min(100, _safe_pct(completed, possible)) if possible else 0

        course_metrics.append(
            {
                "course": c,
                "students": len(active_ids),
                "published": len(pub_ids),
                "completion_pct": pct,
                "completed_pairs": completed,
                "possible_pairs": possible,
                "former_students": len(former_student_ids),
                "historical_completed_pairs": len(historical_completed_pairs),
                "total_attempts": len(attempts_by_course[c.pk]),
            }
        )

    # Per-lesson first attempt vs retake accuracy (current cohort vs all-time historical)
    first_seen_all = set()
    first_scores_all = Counter()
    first_totals_all = Counter()
    retake_scores_all = Counter()
    retake_totals_all = Counter()

    first_seen_current = set()
    first_scores_current = Counter()
    first_totals_current = Counter()
    retake_scores_current = Counter()
    retake_totals_current = Counter()

    missed_objectives = Counter()
    missed_objectives_current = Counter()
    former_by_lesson = defaultdict(set)

    for att in attempts:
        pair = (att.lesson_id, att.student_id)
        cid = lesson_to_course.get(att.lesson_id)
        is_active = att.student_id in active_students_by_course.get(cid, set())
        qcount = len(att.answers)
        pct = _safe_pct(att.score, qcount) if qcount else 0

        if not is_active:
            former_by_lesson[att.lesson_id].add(att.student_id)

        if pair not in first_seen_all:
            first_seen_all.add(pair)
            first_scores_all[att.lesson_id] += pct
            first_totals_all[att.lesson_id] += 1
            for ans in att.answers:
                if not ans.get("passed"):
                    key = (att.lesson.title, ans["objective"])
                    missed_objectives[key] += 1
                    if is_active:
                        missed_objectives_current[key] += 1
        else:
            retake_scores_all[att.lesson_id] += pct
            retake_totals_all[att.lesson_id] += 1

        if is_active:
            if pair not in first_seen_current:
                first_seen_current.add(pair)
                first_scores_current[att.lesson_id] += pct
                first_totals_current[att.lesson_id] += 1
            else:
                retake_scores_current[att.lesson_id] += pct
                retake_totals_current[att.lesson_id] += 1

    lesson_stats = []
    for c in courses_list:
        for l in sorted(c.lessons.all(), key=lambda x: x.pk):
            if not first_totals_all[l.pk]:
                continue
            lesson_stats.append(
                {
                    "lesson": l,
                    "course": c,
                    "students": first_totals_all[l.pk],
                    "current_students": first_totals_current[l.pk],
                    "former_students": len(former_by_lesson[l.pk]),
                    "first_avg": round(first_scores_all[l.pk] / first_totals_all[l.pk]),
                    "retake_avg": (
                        round(retake_scores_all[l.pk] / retake_totals_all[l.pk])
                        if retake_totals_all[l.pk]
                        else None
                    ),
                    "current_first_avg": (
                        round(
                            first_scores_current[l.pk] / first_totals_current[l.pk]
                        )
                        if first_totals_current[l.pk]
                        else None
                    ),
                    "current_retake_avg": (
                        round(
                            retake_scores_current[l.pk] / retake_totals_current[l.pk]
                        )
                        if retake_totals_current[l.pk]
                        else None
                    ),
                }
            )

    # Simulation performance (including archived simulations with preserved attempts)
    sim_attempts_by_id = defaultdict(list)
    for sa in sim_attempts:
        sim_attempts_by_id[sa.simulation_id].append(sa)

    sim_stats = []
    all_sims = [
        sim
        for c in courses_list
        for sim in sorted(c.simulations.all(), key=lambda x: (x.title, x.pk))
    ]
    for sim in all_sims:
        rows = sim_attempts_by_id[sim.pk]
        if not rows:
            continue
        active_ids = active_students_by_course.get(sim.course_id, set())
        done = [a for a in rows if a.completed]
        in_progress = [a for a in rows if not a.completed and not a.is_abandoned]
        abandoned = [a for a in rows if a.is_abandoned]
        unique_students = {a.student_id for a in rows}
        current_done = [a for a in done if a.student_id in active_ids]
        avg_pct = (
            round(
                sum(
                    (a.score / a.max_score * 100) if a.max_score else 0
                    for a in done
                )
                / len(done)
            )
            if done
            else None
        )
        completion_rate = (
            min(100, _safe_pct(len(done), len(done) + len(in_progress) + len(abandoned)))
            if rows
            else 0
        )
        sim_stats.append(
            {
                "sim": sim,
                "course": sim.course,
                "completions": len(done),
                "current_completions": len(current_done),
                "in_progress": len(in_progress),
                "abandoned": len(abandoned),
                "unique_students": len(unique_students),
                "completion_rate": completion_rate,
                "avg_pct": avg_pct,
                "is_archived": sim.is_archived,
            }
        )

    learning_gaps = [
        {
            "lesson": k[0],
            "objective": k[1],
            "misses": v,
            "current_misses": missed_objectives_current.get(k, 0),
        }
        for k, v in missed_objectives.most_common(12)
    ]

    return {
        "course_metrics": course_metrics,
        "lesson_stats": lesson_stats,
        "sim_stats": sim_stats,
        "learning_gaps": learning_gaps,
    }
