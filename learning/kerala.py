from django.db.models import Q
from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .anatomy import STUDIES
from .atlas import resolve_bookmark
from .curriculum import NURSING, PERIODS, PROGRAMMES, period_key
from .models import CurriculumLink, LessonProgress
from .services.access import accessible_lessons_qs, accessible_simulations_qs
from .services.curriculum import visible_links


@require_safe
def kerala_map(request, programme="nursing", period=1):
    course = PROGRAMMES.get(programme)
    if not course or not 1 <= period <= len(course.stages):
        raise Http404
    stage = course.stages[period - 1]
    anatomy = course is NURSING and period == 1
    catalogue = PERIODS[period_key(programme, period)].units
    linked = list(visible_links(request.user, catalogue))
    for link in linked:
        link.unit_title = catalogue[link.unit]
    mapped = CurriculumLink.objects.filter(unit__in=catalogue)
    units = []
    completed = 0
    resume = None
    if anatomy:
        finished = set()
        if request.user.is_authenticated:
            finished = set(
                LessonProgress.objects.filter(
                    student=request.user,
                    completed=True,
                    lesson_id__in=[link.lesson_id for link in linked if link.lesson_id],
                ).values_list("lesson_id", flat=True)
            )
        groups = {study.unit_key: [] for study in STUDIES}
        other = []
        for link in linked:
            groups.get(link.unit, other).append(link)
        linked = other
        for study in STUDIES:
            materials = groups[study.unit_key]
            sample = next(
                (
                    link.lesson
                    for link in materials
                    if link.lesson_id and link.lesson.sample_key == study.key
                ),
                None,
            )
            done = bool(sample and sample.pk in finished)
            completed += int(done)
            if sample and not done and resume is None:
                resume = sample
            units.append(
                {
                    "study": study,
                    "links": materials,
                    "completed": done,
                    "views": [resolve_bookmark(key) for key in study.unit.models],
                }
            )
    requested_unit = request.GET.get("unit")
    start_unit = next((r["study"].number for r in units if not r["completed"]), 1)
    if requested_unit in {str(r["study"].number) for r in units}:
        start_unit = int(requested_unit)
    # Topic matches aid discovery only. Never grant access or imply official equivalence.
    lessons = accessible_lessons_qs(request.user)
    matches = Q(atlas_topic__in=stage.topics)
    if stage.planes:
        matches |= Q(planes_diagram=True)
    return render(
        request,
        "learning/kerala_map.html",
        {
            "programmes": PROGRAMMES,
            "code": programme,
            "programme": course,
            "period": period,
            "stage": stage,
            "units": units,
            "completed": completed,
            "resume": resume,
            "start_unit": start_unit,
            "linked": linked,
            "models": []
            if anatomy
            else [resolve_bookmark(key) for key in stage.topics],
            "lessons": lessons.filter(matches)
            .exclude(pk__in=mapped.filter(lesson__isnull=False).values("lesson"))
            .order_by("title", "pk"),
            "cases": accessible_simulations_qs(request.user)
            .filter(atlas_topic__in=stage.simulations)
            .exclude(
                pk__in=mapped.filter(simulation__isnull=False).values("simulation")
            )
            .order_by("title", "pk"),
            "amendments": "https://kuhs.ac.in/pdf/nursing/Amendments%20in%202021%20Syllabus%20Regulations%20BSc%20Nursing.pdf"
            if course is NURSING
            else None,
        },
    )
