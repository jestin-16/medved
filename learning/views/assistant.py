"""Grounded RAG AI assistant, summarizer, and practice question generator views."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from ..assistant import (
    answer_query,
    generate_practice_questions,
    student_recommendations,
    summarize_text,
)
from ..models import Lesson, Question, TutorMessage, TutorSession
from ..roles import is_admin_user, is_faculty_user
from ..services.access import (
    accessible_lessons_qs,
    accessible_resources_qs,
    faculty_lesson_or_404,
)


@require_http_methods(["GET", "POST"])
def assistant_view(request):
    accessible_lessons = list(
        accessible_lessons_qs(request.user).order_by("course__title", "title")
    )
    accessible_resources = list(
        accessible_resources_qs(request.user).filter(approved_for_ai=True)[:30]
    )
    teachable_lessons = (
        list(
            Lesson.objects.filter(course__instructor=request.user).order_by("title")
            if not is_admin_user(request.user)
            else Lesson.objects.all().order_by("title")
        )
        if is_faculty_user(request.user)
        else []
    )

    session = None
    messages_list = []
    guest_reply = None
    summary_result = None
    generated_questions = None
    selected_source_label = ""

    if request.user.is_authenticated:
        session_id = request.GET.get("session") or request.POST.get("session_id")
        if session_id:
            session = TutorSession.objects.filter(
                pk=session_id, user=request.user
            ).first()
        if session is None:
            session = TutorSession.objects.filter(user=request.user).first()
        if session is None:
            session = TutorSession.objects.create(
                user=request.user, title="Anatomy & Course Study"
            )

    if request.method == "POST":
        action = request.POST.get("action", "ask")
        if action == "ask":
            prompt = request.POST.get("prompt", "").strip()
            course_id = request.POST.get("course_id") or None
            if prompt:
                result = answer_query(request.user, prompt, course_id=course_id)
                if request.user.is_authenticated and session is not None:
                    TutorMessage.objects.create(
                        session=session,
                        role=TutorMessage.ROLE_USER,
                        content=prompt,
                    )
                    TutorMessage.objects.create(
                        session=session,
                        role=TutorMessage.ROLE_ASSISTANT,
                        content=result["answer"],
                        citations=result["citations"],
                        engine=result["engine"],
                    )
                    session.save(update_fields=["updated"])
                    return redirect(f"{reverse('assistant')}?session={session.pk}")
                else:
                    guest_reply = {"prompt": prompt, **result}
        elif action in {"summarize", "generate_questions"}:
            source_ref = request.POST.get("source_ref", "")
            title = ""
            body = ""
            atlas_topic = ""
            if source_ref.startswith("lesson:"):
                lid = source_ref.split(":", 1)[1]
                l = get_object_or_404(accessible_lessons_qs(request.user), pk=lid)
                title, body, atlas_topic = l.title, l.body, l.atlas_topic
            elif source_ref.startswith("resource:"):
                rid = source_ref.split(":", 1)[1]
                r = get_object_or_404(
                    accessible_resources_qs(request.user).filter(approved_for_ai=True),
                    pk=rid,
                )
                title = r.title
                body = "\n\n".join(p for p in [r.summary, r.content] if p)
                atlas_topic = r.atlas_topic

            selected_source_label = title
            if body:
                if action == "summarize":
                    summary_result = summarize_text(title, body, atlas_topic)
                else:
                    generated_questions = generate_practice_questions(
                        title, body, atlas_topic, count=3
                    )
        elif action == "new_session" and request.user.is_authenticated:
            session = TutorSession.objects.create(
                user=request.user, title="New study chat"
            )
            return redirect(f"{reverse('assistant')}?session={session.pk}")

    if session is not None:
        messages_list = list(session.messages.all())

    enrolled_courses = (
        list(request.user.courses.all()) if request.user.is_authenticated else []
    )
    return render(
        request,
        "learning/assistant.html",
        {
            "session": session,
            "sessions": request.user.tutor_sessions.all()[:8]
            if request.user.is_authenticated
            else [],
            "chat_messages": messages_list,
            "guest_reply": guest_reply,
            "accessible_lessons": accessible_lessons,
            "accessible_resources": accessible_resources,
            "teachable_lessons": teachable_lessons,
            "enrolled_courses": enrolled_courses,
            "summary_result": summary_result,
            "generated_questions": generated_questions,
            "selected_source_label": selected_source_label,
            "recommendations": student_recommendations(request.user),
        },
    )


@login_required
@require_POST
def assistant_save_question(request):
    if not is_faculty_user(request.user):
        return HttpResponseForbidden("Approved faculty access required.")
    lesson_id = request.POST.get("lesson_id")
    lesson = faculty_lesson_or_404(request.user, lesson_id)
    qtype = request.POST.get("question_type", Question.TYPE_MCQ)
    if qtype not in {Question.TYPE_MCQ, Question.TYPE_STRUCTURED}:
        qtype = Question.TYPE_MCQ
    Question.objects.create(
        lesson=lesson,
        question_type=qtype,
        objective=request.POST.get("objective", "")[:120],
        prompt=request.POST.get("prompt", ""),
        option_a=request.POST.get("option_a", "")[:200],
        option_b=request.POST.get("option_b", "")[:200],
        option_c=request.POST.get("option_c", "")[:200],
        correct=request.POST.get("correct", "")[:1],
        expected_keywords=request.POST.get("expected_keywords", ""),
        model_answer=request.POST.get("model_answer", ""),
        explanation=request.POST.get("explanation", ""),
    )
    messages.success(request, f"Saved generated question to '{lesson.title}'.")
    return redirect("faculty_lesson_questions", pk=lesson.pk)
