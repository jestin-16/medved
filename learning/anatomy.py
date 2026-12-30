"""Original guided practice for the ten ANAT 105 units, pending faculty review."""

from dataclasses import dataclass

from .atlas import BASE
from .curriculum import AIRWAY_SAMPLE, ANATOMY


@dataclass(frozen=True)
class Study:
    number: int
    title: str
    image: str
    reading: str
    body: str
    steps: tuple[str, ...]
    questions: tuple[tuple[str, str, tuple[str, str, str], str, str], ...]

    @property
    def key(self):
        return (
            AIRWAY_SAMPLE if self.number == 2 else f"kuhs-anat105-{self.number:02}-v1"
        )

    @property
    def unit(self):
        return ANATOMY[self.number - 1]

    @property
    def unit_key(self):
        return f"nursing-2021-p01-anat105-u{self.number:02}"

    @property
    def source(self):
        return (
            self.reading if self.reading.startswith("https://") else BASE + self.reading
        )


AIRWAY_QUESTIONS = (
    (
        "Trace air through the conducting zone",
        "Which structure leads directly into the two main bronchi?",
        ("Trachea", "Left main bronchus", "Oesophagus"),
        "A",
        "The trachea is the common passage just before the airway divides into right and left main bronchi.",
    ),
    (
        "Locate the carina",
        "Where would you look for the carina?",
        (
            "At the top of the larynx",
            "At the first division of the trachea",
            "Inside an alveolus",
        ),
        "B",
        "The carina is the ridge at the tracheal division. Find the first fork before following smaller branches.",
    ),
    (
        "Compare the main bronchi",
        "Which path usually continues more directly downwards from the adult trachea?",
        ("Left main bronchus", "Both at the same angle", "Right main bronchus"),
        "C",
        "The right main bronchus usually runs more vertically. Judge the angle from the trachea in a front view.",
    ),
)


STUDIES = (
    Study(
        1,
        "Read the body in three planes",
        "spine",
        "1-6-anatomical-terminology",
        "Imagine a person standing upright, facing you with palms forward. Use the person’s own right and left, even when you rotate the model. The sternum is anterior to the heart and the spine lies posterior to it.\n\nA sagittal plane separates left from right. A frontal plane separates front from back. A transverse plane separates upper from lower portions. A viewing direction tells you where you stand, while a plane describes an imagined cut.",
        (
            "Open the full body from the front. Point to the person’s right shoulder on your left.",
            "Switch to a side view. Find the spine and trace an imaginary frontal plane between the spine and the sternum.",
            "Imagine a horizontal slice through the rib cage. Name the plane and the two portions it separates.",
        ),
        (
            (
                "Orient right and left",
                "In a front view, where is the person’s right hand on your screen?",
                ("On your right", "On your left", "Always at the centre"),
                "B",
                "Facing another person reverses screen sides. The person’s own right remains their right.",
            ),
            (
                "Identify a frontal plane",
                "Which cut separates the front of the body from the back?",
                ("Frontal", "Sagittal", "Transverse"),
                "A",
                "A frontal or coronal plane separates anterior and posterior portions.",
            ),
            (
                "Distinguish a transverse plane",
                "A horizontal section passes through the chest. What lies on opposite sides of the section?",
                ("Front and back", "Left and right", "Upper and lower portions"),
                "C",
                "A transverse section separates superior and inferior portions.",
            ),
        ),
    ),
    Study(
        2,
        "Follow the airway to its first fork",
        "lungs",
        "https://www.ncbi.nlm.nih.gov/books/NBK556044/",
        "Start below the larynx. The trachea carries air through the neck into the chest. Its lower end divides into the right and left main bronchi. The ridge inside that fork is the carina.\n\nEach main bronchus leads to one lung. In adults the right branch usually runs more vertically and is shorter and wider than the left. Compare both with the centre line of the trachea. In a front view the person’s right is on your left.",
        (
            "Follow the central tube down to the first fork in the pulmonary tree.",
            "Inspect the trachea in isolation and identify its lower end.",
            "Compare the right and left main bronchi in the whole tree. This view omits outer lung tissue.",
        ),
        AIRWAY_QUESTIONS,
    ),
    Study(
        3,
        "Trace a meal beyond the stomach",
        "stomach",
        "23-chapter-review",
        "Follow a mouthful of food through the oesophagus into the stomach. The stomach mixes it with gastric secretions. The pylorus controls the passage of the mixture into the duodenum, the first part of the small intestine.\n\nThe liver produces bile, which helps disperse fats. The pancreas delivers digestive enzymes through ducts to the small intestine. Food travels through the gut, while these accessory organs send their secretions into it.",
        (
            "Rotate the stomach and compare its long convex border with the shorter concave border.",
            "Follow the narrowing outlet towards the pylorus. Say where food travels next.",
            "Switch between the liver and pancreas. Name the secretion each contributes to digestion.",
        ),
        (
            (
                "Follow the stomach outlet",
                "Where does the stomach empty through the pylorus?",
                ("Duodenum", "Oesophagus", "Colon"),
                "A",
                "The duodenum receives the stomach contents at the beginning of the small intestine.",
            ),
            (
                "Identify a source of bile",
                "Which organ produces bile?",
                ("Stomach", "Pancreas", "Liver"),
                "C",
                "The liver makes bile. The gallbladder stores and concentrates it.",
            ),
            (
                "Differentiate digestive roles",
                "What does the pancreas send through its ducts to help digestion?",
                ("Bile", "Digestive enzymes", "Partly digested food"),
                "B",
                "Pancreatic enzymes help break down nutrients in the small intestine.",
            ),
        ),
    ),
    Study(
        4,
        "Follow blood out of the heart",
        "heart",
        "19-1-heart-anatomy",
        "Trace the two routes out of the heart. The right ventricle sends blood through the pulmonary trunk towards the lungs. The left ventricle sends blood into the aorta for distribution around the body. Arteries carry blood away from the heart.\n\nThe lymphatic system returns excess tissue fluid to the circulation. Lymph nodes filter lymph. The spleen is a lymphatic organ that filters blood and helps remove ageing red blood cells.",
        (
            "Locate the left ventricle in the heart view. Rotate to find the origins of the great vessels.",
            "Open the aorta and trace its arch into the descending portion.",
            "Inspect the spleen. Explain how its filtering role differs from that of a lymph node.",
        ),
        (
            (
                "Identify systemic outflow",
                "Which chamber ejects blood into the aorta?",
                ("Right atrium", "Right ventricle", "Left ventricle"),
                "C",
                "The left ventricle supplies the systemic circulation through the aorta.",
            ),
            (
                "Trace pulmonary outflow",
                "Which vessel receives blood directly from the right ventricle?",
                ("Pulmonary trunk", "Aorta", "Pulmonary vein"),
                "A",
                "The pulmonary trunk carries blood towards the pulmonary arteries and lungs.",
            ),
            (
                "Distinguish blood and lymph filtration",
                "Which lymphatic organ filters blood?",
                ("Lymph node", "Spleen", "Thymus"),
                "B",
                "The spleen filters circulating blood. Lymph nodes filter lymph.",
            ),
        ),
    ),
    Study(
        5,
        "Compare glands and their secretions",
        "pancreas",
        "17-9-the-endocrine-pancreas",
        "Endocrine cells release hormones into the surrounding fluid, from which hormones reach the blood. The pituitary gland lies at the base of the brain, below the hypothalamus. Its location is easier to understand in relation to the brain than in isolation.\n\nThe pancreas performs two jobs. Its endocrine islets release hormones including insulin, which helps lower blood glucose. Its exocrine cells send digestive secretions into ducts. Individual islets are microscopic.",
        (
            "Use the gland layer to compare locations. Its structures are a selection.",
            "Isolate the pituitary gland and describe where it would sit relative to the brain.",
            "Trace the pancreas from head to tail. Explain why the islets cannot be identified on this surface.",
        ),
        (
            (
                "Locate the pituitary",
                "Where is the pituitary gland situated?",
                ("In the pelvis", "Below the hypothalamus", "Within the pancreas"),
                "B",
                "The gland lies at the base of the brain beneath the hypothalamus.",
            ),
            (
                "Recognise endocrine tissue",
                "Which pancreatic structures release insulin?",
                ("Islets", "Digestive ducts", "Blood vessels"),
                "A",
                "Beta cells in the pancreatic islets secrete insulin.",
            ),
            (
                "Distinguish secretion routes",
                "Which route describes an exocrine pancreatic secretion?",
                (
                    "Directly into a ventricle",
                    "Into the bloodstream as insulin",
                    "Through a duct to the small intestine",
                ),
                "C",
                "Digestive secretions flow through ducts. Hormones reach the bloodstream.",
            ),
        ),
    ),
    Study(
        6,
        "Follow light through the eye",
        "eye",
        "14-1-sensory-perception",
        "Light enters the transparent cornea and passes through the pupil, an opening in the iris. The cornea bends incoming light. The lens behind the iris adjusts focus so an image falls on the retina.\n\nThe retina contains photoreceptors that respond to light. Retinal circuits convert these signals into activity carried by the optic nerve towards the brain. Distinguish the structures that focus light from those that detect it.",
        (
            "Rotate the eye to find the rounded front surface and the back of the globe.",
            "Choose Parts and isolate the lens. Compare its position with the iris in the whole eye.",
            "Trace an imaginary ray from the cornea to the retina. Name the path by which signals leave the eye.",
        ),
        (
            (
                "Identify the pupil",
                "Which opening allows light through the iris?",
                ("Pupil", "Optic nerve", "Retina"),
                "A",
                "The pupil is the central opening in the iris.",
            ),
            (
                "Relate lens and iris",
                "Which structure adjusts focus behind the iris?",
                ("Cornea", "Lens", "Sclera"),
                "B",
                "The lens changes shape to adjust focus at different distances.",
            ),
            (
                "Locate photoreceptors",
                "Where are the light-sensitive rods and cones?",
                ("Cornea", "Lens", "Retina"),
                "C",
                "The retina contains rods and cones. The optic nerve carries signals towards the brain.",
            ),
        ),
    ),
    Study(
        7,
        "Fit the femur into the hip socket",
        "femur",
        "9-6-anatomy-of-selected-synovial-joints",
        "The head of the femur forms the ball of the hip joint. It fits into the acetabulum, a socket on the lateral surface of the hip bone. The femoral neck joins the head to the shaft. The condyles at the opposite end participate in the knee.\n\nThe hip is a synovial ball-and-socket joint. Its shape permits movement in several directions. Muscles acting across the joint pull on bones to create movement. Moving the thigh away from the midline is abduction.",
        (
            "Find the rounded head of the femur. Compare it with the paired condyles at the knee end.",
            "Rotate the pelvis to a side view and locate the socket that accepts the head.",
            "Explore the muscular layer around the hip. Imagine the thigh moving out to the side.",
        ),
        (
            (
                "Name the hip socket",
                "Which socket receives the femoral head?",
                ("Glenoid cavity", "Acetabulum", "Vertebral canal"),
                "B",
                "The acetabulum is the cup on the lateral side of the hip bone.",
            ),
            (
                "Orient the femur",
                "Which part of the femur is closest to the hip joint?",
                ("Medial condyle", "Lateral condyle", "Head"),
                "C",
                "The head is proximal. The condyles are at the distal knee end.",
            ),
            (
                "Name a hip movement",
                "What is moving the thigh away from the midline called?",
                ("Abduction", "Adduction", "Flexion"),
                "A",
                "Abduction moves a limb away from the midline. Adduction brings it back towards the midline.",
            ),
        ),
    ),
    Study(
        8,
        "Trace urine from kidney to bladder",
        "kidneys",
        "25-2-gross-anatomy-of-urine-transport",
        "The kidneys sit on either side of the vertebral column in the posterior abdomen. Urine formed in each kidney collects in its renal pelvis and travels down a ureter to the urinary bladder. Waves of smooth muscle contraction help move it along.\n\nThe bladder is a muscular reservoir in the pelvis. During emptying, urine leaves through the urethra. Use the endpoints to distinguish the similar names ureter and urethra.",
        (
            "Compare the two kidneys from the front. Note their relative heights in this reference.",
            "Open the urinary system and trace a ureter from the kidney towards the bladder.",
            "Isolate the bladder. Explain which tubes bring urine in and which passage carries it out.",
        ),
        (
            (
                "Connect kidney to bladder",
                "Which tube carries urine from a kidney to the bladder?",
                ("Urethra", "Renal artery", "Ureter"),
                "C",
                "Each ureter connects one kidney to the urinary bladder.",
            ),
            (
                "Identify storage",
                "Which organ stores urine before emptying?",
                ("Bladder", "Kidney", "Ureter"),
                "A",
                "The bladder expands as urine accumulates.",
            ),
            (
                "Trace bladder outflow",
                "Which passage carries urine out of the bladder?",
                ("Renal pelvis", "Urethra", "Ureter"),
                "B",
                "The urethra carries urine from the bladder towards the exterior.",
            ),
        ),
    ),
    Study(
        9,
        "Identify three regions of the uterus",
        "pelvis",
        "27-2-anatomy-and-physiology-of-the-ovarian-reproductive-system",
        "Use the bony pelvis for orientation. In a separate uterine reference, the rounded upper portion above the entrances of the uterine tubes is the fundus. The broad central region is the body. The narrow lower region is the cervix.\n\nThe cervical canal connects the uterine cavity to the vagina. The internal opening faces the uterine cavity. The external opening faces the vagina. The isolated model shows regional shapes without the adjacent organs.",
        (
            "Locate the pelvic opening in the bone view. This view shows bones only.",
            "Open the separate uterus study. Select the fundus, then the body, to compare their borders.",
            "Isolate the cervix. Restore the entire organ and identify the direction of the uterine cavity.",
        ),
        (
            (
                "Identify the fundus",
                "Which region forms the rounded top of the uterus?",
                ("Fundus", "Cervix", "Cervical canal"),
                "A",
                "The fundus lies above the entrances of the uterine tubes.",
            ),
            (
                "Orient the uterine body",
                "Which broad region lies between the fundus and the lower segment?",
                ("Cervix", "Vagina", "Body"),
                "C",
                "The body forms the main central region of the uterus.",
            ),
            (
                "Trace the cervical canal",
                "Which opening of the cervical canal faces the uterine cavity?",
                ("External os", "Internal os", "Urethral opening"),
                "B",
                "The internal os faces the uterine cavity. The external os faces the vagina.",
            ),
        ),
    ),
    Study(
        10,
        "Locate the brainstem and cerebellum",
        "brain",
        "13-2-the-central-nervous-system",
        "The brain and spinal cord form the central nervous system. The cerebrum occupies much of the upper brain. The cerebellum lies below the rear of the cerebral hemispheres, behind the brainstem. It helps coordinate movement and balance.\n\nFollow the brainstem down through the midbrain, pons and medulla. The medulla continues into the spinal cord. The brainstem carries pathways between the brain and spinal cord and contains centres involved in breathing.",
        (
            "Turn the brain to a posterior view. Find the smaller cerebellum below the hemispheres.",
            "Isolate the brainstem and trace it down towards the medulla.",
            "Switch to the nervous system and follow the spinal cord. Identify where the brainstem meets it.",
        ),
        (
            (
                "Define the central nervous system",
                "Which two structures form the central nervous system?",
                (
                    "Brain and peripheral nerves",
                    "Brain and spinal cord",
                    "Spinal cord and skeletal muscles",
                ),
                "B",
                "The brain and spinal cord form the central nervous system.",
            ),
            (
                "Locate the cerebellum",
                "Which structure behind the brainstem helps coordinate movement?",
                ("Cerebellum", "Pituitary gland", "Spinal cord"),
                "A",
                "The cerebellum helps coordinate movement and balance.",
            ),
            (
                "Follow brainstem continuity",
                "Which portion of the brainstem continues into the spinal cord?",
                ("Pons", "Midbrain", "Medulla"),
                "C",
                "The medulla is the lowest part of the brainstem and continues into the spinal cord.",
            ),
        ),
    ),
)
BY_SAMPLE = {study.key: study for study in STUDIES}
