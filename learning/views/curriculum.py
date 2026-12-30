from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponseBadRequest, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from ..curriculum import PERIOD_CHOICES, PERIODS
from ..models import CurriculumLink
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
STRUCTURES = (
    ("Body", "VH_F_body_of_uterus", "UBERON:0009853"),
    ("Fundus", "VH_F_fundus_of_uterus", "FMA:17561"),
    ("Cervix", "VH_F_cervix", "UBERON:0000002"),
)
DRAFT_NOTES = {
    "Body": (
        "The body is the main portion below the fundus. Its cavity is lined by endometrium, where implantation can occur. The lower segment narrows towards the cervix.",
        "Isolate the body. Restore the other regions and follow its lower outline towards the cervix.",
        "Which lining is associated with implantation?",
        "The endometrium lines the uterine cavity. The outer surface model does not show its microscopic layers.",
    ),
    "Fundus": (
        "The fundus is the rounded region above the openings of the uterine tubes. Its muscular wall participates in uterine contractions.",
        "Rotate the highlighted cap into profile. Compare its curve with the broad body beneath it.",
        "Which landmark separates the fundus from the rest of the body?",
        "The level at which the uterine tubes enter the uterus marks the lower limit of the fundus.",
    ),
    "Cervix": (
        "The cervix is the narrow lower region below the uterine body. Its canal connects the uterine cavity and vagina. Cervical mucus helps form a protective barrier.",
        "Isolate the cervix and rotate it. Return to the whole organ and follow the narrowing from the body.",
        "Which end of the cervical canal faces the uterine cavity?",
        "The internal os faces the uterine cavity. The external os opens towards the vagina.",
    ),
}


@require_http_methods(["GET", "HEAD"])
def organ_study(request):
    faculty = is_faculty_user(request.user)
    return render(
        request,
        "learning/organ_study.html",
        {
            "structures": STRUCTURES,
            "notes": DRAFT_NOTES if faculty else {},
        },
    )
