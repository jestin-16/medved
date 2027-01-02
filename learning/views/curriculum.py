from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponseBadRequest, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from ..curriculum import PERIOD_CHOICES, PERIODS
from ..models import CurriculumLink
from ..organs import UTERUS_STUDY, get_eligible_organ_studies, get_organ_study
from ..roles import is_faculty_user
from ..services.curriculum import owned_links, owned_materials


@login_required
@require_http_methods(["GET", "POST"])
def coverage(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    selected = PERIODS.get(request.GET.get("period", "nursing-2021-p01"))
    if not selected:
        raise Http404
    units = selected.units
    materials = dict(owned_materials(request.user))
    links = owned_links(request.user).filter(unit__in=units)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add":
            unit = request.POST.get("unit")
            value = request.POST.get("material")
            if unit not in units or value not in materials:
                return HttpResponseBadRequest(
                    "Choose a unit and one of your materials."
                )
            kind, item = materials[value]
            _, created = CurriculumLink.objects.get_or_create(unit=unit, **{kind: item})
            messages.info(
                request,
                "Draft link added."
                if created
                else "Already linked. Use the existing row to change its status.",
            )
        else:
            if action not in {"draft", "reviewed", "retired"}:
                return HttpResponseBadRequest("Unknown link action.")
            pk = request.POST.get("link", "")
            if not pk.isdecimal() or len(pk) > 18:
                raise Http404
            link = get_object_or_404(links, pk=pk)
            if action == "reviewed" and not link.available:
                return HttpResponseBadRequest(
                    "Publish or restore the material before review."
                )
            link.status = action
            link.reviewed_by = request.user if action == "reviewed" else None
            link.reviewed_at = timezone.now() if action == "reviewed" else None
            link.save(update_fields=["status", "reviewed_by", "reviewed_at"])
            messages.success(
                request, f"Link marked {link.get_status_display().lower()}."
            )
        return redirect(
            reverse("curriculum_coverage") + "?period=" + selected.key + "#coverage"
        )

    rows = {key: {"title": title, "links": []} for key, title in units.items()}
    for link in links:
        rows[link.unit]["links"].append(link)
    for row in rows.values():
        live = [
            link.status
            for link in row["links"]
            if link.status != "retired" and link.available
        ]
        row["state"] = (
            "Reviewed"
            if "reviewed" in live
            else "Draft"
            if any(l.status != "retired" for l in row["links"])
            else "Missing"
        )
    return render(
        request,
        "learning/coverage.html",
        {
            "periods": PERIOD_CHOICES,
            "selected": selected,
            "rows": rows,
            "materials": materials,
        },
    )


# Geometry labels are public. Unreviewed explanations stay server-side for faculty.
STRUCTURES = tuple(
    (s.name, s.node_name, s.ontology_id) for s in UTERUS_STUDY.structures
)
DRAFT_NOTES = UTERUS_STUDY.faculty_notes


@require_http_methods(["GET", "HEAD"])
def organ_study(request, slug="uterus"):
    study = get_organ_study(slug)
    if study is None:
        raise Http404
    faculty = is_faculty_user(request.user)
    eligible_studies = get_eligible_organ_studies()
    notes = study.faculty_notes if faculty else {}
    return render(
        request,
        "learning/organ_study.html",
        {
            "study": study,
            "structures": [(s.name, s.node_name, s.ontology_id) for s in study.structures],
            "notes": notes,
            "viewer_config": study.to_viewer_config(),
            "eligible_studies": eligible_studies if len(eligible_studies) > 1 else [],
        },
    )
