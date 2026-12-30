"""KUHS study map. Subject summaries follow the linked editions.
Activity choices are MEDVED suggestions, independent of enrolment or credits.
"""

from dataclasses import dataclass

from .atlas import TOPICS


@dataclass(frozen=True)
class Stage:
    name: str
    title: str
    subjects: dict[str, str]
    activity: str
    topics: tuple[str, ...] = ()
    simulations: tuple[str, ...] = ()
    planes: bool = False


@dataclass(frozen=True)
class Programme:
    name: str
    scheme: str
    source: str
    pages: str
    stages: tuple[Stage, ...]


@dataclass(frozen=True)
class Unit:
    name: str
    hours: int
    task: str
    models: tuple[str, ...]
    reference: str = ""


# ANAT 105, KUHS B.Sc. Nursing, syllabus pp. 18–21. Tasks are original study prompts.
ANATOMY = (
    Unit(
        "Orientation and body organisation",
        8,
        "Switch between front and side views. Sketch a sagittal plane, then compare it with the planes lesson.",
        ("body", "spine", "ribs"),
    ),
    Unit(
        "Respiratory anatomy",
        6,
        "Follow the trachea to its first split. Compare the angles of the two main bronchi. This view omits outer lung tissue.",
        ("lungs", "FMA7394", "FMA7395", "FMA7396"),
    ),
    Unit(
        "Digestive organs",
        6,
        "Compare the curves of the stomach. Identify the two accessory organs shown here and describe their roles.",
        ("stomach", "liver", "pancreas"),
    ),
    Unit(
        "Circulation and lymphatics",
        6,
        "Find the left ventricle and follow its outflow into the aorta. Discuss how the spleen differs from a pump.",
        ("heart", "FMA7101", "aorta", "spleen"),
    ),
    Unit(
        "Endocrine glands",
        4,
        "Compare the isolated pituitary with the endocrine layer. Which part of the pancreas also plays a hormonal role?",
        ("endocrine", "FMA13889", "pancreas"),
    ),
    Unit(
        "Special senses",
        4,
        "Isolate the lens and describe where it sits within the eye. Use a separate diagram for the ear.",
        ("eye", "sensory"),
    ),
    Unit(
        "Bones, joints and muscles",
        10,
        "Match the head of the femur to its socket. Compare the axial skeleton with the bones of the hand, then explore the muscle layer.",
        ("femur", "pelvis", "hand", "skull", "spine", "ribs", "muscular"),
    ),
    Unit(
        "Urinary anatomy",
        5,
        "Compare the height of each kidney. Locate the bladder in the urinary layer and trace the connecting structures.",
        ("kidneys", "urinary", "FMA15900"),
    ),
    Unit(
        "Reproductive anatomy",
        5,
        "Identify the structures in the male reference. The bony pelvis gives orientation only. Open the separate uterus view to compare its three highlighted regions.",
        ("reproductive", "pelvis"),
        "https://humanatlas.io/3d-reference-library",
    ),
    Unit(
        "Nervous system",
        6,
        "Find the cerebellum from behind. Isolate the brainstem, then review its position in the nervous system.",
        ("brain", "FMA79876", "nervous"),
    ),
)

NURSING = Programme(
    "B.Sc. Nursing",
    "2021 scheme · 006",
    "https://kuhs.ac.in/pdf/nursing/2021%20Syllabus%20BSc%20Nursing.pdf",
    "8–13, 18–21",
    (
        Stage(
            "Semester 1",
            "Foundations of nursing",
            {
                "engl101": "English for communication",
                "anat105": "Applied Anatomy · ANAT 105",
                "phys110": "Applied Physiology · PHYS 110",
                "soci115": "Sociology",
                "psyc120": "Psychology",
                "nf1": "Nursing foundations I and first aid",
            },
            "Start with anatomical planes. Work through the ten anatomy units below and use the models to check each landmark.",
            tuple(TOPICS),
            planes=True,
        ),
        Stage(
            "Semester 2",
            "Assessment and nutrition",
            {
                "bioc135": "Biochemistry",
                "nutr140": "Nutrition and dietetics",
                "nf2": "Nursing foundations II and health assessment",
                "hnit145": "Nursing informatics",
            },
            "Before the assessment lab, identify airway landmarks and compare the roles of the digestive organs.",
            ("lungs", "ribs", "stomach", "liver", "pancreas"),
        ),
        Stage(
            "Semester 3",
            "Adult health I",
            {
                "micr201": "Microbiology and infection prevention",
                "phar1": "Pharmacology I",
                "path1": "Pathology I",
                "ahn1": "Adult nursing I, pathophysiology and basic life support",
            },
            "Trace the pulmonary and systemic routes, then discuss the reasoning in a fictional cardiopulmonary case.",
            ("heart", "aorta", "lungs"),
            ("heart", "lungs"),
        ),
        Stage(
            "Semester 4",
            "Adult health II",
            {
                "phar2": "Pharmacology II and prescribing principles",
                "path2": "Pathology II and genetics",
                "ahn2": "Adult nursing II, ageing and palliative care",
                "prof230": "Professional ethics and values",
            },
            "Review neurological and sensory landmarks. Ask a tutor to connect them to a fictional older adult case.",
            ("brain", "eye", "nervous"),
        ),
        Stage(
            "Semester 5",
            "Child, mental and community health",
            {
                "chn1": "Child nursing I and newborn care",
                "mhn1": "Mental health I",
                "comh1": "Community health I and epidemiology",
                "educ315": "Teaching in nursing",
                "forn320": "Forensic nursing and Indian law",
            },
            "Design a short community teaching activity. Faculty materials are needed for paediatrics, mental health and law. The adult atlas cannot demonstrate newborn anatomy.",
        ),
        Stage(
            "Semester 6",
            "Leadership and midwifery",
            {
                "chn2": "Child nursing II",
                "mhn2": "Mental health II",
                "nmle330": "Nursing leadership and management",
                "midw1": "Midwifery and obstetric nursing I",
            },
            "Use the bony pelvis only to practise orientation. Obstetric anatomy and birth skills require dedicated teaching resources and supervised practice.",
            ("pelvis",),
        ),
        Stage(
            "Semester 7",
            "Community practice and research",
            {
                "comh2": "Community health II",
                "nrst405": "Research methods and statistics",
                "midw2": "Midwifery and obstetric nursing II",
            },
            "Write a research question and choose a summary measure for a fictional community dataset. A faculty-reviewed dataset and maternity cases are still needed.",
        ),
        Stage(
            "Semester 8",
            "Clinical internship",
            {
                "inte415": "Community placement · 4 weeks",
                "inte420": "Adult care · 6 weeks",
                "inte425": "Child care · 4 weeks",
                "inte430": "Mental health · 4 weeks",
                "inte435": "Midwifery and obstetrics · 4 weeks",
            },
            "Use a case for pre-placement revision and discuss it with your supervisor. The 22-week placement requires institutional supervision and sign-off.",
            (),
            ("heart", "lungs"),
        ),
    ),
)

MBBS = Programme(
    "MBBS",
    "2023 regulations · 001",
    "https://kuhs.ac.in/pdf/medicine/MBBS-Course-Regulations_2023-Applicable%20for%20all%20students%20admitted%20to%20MBBS%20course%20from%20the%20admission%20year%202019..pdf",
    "5–6",
    (
        Stage(
            "Phase I",
            "Basic medical sciences",
            {
                "anatomy": "Anatomy and physiology",
                "biochemistry": "Biochemistry",
                "community": "Community introduction and family adoption",
                "foundation": "Foundation, clinical exposure and communication",
            },
            "Practise orientation with the planes lesson, then use the atlas for regional identification.",
            tuple(TOPICS),
            planes=True,
        ),
        Stage(
            "Phase II",
            "Mechanisms of disease",
            {
                "pathology": "Pathology",
                "microbiology": "Microbiology",
                "pharmacology": "Pharmacology",
                "forensic": "Forensics and community medicine",
                "clinical": "Clinical introductions and postings",
            },
            "Trace blood flow and airways in the normal reference before comparing a faculty-selected pathology example.",
            ("heart", "lungs", "liver", "kidneys"),
        ),
        Stage(
            "Phase III · Part I",
            "Community and clinical practice",
            {
                "community": "Community medicine",
                "forensic": "Forensics and toxicology",
                "medicine": "Medicine, surgery and paediatrics",
                "obstetrics": "Obstetrics and gynaecology",
                "electives": "Electives and family visits",
            },
            "Use the chest pain scenario to practise explaining a decision in a case discussion.",
            ("heart", "lungs"),
            ("heart",),
        ),
        Stage(
            "Phase III · Part II",
            "Clinical specialties",
            {
                "medicine": "Medicine and allied specialties",
                "surgery": "Surgery and orthopaedics",
                "ent": "ENT and ophthalmology",
                "family": "Child and maternal health",
                "imaging": "Imaging and anaesthesia",
            },
            "Review regional landmarks before discussing the available surgical or medical scenarios.",
            ("hand", "eye", "heart", "lungs"),
            ("heart", "hand", "lungs"),
        ),
        Stage(
            "Internship",
            "Rotating medical internship",
            {"rotations": "Supervised clinical rotations"},
            "Use fictional scenarios for revision. Record placements and required sign-offs through your institution.",
            (),
            ("heart", "hand", "lungs"),
        ),
    ),
)

BPT = Programme(
    "BPT",
    "2024–25 scheme · 011",
    "https://kuhs.ac.in/images/Syllabus/AHS/bpt%201%201.pdf",
    "99–102 and section 4.2",
    (
        Stage(
            "Year 1",
            "Movement foundations",
            {
                "anatomy": "Anatomy and physiology",
                "movement": "Biomechanics and kinesiology",
                "behaviour": "Psychology and sociology",
            },
            "Locate major skeletal landmarks and sketch the axes of movement at the hip.",
            ("femur", "pelvis", "spine", "hand", "muscular"),
            planes=True,
        ),
        Stage(
            "Year 2",
            "Therapeutic methods",
            {
                "electrotherapy": "Electrotherapy",
                "exercise": "Exercise therapy",
                "disease": "Pharmacology, microbiology and pathology",
                "observation": "Clinical observation",
            },
            "Identify the bones and muscle groups involved in a movement assigned by your tutor.",
            ("muscular", "femur", "hand"),
        ),
        Stage(
            "Year 3",
            "Cardiorespiratory rehabilitation",
            {
                "medicine": "General medicine and surgery",
                "cardio": "Cardiorespiratory care and physiotherapy",
                "community": "Community medicine",
                "practice": "Supervised practice",
            },
            "Identify the thoracic cage and airways before reviewing a fictional respiratory assessment.",
            ("ribs", "heart", "lungs"),
        ),
        Stage(
            "Year 4",
            "Neurology and orthopaedics",
            {
                "neurology": "Neurorehabilitation",
                "sports": "Orthopaedics and sports",
                "community": "Community physiotherapy and project",
            },
            "Compare neural and skeletal landmarks, then discuss a hand injury case if available.",
            ("brain", "spine", "hand", "femur"),
            ("hand",),
        ),
        Stage(
            "Internship",
            "Rotating physiotherapy internship",
            {"placements": "Six months of supervised placements"},
            "Prepare a revision list for your next rotation. Clinical competency must be assessed by supervisors.",
        ),
    ),
)

MLT = Programme(
    "B.Sc. MLT",
    "2024–25 scheme · 012",
    "https://kuhs.ac.in/images/Syllabus/AHS/BSc%20MLT%20Syllabus%2024-25%20academic%20yr%20onwards%201%201.pdf",
    "4–5",
    (
        Stage(
            "Year 1",
            "Laboratory foundations",
            {
                "anatomy": "Anatomy and physiology",
                "biochem1": "Biochemistry I",
                "micro": "Microbiology and immunology",
                "blood": "Laboratory basics and haematology I",
            },
            "Relate organ location to function before your physiology practical.",
            ("heart", "lungs", "liver", "kidneys", "spleen"),
            planes=True,
        ),
        Stage(
            "Year 2",
            "Clinical pathology",
            {
                "biochem2": "Biochemistry II",
                "micro": "Microbiology",
                "parasites": "Parasitology and entomology",
                "pathology": "Haematology II and clinical pathology",
            },
            "Review renal anatomy, then interpret a fictional sample worksheet supplied by faculty.",
            ("kidneys", "urinary"),
        ),
        Stage(
            "Year 3",
            "Transfusion and cytology",
            {
                "biochem3": "Biochemistry III",
                "bacteriology": "Bacteriology",
                "cytology": "Cytology and transfusion",
                "research": "Computing, research and lab management",
            },
            "Use a faculty-provided slide set to compare cell types. A microscopy collection is still needed.",
        ),
        Stage(
            "Year 4",
            "Tissue science and research",
            {
                "biochem4": "Biochemistry IV",
                "virology": "Virology, mycology and applied microbiology",
                "tissues": "Histotechnology and cytogenetics",
                "project": "Project and external training",
            },
            "Draft a project question for review with your supervisor. Use dedicated laboratory materials for practical work.",
        ),
    ),
)

PROGRAMMES = {"nursing": NURSING, "mbbs": MBBS, "bpt": BPT, "mlt": MLT}


# Persist edition and syllabus ordinal, never a translated title or database PK.
# Each edition is immutable. A later scheme gets a separate entry and URL slug.
EDITIONS = {"nursing": "2021", "mbbs": "2023", "bpt": "2024", "mlt": "2024"}


def period_key(slug, number):
    return f"{slug}-{EDITIONS[slug]}-p{number:02}"


@dataclass(frozen=True)
class Period:
    slug: str
    number: int

    @property
    def key(self):
        return period_key(self.slug, self.number)

    @property
    def stage(self):
        return PROGRAMMES[self.slug].stages[self.number - 1]

    @property
    def label(self):
        programme = PROGRAMMES[self.slug]
        return f"{programme.name} · {EDITIONS[self.slug]} · {self.stage.name}"

    @property
    def units(self):
        # Other subjects currently support subject-level links only.
        result = {}
        for code, name in self.stage.subjects.items():
            if code == "anat105":
                for i, unit in enumerate(ANATOMY, 1):
                    result[f"{self.key}-{code}-u{i:02}"] = (
                        f"ANAT 105 · {i:02} · {unit.name}"
                    )
            else:
                result[f"{self.key}-{code}"] = name
        return result


PERIODS = {
    period_key(slug, n): Period(slug, n)
    for slug, programme in PROGRAMMES.items()
    for n in range(1, len(programme.stages) + 1)
}
PERIOD_CHOICES = [(key, p.label) for key, p in PERIODS.items()]
AIRWAY_UNIT = "nursing-2021-p01-anat105-u02"
AIRWAY_SAMPLE = "kuhs-airway-v1"
