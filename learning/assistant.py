"""Grounded RAG assistant, summarizer, question generator, and learning recommendations."""

import json
import math
import re
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

from django.conf import settings
from django.db.models import Q
from django.urls import reverse

from .atlas import TOPICS
from .models import CourseResource, Lesson, Simulation, SimulationAttempt

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does",
    "for", "from", "how", "in", "into", "is", "it", "its", "of", "on", "or",
    "that", "the", "their", "them", "these", "this", "to", "was", "what",
    "when", "where", "which", "who", "why", "will", "with", "you", "your",
    "about", "explain", "describe", "tell", "me", "please",
}

PATIENT_ADVICE_RE = re.compile(
    r"\b("
    r"my (?:chest|heart|head|pain|symptoms?|doctor|prescription|medication|blood pressure|ecg)"
    r"|i (?:have|feel|am having|am experiencing) (?:pain|chest|dizzy|shortness of breath|fever)"
    r"|diagnose me|should i take|what dose|dosage for me|treat my"
    r")\b",
    re.IGNORECASE,
)


def _tokenize(text):
    return [
        w
        for w in re.findall(r"[a-z0-9]{2,}", (text or "").lower())
        if w not in STOPWORDS
    ]


def _split_sentences(text):
    cleaned = re.sub(r"\s+", " ", (text or "")).strip()
    if not cleaned:
        return []
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [p.strip() for p in parts if len(p.strip()) >= 20]


def _read_resource_file_text(resource):
    if not resource.file:
        return ""
    name = (resource.file.name or "").lower()
    if not (name.endswith(".txt") or name.endswith(".md") or name.endswith(".csv")):
        return ""
    try:
        path = Path(resource.file.path)
        if path.is_file() and path.stat().st_size <= 256_000:
            return path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ""
    return ""


def _accessible_filter(user):
    allowed = Q(course__lessons__public_sample=True)
    if user and user.is_authenticated:
        allowed |= Q(course__students=user) | Q(course__instructor=user)
    return allowed


def build_rag_corpus(user, course_id=None):
    """Collect passage chunks strictly from approved resources accessible to the user."""
    passages = []

    lesson_filter = Q(public_sample=True)
    if user and user.is_authenticated:
        lesson_filter |= Q(course__students=user) | Q(course__instructor=user)
    lessons_qs = (
        Lesson.objects.select_related("course")
        .filter(lesson_filter, published=True)
        .distinct()
    )
    if course_id:
        lessons_qs = lessons_qs.filter(course_id=course_id)

    for l in lessons_qs:
        url = reverse("lesson", args=[l.pk])
        chunks = [p.strip() for p in (l.body or "").split("\n\n") if p.strip()]
        if not chunks and l.body:
            chunks = [l.body.strip()]
        for idx, chunk in enumerate(chunks):
            passages.append(
                {
                    "id": f"lesson:{l.pk}:{idx}",
                    "title": l.title,
                    "kind": f"Lesson · {l.course.title}",
                    "url": url,
                    "text": chunk,
                    "atlas_topic": l.atlas_topic,
                }
            )
        for q in l.questions.all():
            if q.explanation:
                passages.append(
                    {
                        "id": f"question:{q.pk}",
                        "title": f"{l.title} — {q.objective}",
                        "kind": f"Quiz objective · {l.course.title}",
                        "url": url,
                        "text": f"{q.prompt} {q.explanation}",
                        "atlas_topic": l.atlas_topic,
                    }
                )

    res_filter = Q(lesson__public_sample=True) | Q(course__open_enrolment=True)
    if user and user.is_authenticated:
        res_filter |= Q(course__students=user) | Q(course__instructor=user)
    res_qs = (
        CourseResource.objects.select_related("course", "lesson")
        .filter(res_filter, approved_for_ai=True)
        .distinct()
    )
    if course_id:
        res_qs = res_qs.filter(course_id=course_id)

    for r in res_qs:
        body = "\n\n".join(
            part
            for part in [r.summary, r.content, _read_resource_file_text(r)]
            if part and part.strip()
        )
        if not body:
            continue
        url = (
            reverse("lesson", args=[r.lesson_id])
            if r.lesson_id
            else (
                f"{reverse('atlas')}?model={r.atlas_topic}"
                if r.atlas_topic
                else reverse("library")
            )
        )
        for idx, chunk in enumerate(
            [p.strip() for p in body.split("\n\n") if p.strip()][:8]
        ):
            passages.append(
                {
                    "id": f"resource:{r.pk}:{idx}",
                    "title": r.title,
                    "kind": f"{r.get_resource_type_display()} · {r.course.title}",
                    "url": url,
                    "text": chunk,
                    "atlas_topic": r.atlas_topic,
                }
            )

    sim_filter = Q(public_sample=True)
    if user and user.is_authenticated:
        sim_filter |= Q(course__students=user) | Q(course__instructor=user)
    sims_qs = Simulation.objects.select_related("course").filter(
        sim_filter, published=True
    ).distinct()
    if course_id:
        sims_qs = sims_qs.filter(course_id=course_id)
    for sim in sims_qs:
        text = " ".join(
            part for part in [sim.overview, sim.learning_objectives] if part
        ).strip()
        if text:
            passages.append(
                {
                    "id": f"sim:{sim.pk}",
                    "title": sim.title,
                    "kind": f"Simulation · {sim.get_discipline_display()}",
                    "url": reverse("simulation_detail", args=[sim.pk]),
                    "text": text,
                    "atlas_topic": sim.atlas_topic,
                }
            )

    if not course_id:
        for key, t in TOPICS.items():
            passages.append(
                {
                    "id": f"atlas:{key}",
                    "title": f"{t['title']} ({t['system']} system)",
                    "kind": "3D Atlas Guide",
                    "url": f"{reverse('atlas')}?model={key}",
                    "text": f"Location: {t['location']}. {t['overview']} Study tip: {t['tip']}",
                    "atlas_topic": key,
                }
            )
    return passages


def retrieve_passages(user, query, course_id=None, top_k=4):
    """Rank approved passages using BM25 + title/phrase matching."""
    q_tokens = _tokenize(query)
    if not q_tokens:
        return []
    passages = build_rag_corpus(user, course_id=course_id)
    if not passages:
        return []

    doc_tokens = []
    df = Counter()
    for p in passages:
        toks = _tokenize(f"{p['title']} {p['text']}")
        doc_tokens.append(toks)
        for t in set(toks):
            df[t] += 1

    n_docs = len(passages)
    avg_len = sum(len(t) for t in doc_tokens) / max(1, n_docs)
    k1, b = 1.5, 0.75
    q_lower = query.lower().strip()

    scored = []
    for p, toks in zip(passages, doc_tokens):
        tf = Counter(toks)
        dl = len(toks) or 1
        score = 0.0
        matched = 0
        for qt in set(q_tokens):
            if qt not in tf:
                continue
            matched += 1
            idf = math.log(1.0 + (n_docs - df[qt] + 0.5) / (df[qt] + 0.5))
            denom = tf[qt] + k1 * (1 - b + b * dl / avg_len)
            score += idf * (tf[qt] * (k1 + 1) / denom)
        if not matched:
            continue
        title_tokens = set(_tokenize(p["title"]))
        title_hits = len(set(q_tokens) & title_tokens)
        score += title_hits * 1.4
        if len(q_lower) >= 5 and q_lower in p["text"].lower():
            score += 2.0
        scored.append({**p, "score": round(score, 2)})

    scored.sort(key=lambda item: item["score"], reverse=True)
    # Deduplicate by title+url while keeping highest scoring chunk
    deduped = []
    seen = set()
    for item in scored:
        key = (item["url"], item["title"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(item)
        if len(deduped) >= top_k:
            break
    return deduped


def _call_ollama(question, passages):
    base = getattr(settings, "OLLAMA_BASE_URL", "")
    if not base:
        return None
    context = "\n\n".join(
        f"[{i+1}] {p['title']} ({p['kind']}): {p['text']}"
        for i, p in enumerate(passages)
    )
    prompt = (
        "You are MEDVED's medical education study assistant. Answer strictly from the "
        "approved course passages below. Cite source numbers like [1], [2]. Decline "
        "patient-specific medical advice.\n\n"
        f"Sources:\n{context}\n\nStudent question: {question}\nAnswer:"
    )
    payload = json.dumps(
        {
            "model": getattr(settings, "OLLAMA_MODEL", "llama3.2"),
            "prompt": prompt,
            "stream": False,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base.rstrip('/')}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = (data.get("response") or "").strip()
            return text or None
    except (urllib.error.URLError, TimeoutError, ValueError):
        return None


def answer_query(user, question, course_id=None):
    """Return dict(answer, citations, engine, sufficient)."""
    q = (question or "").strip()
    if PATIENT_ADVICE_RE.search(q):
        return {
            "answer": (
                "MEDVED's study assistant is for educational coursework only and cannot provide "
                "personal diagnosis, treatment, or medication advice. Please consult a qualified "
                "healthcare professional for personal health questions, or ask about an anatomical "
                "structure, physiological concept, or course topic."
            ),
            "citations": [],
            "engine": "safety-guard",
            "sufficient": False,
        }

    passages = retrieve_passages(user, q, course_id=course_id, top_k=3)
    if not passages or passages[0]["score"] < 1.2:
        return {
            "answer": (
                "I could not find enough approved course material or 3D atlas guides matching "
                "that question. Review your enrolled lessons in the Study library or ask your "
                "course instructor for clarification."
            ),
            "citations": [],
            "engine": "rag-local",
            "sufficient": False,
        }

    citations = [
        {
            "title": p["title"],
            "kind": p["kind"],
            "url": p["url"],
            "snippet": p["text"][:220] + ("…" if len(p["text"]) > 220 else ""),
            "score": p["score"],
        }
        for p in passages
    ]

    ollama_answer = _call_ollama(q, passages)
    if ollama_answer:
        return {
            "answer": ollama_answer,
            "citations": citations,
            "engine": f"ollama:{settings.OLLAMA_MODEL}",
            "sufficient": True,
        }

    # Deterministic grounded synthesis from top retrieved passages
    lines = [f"Based on your approved MEDVED resources for “{q}”:"]
    for idx, p in enumerate(passages, start=1):
        sents = _split_sentences(p["text"])
        excerpt = " ".join(sents[:2]) if sents else p["text"][:260]
        lines.append(f"[{idx}] {p['title']} ({p['kind']}): {excerpt}")
    if passages[0].get("atlas_topic") and passages[0]["atlas_topic"] in TOPICS:
        topic_key = passages[0]["atlas_topic"]
        lines.append(
            f"Study tip ({TOPICS[topic_key]['title']}): {TOPICS[topic_key]['tip']}"
        )
    return {
        "answer": "\n\n".join(lines),
        "citations": citations,
        "engine": "rag-local",
        "sufficient": True,
    }


def summarize_text(title, body, atlas_topic=""):
    """Extract highest-salience key sentences for concise study review."""
    sentences = _split_sentences(body)
    if not sentences:
        return {
            "title": title,
            "bullets": [body.strip()] if body and body.strip() else ["No text available."],
            "tip": TOPICS[atlas_topic]["tip"] if atlas_topic in TOPICS else "",
        }
    word_freq = Counter(_tokenize(body))
    scored = []
    for idx, sent in enumerate(sentences):
        toks = _tokenize(sent)
        if not toks:
            continue
        score = sum(word_freq[t] for t in toks) / (len(toks) + 2)
        if idx == 0:
            score *= 1.25
        scored.append((score, idx, sent))
    scored.sort(key=lambda item: item[0], reverse=True)
    top = sorted(scored[:4], key=lambda item: item[1])
    bullets = [item[2] for item in top] or sentences[:3]
    return {
        "title": title,
        "bullets": bullets,
        "tip": TOPICS[atlas_topic]["tip"] if atlas_topic in TOPICS else "",
    }


def generate_practice_questions(title, body, atlas_topic="", count=3):
    """Generate grounded draft 3-option MCQs & structured prompts from approved text."""
    sentences = _split_sentences(body)
    candidate_terms = [
        t["title"] for k, t in TOPICS.items() if k != atlas_topic
    ]
    anatomical_nouns = [
        "Left ventricle", "Right atrium", "Pulmonary trunk", "Aortic arch",
        "Mandible", "Frontal bone", "Occipital bone", "Cerebellum",
        "Trachea", "Sagittal plane", "Frontal plane", "Transverse plane",
        "Metacarpal", "Distal phalanx", "Sternum", "Femur",
    ]
    distractor_pool = anatomical_nouns + candidate_terms

    drafts = []
    # Pattern 1: "X is/are Y" or "X <verb> Y" fact extraction
    for sent in sentences:
        if len(drafts) >= count:
            break
        match = re.match(
            r"^(?:The\s+|A\s+|An\s+)?([A-Z]?[a-z][a-z\s\-]{2,34}?)\s+(?:is|are|carries|pumps|receives|separates|divides|protects|filters|connects|produces)\s+(.{15,110}?)[.!?]$",
            sent,
        )
        if match:
            subject = match.group(1).strip()
            predicate = match.group(2).strip()
            distractors = [
                d
                for d in distractor_pool
                if d.lower() != subject.lower() and subject.lower() not in d.lower()
            ][:2]
            if len(distractors) == 2:
                opts = [subject[:1].upper() + subject[1:], distractors[0], distractors[1]]
                rotate = len(drafts) % 3
                ordered = opts[rotate:] + opts[:rotate]
                correct_letter = "ABC"[ordered.index(opts[0])]
                drafts.append(
                    {
                        "question_type": "mcq",
                        "objective": f"Recall role of {subject.lower()}",
                        "prompt": f"Which structure {sent.split(subject, 1)[1].strip().rstrip('.')}?",
                        "option_a": ordered[0],
                        "option_b": ordered[1],
                        "option_c": ordered[2],
                        "correct": correct_letter,
                        "expected_keywords": subject.lower(),
                        "model_answer": sent,
                        "explanation": f"From {title}: {sent}",
                    }
                )
                continue

        # Fallback: structured short-answer competency question grounded in sentence
        keywords = list(dict.fromkeys(_tokenize(sent)))[:4]
        if len(keywords) >= 2:
            drafts.append(
                {
                    "question_type": "structured",
                    "objective": f"Explain {title}: {' / '.join(keywords[:2])}",
                    "prompt": f"In your own words, explain the key concept from {title} regarding {', '.join(keywords[:2])}.",
                    "option_a": "",
                    "option_b": "",
                    "option_c": "",
                    "correct": "",
                    "expected_keywords": ", ".join(keywords[:4]),
                    "model_answer": sent,
                    "explanation": f"Grounded in {title}: {sent}",
                }
            )
    return drafts


def student_recommendations(user):
    """Build real DB-driven study recommendations for the student."""
    if not user or not user.is_authenticated:
        return []
    recs = []
    seen_titles = set()

    # 1. Missed objectives on latest attempt per lesson
    latest_by_lesson = {}
    for att in user.attempts.select_related("lesson"):
        latest_by_lesson.setdefault(att.lesson_id, att)
    for att in latest_by_lesson.values():
        missed = [a for a in att.answers if not a.get("passed")]
        if missed:
            title = f"Review {att.lesson.title}: {missed[0]['objective']}"
            if title not in seen_titles:
                seen_titles.add(title)
                recs.append(
                    {
                        "title": title,
                        "reason": f"Missed on your latest quiz ({att.score}/{len(att.answers)}).",
                        "url": reverse("lesson", args=[att.lesson_id]),
                        "action": "Open lesson",
                        "atlas_topic": att.lesson.atlas_topic,
                    }
                )

    # 2. Incomplete simulation or low simulation score
    for sa in user.simulation_attempts.select_related("simulation")[:5]:
        if sa.completed and sa.max_score and sa.score < sa.max_score:
            title = f"Replay simulation: {sa.simulation.title}"
            if title not in seen_titles:
                seen_titles.add(title)
                recs.append(
                    {
                        "title": title,
                        "reason": f"Scored {sa.score}/{sa.max_score} on clinical decision path.",
                        "url": reverse("simulation_detail", args=[sa.simulation_id]),
                        "action": "Replay scenario",
                        "atlas_topic": sa.simulation.atlas_topic,
                    }
                )

    # 3. Missed 3D practice models
    for run in user.practice_runs.order_by("-pk")[:3]:
        for ans in run.answers:
            if not ans.get("passed") and ans.get("key") in TOPICS:
                key = ans["key"]
                title = f"Inspect {TOPICS[key]['title']} in 3D"
                if title not in seen_titles:
                    seen_titles.add(title)
                    recs.append(
                        {
                            "title": title,
                            "reason": f"Missed during 3D practice (selected {ans.get('selected')}).",
                            "url": f"{reverse('atlas')}?model={key}",
                            "action": "Open 3D model",
                            "atlas_topic": key,
                        }
                    )

    return recs[:6]
