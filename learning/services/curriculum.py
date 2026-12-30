"""Curriculum links never confer access to their targets."""

from django.db.models import Q

from ..anatomy import BY_SAMPLE, STUDIES
from ..models import CourseResource, CurriculumLink, Lesson, Simulation
from ..roles import is_admin_user
from .access import (
    accessible_lessons_qs,
    accessible_resources_qs,
    accessible_simulations_qs,
)


def related_links():
    return CurriculumLink.objects.select_related(
        "lesson__course", "resource__course", "resource__lesson", "simulation__course"
    ).order_by("pk")


def visible_links(user, units):
    return related_links().filter(
        Q(lesson__in=accessible_lessons_qs(user))
        | (
            Q(resource__in=accessible_resources_qs(user))
            & (Q(resource__lesson__isnull=True) | Q(resource__lesson__published=True))
        )
        | Q(simulation__in=accessible_simulations_qs(user)),
        unit__in=units,
        status__in=[CurriculumLink.Status.REVIEWED, CurriculumLink.Status.SAMPLE],
    )


def owned_links(user):
    links = related_links()
    if is_admin_user(user):
        return links
    return links.filter(
        Q(lesson__course__instructor=user)
        | Q(resource__course__instructor=user)
        | Q(simulation__course__instructor=user)
    )


def owned_materials(user):
    for kind, model in (
        ("lesson", Lesson),
        ("resource", CourseResource),
        ("simulation", Simulation),
    ):
        qs = model.objects.select_related("course")
        if not is_admin_user(user):
            qs = qs.filter(course__instructor=user)
        if kind == "simulation":
            qs = qs.filter(is_archived=False)
        for item in qs.order_by("course__title", "title", "pk"):
            yield f"{kind}-{item.pk}", (kind, item)


def next_study(user, lesson):
    study = BY_SAMPLE.get(lesson.sample_key)
    if not study or study.number == len(STUDIES):
        return None
    following = STUDIES[study.number]
    link = (
        visible_links(user, [following.unit_key])
        .filter(lesson__sample_key=following.key)
        .first()
    )
    return link.lesson if link else None
