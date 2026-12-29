"""Seed multi-discipline courses, structured questions, resources, and simulations."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from learning.models import (
    Course,
    CourseResource,
    Lesson,
    Question,
    Simulation,
    SimulationChoice,
    SimulationStep,
)

User = get_user_model()


class Command(BaseCommand):
    help = "Create sample resources, nursing/allied health competency lesson, and 3 simulations."

    @transaction.atomic
    def handle(self, **options):
        author, _ = User.objects.get_or_create(
            username="sample-author", defaults={"is_active": False}
        )

        # 1. Attach approved study resources to existing 3D anatomy foundations lessons/topics
        foundations = Course.objects.filter(title="3D anatomy foundations").first()
        if foundations:
            foundations.discipline = "foundations"
            foundations.subject = "Human Anatomy"
            foundations.save(update_fields=["discipline", "subject"])

            heart_lesson = foundations.lessons.filter(atlas_topic="heart").first()
            CourseResource.objects.get_or_create(
                course=foundations,
                title="Cardiac Chambers & Great Vessels Quick Guide",
                defaults={
                    "lesson": heart_lesson,
                    "atlas_topic": "heart",
                    "resource_type": CourseResource.KIND_NOTE,
                    "summary": "Summary of blood flow from the venae cavae through the right heart, pulmonary trunk, left heart, and aorta.",
                    "content": (
                        "Deoxygenated systemic venous blood enters the right atrium via the superior and inferior venae cavae. "
                        "It passes through the tricuspid valve into the right ventricle, which pumps blood into the pulmonary trunk toward the lungs. "
                        "Oxygenated blood returns via four pulmonary veins to the left atrium, crosses the mitral (bicuspid) valve into the left ventricle, "
                        "and is ejected into the ascending aorta and aortic arch to supply the systemic circulation."
                    ),
                    "approved_for_ai": True,
                },
            )

            skull_lesson = foundations.lessons.filter(atlas_topic="skull").first()
            CourseResource.objects.get_or_create(
                course=foundations,
                title="Cranial Landmarks & Foramen Magnum Study Note",
                defaults={
                    "lesson": skull_lesson,
                    "atlas_topic": "skull",
                    "resource_type": CourseResource.KIND_NOTE,
                    "summary": "Key osteological landmarks of the cranium and mandible.",
                    "content": (
                        "The frontal bone forms the forehead and superior orbital margins. Paired parietal bones form the superior and lateral cranium. "
                        "The occipital bone forms the posterior base of the skull and houses the foramen magnum, through which the brainstem continues as the spinal cord. "
                        "The mandible is the only freely movable bone of the facial skeleton."
                    ),
                    "approved_for_ai": True,
                },
            )

        # 2. Create a Nursing & Allied Health Clinical Foundations course with structured questions
        clinical_course, _ = Course.objects.get_or_create(
            title="Cardiopulmonary Nursing & Assessment",
            defaults={
                "instructor": author,
                "discipline": "nursing",
                "subject": "Cardiopulmonary Care",
                "open_enrolment": True,
            },
        )

        if not clinical_course.lessons.exists():
            airway_lesson = Lesson.objects.create(
                course=clinical_course,
                title="Airway Anatomy & Thoracic Assessment",
                atlas_topic="lungs",
                published=True,
                body=(
                    "Air travels through the upper airway into the trachea, which bifurcates at the carina into the left and right main bronchi. "
                    "The right main bronchus is wider, shorter, and more vertical than the left main bronchus, making aspirated foreign bodies more likely to enter the right lung.\n\n"
                    "During nursing respiratory assessment, inspect thoracic cage symmetry, respiratory rate, effort, and oxygen saturation before auscultating anterior and posterior lung fields."
                ),
            )
            Question.objects.create(
                lesson=airway_lesson,
                question_type=Question.TYPE_MCQ,
                objective="Compare mainstem bronchial anatomy",
                prompt="Which main bronchus is wider, shorter, and more vertical?",
                option_a="Left main bronchus",
                option_b="Right main bronchus",
                option_c="Segmental bronchus",
                correct="B",
                explanation="Because the right main bronchus is wider, shorter, and more vertical, aspirated material enters it more readily.",
            )
            Question.objects.create(
                lesson=airway_lesson,
                question_type=Question.TYPE_STRUCTURED,
                objective="Explain bedside respiratory assessment steps",
                prompt="Describe the core bedside observations a nurse checks before auscultating the lungs.",
                expected_keywords="symmetry, respiratory rate, effort, oxygen saturation",
                model_answer="Inspect chest symmetry, count respiratory rate, assess work of breathing or effort, and check oxygen saturation before auscultation.",
                explanation="Visual inspection and oxygenation check establish baseline distress before auscultation.",
            )
            CourseResource.objects.create(
                course=clinical_course,
                lesson=airway_lesson,
                atlas_topic="lungs",
                title="Tracheobronchial Tree Clinical Checklist",
                resource_type=CourseResource.KIND_PROCEDURE,
                summary="Procedural reference linking carina anatomy to airway clearance and auscultation zones.",
                content=(
                    "The trachea divides at the carina (level of the sternal angle). "
                    "Assess symmetry of chest expansion, respiratory rate, work of breathing, and SpO2 before suctioning or positioning."
                ),
                approved_for_ai=True,
            )

        # 3. Seed 3 branching Virtual Simulations (Medicine, Nursing, Allied Health)
        host_course = foundations or clinical_course
        if not Simulation.objects.filter(title="Acute Chest Pain & Cardiac Triage").exists():
            sim1 = Simulation.objects.create(
                course=host_course,
                title="Acute Chest Pain & Cardiac Triage",
                discipline="medicine",
                mode=Simulation.MODE_CASE,
                atlas_topic="heart",
                published=True,
                public_sample=True,
                overview="Evaluate a fictional 58-year-old learner case presenting with central chest tightness and choose priority anatomical & clinical steps.",
                patient_context="Fictional educational case: 58-year-old presenting to an urgent clinic with 25 minutes of substernal pressure radiating to the left arm.",
                learning_objectives="Prioritize airway/circulation triage.\nCorrelate left ventricular coronary supply with ischemic presentation.",
            )
            s1_end_good = SimulationStep.objects.create(
                simulation=sim1,
                step_order=3,
                title="Stabilization & Escalation Complete",
                prompt="Early 12-lead ECG and targeted vascular assessment identified anterior left ventricular ischemia promptly for urgent cardiology handoff.",
                is_terminal=True,
            )
            s1_end_alt = SimulationStep.objects.create(
                simulation=sim1,
                step_order=4,
                title="Delayed Assessment Outcome",
                prompt="Deferring ECG and vitals delayed recognition of acute coronary ischemia. Review cardiac vascular supply in the 3D Heart model.",
                is_terminal=True,
            )
            s1_step2 = SimulationStep.objects.create(
                simulation=sim1,
                step_order=2,
                title="Correlating Anatomy & Diagnostics",
                prompt="Vital signs show mild tachycardia and diaphoresis. Which anatomical vessel most commonly supplies the anterior left ventricular wall?",
                clinical_vitals={"HR": "104 bpm", "BP": "108/68 mmHg", "SpO2": "95%"},
            )
            s1_step1 = SimulationStep.objects.create(
                simulation=sim1,
                step_order=1,
                title="Initial Triage Decision",
                prompt="The patient appears anxious and clutching the sternum. What is your immediate first clinical action?",
                clinical_vitals={"HR": "106 bpm", "BP": "110/70 mmHg", "RR": "22 /min"},
            )
            SimulationChoice.objects.create(
                step=s1_step1,
                label="Obtain baseline vital signs, oxygen saturation, and a rapid 12-lead ECG",
                next_step=s1_step2,
                is_optimal=True,
                points=2,
                feedback="Correct priority: rapid ECG and haemodynamic assessment guide time-critical cardiac management.",
            )
            SimulationChoice.objects.create(
                step=s1_step1,
                label="Send the patient for routine outpatient chest imaging before checking vitals",
                next_step=s1_end_alt,
                is_optimal=False,
                points=0,
                feedback="Sending an unstable chest-pain case away without vitals or an ECG risks missing acute ischemia.",
            )
            SimulationChoice.objects.create(
                step=s1_step2,
                label="Left anterior descending branch of the left coronary artery",
                next_step=s1_end_good,
                is_optimal=True,
                points=2,
                feedback="Accurate: the left coronary artery divides to supply the anterior left ventricle and interventricular septum.",
            )
            SimulationChoice.objects.create(
                step=s1_step2,
                label="Superior vena cava",
                next_step=s1_end_alt,
                is_optimal=False,
                points=1,
                feedback="The superior vena cava returns venous blood to the right atrium rather than supplying the myocardium.",
            )

        if not Simulation.objects.filter(title="Airway Positioning & Tracheal Suctioning").exists():
            sim2 = Simulation.objects.create(
                course=clinical_course,
                title="Airway Positioning & Tracheal Suctioning",
                discipline="nursing",
                mode=Simulation.MODE_PROCEDURE,
                atlas_topic="lungs",
                published=True,
                public_sample=True,
                overview="Practise step-by-step nursing airway clearance safety and oxygenation checks.",
                patient_context="Fictional educational case: post-operative adult with audible secretions and dropping pulse oximetry.",
                learning_objectives="Perform pre-oxygenation and baseline checks.\nLimit suction duration to avoid hypoxia.",
            )
            s2_end = SimulationStep.objects.create(
                simulation=sim2,
                step_order=3,
                title="Procedure Debrief",
                prompt="You verified oxygenation, maintained sterile technique, and monitored recovery saturations safely.",
                is_terminal=True,
            )
            s2_step2 = SimulationStep.objects.create(
                simulation=sim2,
                step_order=2,
                title="Suction Pass Technique",
                prompt="The catheter is inserted cleanly. How should suction be applied while withdrawing?",
                clinical_vitals={"SpO2": "96%", "HR": "92 bpm"},
            )
            s2_step1 = SimulationStep.objects.create(
                simulation=sim2,
                step_order=1,
                title="Pre-Procedure Preparation",
                prompt="SpO2 has dropped to 89% with coarse crackles. What should you perform before inserting the suction catheter?",
                clinical_vitals={"SpO2": "89%", "RR": "24 /min", "HR": "98 bpm"},
            )
            SimulationChoice.objects.create(
                step=s2_step1,
                label="Assess baseline vitals, explain the procedure, and pre-oxygenate",
                next_step=s2_step2,
                is_optimal=True,
                points=2,
                feedback="Pre-oxygenation reduces suction-induced hypoxemia.",
            )
            SimulationChoice.objects.create(
                step=s2_step1,
                label="Apply continuous suction immediately on insertion without oxygen check",
                next_step=s2_step2,
                is_optimal=False,
                points=0,
                feedback="Suctioning on insertion without pre-oxygenation increases mucosal trauma and hypoxia risk.",
            )
            SimulationChoice.objects.create(
                step=s2_step2,
                label="Apply intermittent suction only while withdrawing for at most 10–15 seconds",
                next_step=s2_end,
                is_optimal=True,
                points=2,
                feedback="Limiting withdrawal suction to 10–15 seconds protects airway oxygenation.",
            )
            SimulationChoice.objects.create(
                step=s2_step2,
                label="Maintain continuous suction for 45 seconds to clear all secretions at once",
                next_step=s2_end,
                is_optimal=False,
                points=0,
                feedback="Prolonged suctioning causes severe hypoxia and vagal stimulation.",
            )

        if not Simulation.objects.filter(title="Distal Upper Limb & Hand Trauma Practical").exists():
            sim3 = Simulation.objects.create(
                course=host_course,
                title="Distal Upper Limb & Hand Trauma Practical",
                discipline="allied_health",
                mode=Simulation.MODE_PRACTICAL,
                atlas_topic="hand",
                published=True,
                public_sample=False,
                overview="Allied health virtual practical assessing metacarpal alignment, neurovascular status, and splint positioning.",
                patient_context="Fictional educational case: athlete following a fall onto an outstretched hand with ulnar-border palm tenderness.",
                learning_objectives="Identify fifth metacarpal landmarks.\nVerify distal perfusion and sensation before and after splinting.",
            )
            s3_end = SimulationStep.objects.create(
                simulation=sim3,
                step_order=2,
                title="Practical Check Complete",
                prompt="You documented distal neurovascular status and correlated the injured fifth metacarpal in the 3D Left hand model.",
                is_terminal=True,
            )
            s3_step1 = SimulationStep.objects.create(
                simulation=sim3,
                step_order=1,
                title="Initial Practical Examination",
                prompt="Swelling is noted over the medial (ulnar) side of the palm. Which bone corresponds to this digit ray, and what must be checked before immobilisation?",
                clinical_vitals={"Capillary refill": "< 2 sec", "Pain": "6/10"},
            )
            SimulationChoice.objects.create(
                step=s3_step1,
                label="Fifth metacarpal; document distal sensation, motor function, and capillary refill",
                next_step=s3_end,
                is_optimal=True,
                points=2,
                feedback="Correct: always record neurovascular status before and after splinting.",
            )
            SimulationChoice.objects.create(
                step=s3_step1,
                label="First metacarpal; splint tightly before checking circulation",
                next_step=s3_end,
                is_optimal=False,
                points=0,
                feedback="The first metacarpal supports the thumb (lateral side), and circulation checks are mandatory prior to splinting.",
            )

        self.stdout.write("Curriculum resources, structured questions, and simulations ready.")
