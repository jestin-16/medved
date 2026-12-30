"""Course resource management, authorized downloads, and atlas resource API."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404, HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from ..anatomy import STUDIES
from ..forms import CourseResourceForm
from ..models import CourseResource
from ..roles import is_admin_user, is_faculty_user
from ..services.access import (
    accessible_lessons_qs,
    accessible_resources_qs,
    faculty_resource_or_404,
)
from ..services.curriculum import visible_links
from ..services.resources import (
    permitted_lessons_for_resources,
    should_serve_as_attachment,
    validate_resource_relations,
)


@require_GET
def atlas_resources_api(request):
    topic = request.GET.get("topic", "").strip()
    if not topic:
        return JsonResponse({"resources": [], "lessons": []})

    resources = []
    for r in accessible_resources_qs(request.user).filter(atlas_topic=topic)[:8]:
        url = (
            reverse("resource_download", args=[r.pk])
            if r.file
            else (
                r.external_url
                or (
                    reverse("lesson", args=[r.lesson_id])
                    if r.lesson_id
                    else reverse("library")
                )
            )
        )
        resources.append(
            {
                "id": r.pk,
                "title": r.title,
                "type": r.get_resource_type_display(),
                "visibility": r.get_visibility_display(),
                "summary": r.summary[:160],
                "url": url,
                "external": bool(r.external_url and not r.file),
            }
        )

    guides = {s.key: s for s in STUDIES if topic in s.unit.models or topic == s.image}
    units = [study.unit_key for study in guides.values()]
    studies = []
    for link in visible_links(request.user, units).filter(
        lesson__sample_key__in=guides
    ):
        guide = guides[link.lesson.sample_key]
        if link.unit == guide.unit_key:
            studies.append(
                {
                    "id": link.lesson_id,
                    "number": guide.number,
                    "title": link.lesson.title,
                    "url": reverse("lesson", args=[link.lesson_id]),
                }
            )
    lessons = [
        {
            "id": l.pk,
            "title": l.title,
            "course": l.course.title,
            "url": reverse("lesson", args=[l.pk]),
        }
        for l in accessible_lessons_qs(request.user).filter(atlas_topic=topic)[:5]
    ]
    return JsonResponse(
        {
            "resources": resources,
            "lessons": lessons,
            "studies": sorted(studies, key=lambda row: row["number"]),
        }
    )


def resource_download(request, pk):
    resource = get_object_or_404(accessible_resources_qs(request.user), pk=pk)
    if not resource.file:
        raise Http404("No file attached to this resource.")
    try:
        fh = resource.file.open("rb")
    except OSError:
        raise Http404("Resource file is unavailable.")
    as_attachment = should_serve_as_attachment(resource.file.name)
    response = FileResponse(fh, as_attachment=as_attachment)
    response["X-Content-Type-Options"] = "nosniff"
    if resource.visibility == CourseResource.VISIBILITY_ENROLLED:
        response["Cache-Control"] = "private, no-store"
    return response


@login_required
@require_GET
def faculty_resource_lessons_api(request):
    """Return JSON lessons belonging to the requested faculty-owned course."""
    if not is_faculty_user(request.user):
        return JsonResponse({"error": "Forbidden"}, status=403)
    raw_course_id = request.GET.get("course_id", "").strip()
    if not raw_course_id:
        return JsonResponse({"lessons": []})
    try:
        course_id = int(raw_course_id)
    except ValueError:
        return JsonResponse({"lessons": []}, status=400)
    lessons = [
        {
            "id": l.pk,
            "title": l.title,
            "published": l.published,
            "public_sample": l.public_sample,
        }
        for l in permitted_lessons_for_resources(request.user, course_id=course_id)
    ]
    return JsonResponse({"lessons": lessons})


@login_required
@require_http_methods(["GET", "POST"])
def faculty_resources(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    form = CourseResourceForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
        user=request.user,
    )
    if form.is_valid():
        res = form.save(commit=False)
        if (
            not is_admin_user(request.user)
            and res.course.instructor_id != request.user.pk
        ):
            raise Http404
        res.created_by = request.user
        res.save()
        messages.success(request, f"Resource '{res.title}' saved.")
        return redirect("faculty_resources")

    qs = CourseResource.objects.select_related("course", "lesson")
    if not is_admin_user(request.user):
        qs = qs.filter(course__instructor=request.user)
    return render(
        request,
        "learning/faculty_resources.html",
        {"form": form, "resources": qs},
    )


@login_required
@require_http_methods(["GET", "POST"])
def faculty_resource_edit(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    res = faculty_resource_or_404(request.user, pk)
    form = CourseResourceForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
        instance=res,
        user=request.user,
        lock_course=True,
    )
    if form.is_valid():
        updated = form.save(commit=False)
        updated.course = res.course
        updated.created_by = res.created_by
        rel_errors = validate_resource_relations(
            updated.course, updated.lesson, updated.visibility
        )
        if rel_errors:
            for field_name, message in rel_errors.items():
                form.add_error(field_name, message)
        else:
            updated.save()
            messages.success(request, f"Updated resource '{updated.title}'.")
            return redirect("faculty_resources")
    return render(
        request,
        "learning/faculty_resource_edit.html",
        {"form": form, "resource": res},
    )


@login_required
@require_POST
def faculty_resource_delete(request, pk):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    res = faculty_resource_or_404(request.user, pk)
    res.delete()
    messages.success(request, "Resource deleted.")
    return redirect("faculty_resources")
