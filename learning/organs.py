"""Data-driven registry for standalone 3D organ study pages.

New candidate assets MUST opt into the AssetAttribution eligibility gate
(`requires_attribution_gate=True`). Only the pre-existing public Uterus v1.1
study leaves `requires_attribution_gate=False` so it does not require a new
database seed to remain accessible.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from django.templatetags.static import static

from .models import AssetAttribution


@dataclass(frozen=True)
class OrganStructure:
    name: str
    node_name: str
    ontology_id: str


@dataclass(frozen=True)
class OrganStudyConfig:
    slug: str
    title: str
    page_title: str
    kicker: str
    lead: str
    back_label: str
    back_url_name: str
    model_static_path: str
    structures: tuple[OrganStructure, ...]
    guide_heading: str = "Choose a region"
    guide_prompt: str = ""
    controls_hint: str = (
        "Drag or use the arrow keys to rotate. Scroll, pinch or use + and − to zoom. "
        "The colours highlight study regions."
    )
    back_anchor: str = ""
    crosswalk_static_path: str = ""
    expected_glb_sha256: str = ""
    auxiliary_meshes: tuple[str, ...] = ()
    rotation_deg: tuple[float, float, float] = (0.0, 0.0, 0.0)
    default_color: str = "#d5827f"
    selected_color: str = "#16a79e"
    canvas_aria_label: str = ""
    reading_url: str = ""
    reading_label: str = ""
    further_reading_url: str = ""
    further_reading_label: str = ""
    credit_citation_authors: str = ""
    credit_title: str = ""
    credit_doi_url: str = ""
    credit_publisher: str = ""
    credit_licence_name: str = ""
    credit_licence_url: str = ""
    credit_source_url: str = ""
    credit_source_label: str = ""
    credit_notes: str = ""
    faculty_notes: dict[str, tuple[str, str, str, str]] = field(default_factory=dict)
    requires_attribution_gate: bool = True

    def to_viewer_config(self) -> dict[str, Any]:
        return {
            "slug": self.slug,
            "title": self.title,
            "url": static(self.model_static_path),
            "rotationDeg": list(self.rotation_deg),
            "defaultColor": self.default_color,
            "selectedColor": self.selected_color,
            "auxiliaryMeshes": list(self.auxiliary_meshes),
            "structures": [
                {
                    "name": s.name,
                    "node": s.node_name,
                    "id": s.ontology_id,
                }
                for s in self.structures
            ],
        }


UTERUS_STUDY = OrganStudyConfig(
    slug="uterus",
    title="Uterus",
    page_title="Uterus · Applied Anatomy",
    kicker="ANAT 105 · Structure guide",
    lead=(
        "Explore three regions of an isolated reference organ. "
        "The surrounding pelvis and pregnancy are outside the scope of this model."
    ),
    back_label="← Applied Anatomy · Unit IX",
    back_url_name="kerala_map",
    back_anchor="#unit-9",
    model_static_path="learning/models/hra/VH_F_Uterus.glb",
    crosswalk_static_path="learning/models/hra/crosswalk.csv",
    expected_glb_sha256="a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95",
    structures=(
        OrganStructure("Body", "VH_F_body_of_uterus", "UBERON:0009853"),
        OrganStructure("Fundus", "VH_F_fundus_of_uterus", "FMA:17561"),
        OrganStructure("Cervix", "VH_F_cervix", "UBERON:0000002"),
    ),
    # This GLB has overlapping anterior/posterior shells. Render the regional
    # meshes plus the narrow intervening lower uterine segment instead.
    auxiliary_meshes=("VH_F_lower_uterine_segment",),
    rotation_deg=(-60.0, 0.0, 0.0),
    default_color="#d5827f",
    selected_color="#16a79e",
    canvas_aria_label=(
        "Uterus. Use arrow keys to rotate, plus or minus to zoom, I to isolate, and R to reset."
    ),
    guide_prompt=(
        "Compare the fundus, body and cervix. Isolate a region to see its shape, "
        "then restore the full view to see how it fits."
    ),
    reading_url="https://www.ncbi.nlm.nih.gov/books/NBK470297/",
    reading_label="Read about uterine anatomy ↗",
    further_reading_url="https://www.ncbi.nlm.nih.gov/books/NBK557575/",
    further_reading_label="Physiology of the uterus",
    credit_citation_authors="Kristen Browne and Heidi Schlehlein (2022)",
    credit_title="3D Reference Organ for Uterus v1.1",
    credit_doi_url="https://doi.org/10.48539/HBM228.JBNJ.299",
    credit_publisher="HuBMAP Human Reference Atlas",
    credit_licence_name="CC BY 4.0",
    credit_licence_url="https://creativecommons.org/licenses/by/4.0/",
    credit_source_url=(
        "https://github.com/hubmapconsortium/hra-kg/tree/"
        "7950003fff8a837f252551eb777055cfd8186e6d/digital-objects/ref-organ/"
        "uterus-female/v1.1/raw"
    ),
    credit_source_label="Source files at revision 7950003",
    credit_notes=(
        "MEDVED rotates, colours and filters the original geometry for study. "
        "Overlapping wall surfaces are hidden. One node lacks an ontology match "
        "and is excluded from selection."
    ),
    faculty_notes={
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
    },
    # Pre-existing public study: does not depend on a new DB seed row.
    requires_attribution_gate=False,
)

ORGAN_STUDIES: dict[str, OrganStudyConfig] = {
    UTERUS_STUDY.slug: UTERUS_STUDY,
}


def is_organ_study_eligible(study: OrganStudyConfig) -> bool:
    """Return True if a study is allowed to be served publicly.

    Legacy Uterus v1.1 keeps its pre-existing public status. Every new study
    must have matching AssetAttribution row(s) whose `is_publication_eligible`
    property is True (and none failing verification/review/consent checks).
    """
    if not study.requires_attribution_gate:
        return True
    if not study.model_static_path:
        return False
    records = list(
        AssetAttribution.objects.filter(
            storage_path=study.model_static_path,
            asset_type=AssetAttribution.TYPE_MODEL_3D,
        )
    )
    return bool(records) and all(record.is_publication_eligible for record in records)


def get_eligible_organ_studies(
    registry: dict[str, OrganStudyConfig] | None = None,
) -> list[OrganStudyConfig]:
    source = ORGAN_STUDIES if registry is None else registry
    return [study for study in source.values() if is_organ_study_eligible(study)]


def get_organ_study(
    slug: str,
    *,
    registry: dict[str, OrganStudyConfig] | None = None,
) -> OrganStudyConfig | None:
    source = ORGAN_STUDIES if registry is None else registry
    study = source.get(slug)
    if study is None or not is_organ_study_eligible(study):
        return None
    return study
