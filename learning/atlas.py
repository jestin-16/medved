"""Study views and reading links. Keys match the offline geometry packer."""

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

BASE = "https://openstax.org/books/anatomy-and-physiology-2e/pages/"
DIGESTION = "23-6-accessory-organs-in-digestion-the-liver-pancreas-and-gallbladder"


def topic(title, system, location, overview, tip, source):
    return {
        "title": title,
        "system": system,
        "location": location,
        "overview": overview,
        "tip": tip,
        "source": BASE + source,
    }


TOPICS = {
    "heart": topic(
        "Heart",
        "Cardiovascular",
        "Thorax",
        "The heart is a muscular pump with four chambers. Its right side sends blood to the lungs, while its left side supplies the rest of the body.",
        "Find the arch of the aorta. Rotate the heart to see it curve behind the pulmonary trunk.",
        "19-1-heart-anatomy",
    ),
    "brain": topic(
        "Brain",
        "Nervous",
        "Head",
        "The brain integrates sensory input and coordinates movement, thought and memory. This view shows selected regions of the cerebrum, cerebellum and brainstem.",
        "Turn to the back to find the cerebellum beneath the cerebral hemispheres.",
        "13-2-the-central-nervous-system",
    ),
    "skull": topic(
        "Skull",
        "Skeletal",
        "Head",
        "The skull protects the brain and forms the framework of the face. Its movable lower jaw is called the mandible.",
        "Look at the skull from below to find the opening where the brainstem meets the spinal cord.",
        "7-2-the-skull",
    ),
    "lungs": topic(
        "Pulmonary tree",
        "Respiratory",
        "Thorax",
        "Air passes down the trachea into the main bronchi. This view shows branching airways and pulmonary vessels without the outer lung tissue.",
        "Trace the windpipe down to the point where it branches. Compare the angles of the two main bronchi.",
        "22-2-the-lungs",
    ),
    "kidneys": topic(
        "Kidneys",
        "Urinary",
        "Abdomen",
        "The kidneys filter blood, regulate water and electrolyte balance, and produce urine. They lie behind the abdominal lining on either side of the spine.",
        "Compare their heights from the front. The right kidney sits a little lower in this model.",
        "25-3-gross-anatomy-of-the-kidney",
    ),
    "stomach": topic(
        "Stomach",
        "Digestive",
        "Abdomen",
        "The stomach temporarily stores food and mixes it with acid and digestive enzymes before passing it into the small intestine.",
        "Compare the long outer curve with the shorter inner curve.",
        "23-4-the-stomach",
    ),
    "ribs": topic(
        "Rib cage",
        "Skeletal",
        "Thorax",
        "Ribs, the sternum and the thoracic vertebrae form the thoracic cage. The ribs and cartilage in this view help protect the heart and lungs.",
        "Find the lowest ribs and check whether they reach the sternum.",
        "7-4-the-thoracic-cage",
    ),
    "eye": topic(
        "Left eye",
        "Sensory",
        "Head",
        "The cornea and lens focus light onto the retina, where specialised cells convert it into signals for the nervous system.",
        "Open Parts to isolate the lens and compare its shape with the globe.",
        "14-1-sensory-perception",
    ),
    "spine": topic(
        "Vertebral column",
        "Skeletal",
        "Back",
        "The vertebral column supports the trunk and protects the spinal cord. Discs between vertebral bodies allow movement and distribute loads.",
        "Switch to a side view to compare the curves in the neck, thorax and lower back.",
        "7-3-the-vertebral-column",
    ),
    "pelvis": topic(
        "Bony pelvis",
        "Skeletal",
        "Pelvis",
        "The paired hip bones connect to the sacrum, transferring weight from the trunk to the lower limbs. This view shows those three bones.",
        "Rotate to the side to locate the socket for the head of the femur.",
        "8-3-the-pelvic-girdle-and-pelvis",
    ),
    "hand": topic(
        "Left hand",
        "Skeletal",
        "Upper limb",
        "Five metacarpals form the palm. The fingers have three phalanges each, while the thumb has two. This view excludes the wrist bones.",
        "Count the thumb bones beyond the metacarpal and compare with the index finger.",
        "8-2-bones-of-the-upper-limb",
    ),
    "pancreas": topic(
        "Pancreas",
        "Digestive",
        "Abdomen",
        "The pancreas produces digestive enzymes and releases hormones that help regulate blood glucose.",
        "Trace the broad head of the pancreas toward its narrower tail.",
        DIGESTION,
    ),
    "spleen": topic(
        "Spleen",
        "Lymphatic",
        "Abdomen",
        "The spleen filters blood and supports the immune response. It lies in the upper left abdomen near the stomach.",
        "Rotate the model to compare its smooth convex surface with its inward-facing surface.",
        "21-1-anatomy-of-the-lymphatic-and-immune-systems",
    ),
    "femur": topic(
        "Left femur",
        "Skeletal",
        "Lower limb",
        "The thigh bone connects the hip and knee. Its rounded head fits into the hip socket and its lower end forms part of the knee joint.",
        "Find the rounded head and compare it with the paired condyles at the other end.",
        "8-4-bones-of-the-lower-limb",
    ),
    "aorta": topic(
        "Aorta",
        "Cardiovascular",
        "Thorax and abdomen",
        "The aorta carries blood from the left ventricle into the systemic circulation. It rises, arches and descends through the chest and abdomen.",
        "View from the side to follow the arch into the descending aorta.",
        "20-5-circulatory-pathways",
    ),
    "liver": topic(
        "Liver segments",
        "Digestive",
        "Abdomen",
        "The liver processes nutrients and produces bile. This model highlights internal segments, vessels and ducts rather than the outer surface.",
        "Use Parts to compare a tributary with the larger vessels around it.",
        DIGESTION,
    ),
}


@lru_cache(maxsize=1)
def _atlas_data():
    return json.loads(
        (Path(__file__).parent / "static/learning/models/atlas.json").read_text()
    )


def preview_data(keys):
    """Send only geometry offsets for the featured studies, without the search index."""
    data = _atlas_data()
    studies = {key: data["studies"][key] for key in keys}
    parts = {i: data["parts"][i] for group in studies.values() for i in group}
    return {"studies": studies, "parts": parts}


@lru_cache(maxsize=1)
def atlas_counts():
    parts = _atlas_data()["parts"]
    by_system = Counter(part[1] for part in parts.values())
    return {
        "meshes": f"{len(parts):,}",
        "meshes_raw": len(parts),
        "systems": len(by_system),
        "by_system": by_system,
    }


@lru_cache(maxsize=1)
def model_keys():
    data = _atlas_data()
    return (
        {"body"}
        | set(TOPICS)
        | data["parts"].keys()
        | data["concepts"].keys()
        | {p[1] for p in data["parts"].values()}
    )


def resolve_bookmark(key):
    """Return display metadata for a saved model, system, part, or concept key."""
    if key in TOPICS:
        t = TOPICS[key]
        return {
            "key": key,
            "title": t["title"],
            "subtitle": f"{t['system']} system",
            "thumb": f"learning/thumbs/{key}.webp",
        }
    if key == "body":
        return {
            "key": "body",
            "title": "Full body",
            "subtitle": "Combined systems",
            "thumb": None,
        }
    data = _atlas_data()
    if key in data["parts"]:
        name, system = data["parts"][key][0], data["parts"][key][1]
        return {
            "key": key,
            "title": name[:1].upper() + name[1:],
            "subtitle": f"{system.capitalize()} · {key}",
            "thumb": None,
        }
    if key in data["concepts"]:
        name = data["concepts"][key]["name"]
        return {
            "key": key,
            "title": name[:1].upper() + name[1:],
            "subtitle": f"Concept · {key}",
            "thumb": None,
        }
    return {
        "key": key,
        "title": f"{key.capitalize()} system",
        "subtitle": "Body system",
        "thumb": None,
    }
