from django.db.models import Q
from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .atlas import resolve_bookmark
from .curriculum import ANATOMY, NURSING, PERIODS, PROGRAMMES, period_key
from .models import CurriculumLink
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
    units = (
        [(unit, [resolve_bookmark(key) for key in unit.models]) for unit in ANATOMY]
        if anatomy
        else []
    )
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
