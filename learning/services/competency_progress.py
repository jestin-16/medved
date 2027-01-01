"""6-state CompetencyProgress summary service (MBBS-046).

States are kept strictly separate:
  1. viewed               — LessonProgress exists for an accessible/reviewed linked lesson
  2. lesson_completed     — LessonProgress.completed=True for an accessible/reviewed linked lesson
  3. assessed             — Attempt.answers snapshot explicitly records competency key/id
  4. simulation_completed — SimulationAttempt.completed=True for a linked simulation
  5. observed             — ALWAYS False / unavailable (requires future faculty sign-off)
  6. certified            — ALWAYS False / unavailable (requires future faculty sign-off)

Digital activity (views, quizzes, 3D clicks, scores, simulations, elapsed time)
MUST NEVER infer or populate `observed` or `certified`.
"""

from collections import defaultdict

from ..models import Attempt, CurriculumLink, LessonProgress, SimulationAttempt
from .curriculum import visible_competency_links


def summarize_competency_progress(user, competencies):
    """Return a dict mapping competency.pk -> 6-state progress dict in O(1) queries.

    Cross-listings (CompetencyIntegration) are intentionally excluded so they
    cannot inflate owning competency counts.
    """
    comp_list = list(competencies)
    if not comp_list:
        return {}

    comp_ids = [c.pk for c in comp_list]
    key_to_id = {}
    for c in comp_list:
        if hasattr(c, "edition") and c.edition is not None:
            key_to_id[f"{c.edition.slug}:{c.code}"] = c.pk

    result = {
        c.pk: {
            "competency_id": c.pk,
            "code": c.code,
            "viewed": False,
            "lesson_completed": False,
            "assessed": False,
            "assessed_passed": False,
            "assessed_attempts": 0,
            "simulation_completed": False,
            "observed": False,
            "observed_status": "unavailable",
            "certified": False,
            "certified_status": "unavailable",
        }
        for c in comp_list
    }

    if not user or not user.is_authenticated:
        return result

    # 1 & 2 & 4: Resolve reviewed, active, access-controlled links only.
    links = list(
        visible_competency_links(user, comp_ids, include_samples=False).values_list(
            "competency_id", "lesson_id", "simulation_id"
        )
    )
    lesson_to_comps = defaultdict(set)
    sim_to_comps = defaultdict(set)
    for cid, lid, sid in links:
        if lid:
            lesson_to_comps[lid].add(cid)
        if sid:
            sim_to_comps[sid].add(cid)

    if lesson_to_comps:
        for lp in LessonProgress.objects.filter(
            student=user, lesson_id__in=lesson_to_comps.keys()
        ).values("lesson_id", "completed"):
            for cid in lesson_to_comps[lp["lesson_id"]]:
                result[cid]["viewed"] = True
                if lp["completed"]:
                    result[cid]["lesson_completed"] = True

    if sim_to_comps:
        for sim_id in (
            SimulationAttempt.objects.filter(
                student=user,
                simulation_id__in=sim_to_comps.keys(),
                completed=True,
                is_abandoned=False,
            )
            .values_list("simulation_id", flat=True)
            .distinct()
        ):
            for cid in sim_to_comps[sim_id]:
                result[cid]["simulation_completed"] = True

    # 3: Assessed evidence comes strictly from immutable Attempt.answers snapshots.
    # Legacy snapshots without competency_keys/competency_ids stay unmapped.
    comp_id_set = set(comp_ids)
    for answers in Attempt.objects.filter(student=user).values_list("answers", flat=True):
        if not isinstance(answers, list):
            continue
        for entry in answers:
            if not isinstance(entry, dict):
                continue
            matched_ids = set()
            for raw_id in entry.get("competency_ids") or []:
                if raw_id in comp_id_set:
                    matched_ids.add(raw_id)
            for raw_key in entry.get("competency_keys") or []:
                cid = key_to_id.get(raw_key)
                if cid is not None:
                    matched_ids.add(cid)
            passed = bool(entry.get("passed"))
            for cid in matched_ids:
                result[cid]["assessed"] = True
                result[cid]["assessed_attempts"] += 1
                if passed:
                    result[cid]["assessed_passed"] = True

    return result
