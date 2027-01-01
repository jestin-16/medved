"""Assessment validation, safe raster image inspection, hotspot sanitization, and grading."""

import math
import os
import re
import struct

from django.core.exceptions import ValidationError

from ..models import Question

MAX_QUESTION_IMAGE_BYTES = 5 * 1024 * 1024  # 5 MiB
ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MIN_IMAGE_DIM = 16
MAX_IMAGE_DIM = 4096


def _parse_png_size(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", data[16:24])
    return ("image/png", w, h)


def _parse_jpeg_size(data):
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    idx = 2
    while idx < len(data) - 9:
        if data[idx] != 0xFF:
            idx += 1
            continue
        while idx < len(data) and data[idx] == 0xFF:
            idx += 1
        if idx >= len(data):
            break
        marker = data[idx]
        idx += 1
        if marker in (0xD8, 0xD9):
            continue
        if idx + 2 > len(data):
            break
        seg_len = struct.unpack(">H", data[idx : idx + 2])[0]
        if seg_len < 2 or idx + seg_len > len(data):
            break
        if marker in (0xC0, 0xC1, 0xC2):
            if idx + 7 > len(data):
                return None
            h, w = struct.unpack(">HH", data[idx + 3 : idx + 7])
            return ("image/jpeg", w, h)
        idx += seg_len
    return None


def _parse_webp_size(data):
    if len(data) < 30 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None
    chunk = data[12:16]
    if chunk == b"VP8X" and len(data) >= 30:
        w = 1 + int.from_bytes(data[24:27], "little")
        h = 1 + int.from_bytes(data[27:30], "little")
        return ("image/webp", w, h)
    if chunk == b"VP8 " and len(data) >= 30:
        if data[23:26] != b"\x9d\x01\x2a":
            return None
        w, h = struct.unpack("<HH", data[26:30])
        return ("image/webp", w & 0x3FFF, h & 0x3FFF)
    if chunk == b"VP8L" and len(data) >= 25:
        bits = struct.unpack("<I", data[21:25])[0]
        w = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
        return ("image/webp", w, h)
    return None


def inspect_raster_image_bytes(data):
    for parser in (_parse_png_size, _parse_jpeg_size, _parse_webp_size):
        info = parser(data)
        if info is not None:
            return info
    return None


def validate_question_image(uploaded_file):
    """Validate uploaded question image extension, size, magic bytes, and pixel bounds."""
    if not uploaded_file:
        return None
    ext = os.path.splitext(uploaded_file.name or "")[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(
            "Only PNG, JPEG, or WebP raster images are permitted (SVG uploads are blocked for safety)."
        )
    if uploaded_file.size > MAX_QUESTION_IMAGE_BYTES:
        raise ValidationError("Question image must be 5 MiB or smaller.")
    pos = uploaded_file.tell() if hasattr(uploaded_file, "tell") else 0
    try:
        raw = uploaded_file.read(min(uploaded_file.size, 256 * 1024))
    finally:
        if hasattr(uploaded_file, "seek"):
            uploaded_file.seek(pos)
    info = inspect_raster_image_bytes(raw)
    if info is None:
        raise ValidationError("Uploaded file is not a valid PNG, JPEG, or WebP image.")
    content_type, width, height = info
    if not (MIN_IMAGE_DIM <= width <= MAX_IMAGE_DIM and MIN_IMAGE_DIM <= height <= MAX_IMAGE_DIM):
        raise ValidationError(
            f"Image dimensions must be between {MIN_IMAGE_DIM}px and {MAX_IMAGE_DIM}px "
            f"(got {width}×{height}px)."
        )
    expected_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }
    if expected_types[ext] != content_type:
        raise ValidationError("Image file extension does not match its actual image content.")
    return info


def validate_hotspot_config(data):
    """Validate hotspot JSON structure and return normalized dict."""
    if not isinstance(data, dict):
        raise ValidationError("Hotspot configuration must be a JSON object.")
    spots = data.get("spots")
    target_id = str(data.get("target_id", "")).strip()
    if not isinstance(spots, list) or not (2 <= len(spots) <= 20):
        raise ValidationError("Hotspot configuration must include 2 to 20 spots.")
    cleaned_spots = []
    seen = set()
    for raw in spots:
        if not isinstance(raw, dict):
            raise ValidationError("Each spot must be a JSON object.")
        sid = str(raw.get("id", "")).strip()
        if not sid or len(sid) > 40:
            raise ValidationError("Each spot must have a unique id (1–40 chars).")
        if sid in seen:
            raise ValidationError(f"Duplicate hotspot id '{sid}'.")
        seen.add(sid)
        try:
            x = float(raw.get("x"))
            y = float(raw.get("y"))
        except (TypeError, ValueError):
            raise ValidationError(f"Hotspot '{sid}' coordinates must be numbers.")
        if not (math.isfinite(x) and math.isfinite(y) and 0.0 <= x <= 100.0 and 0.0 <= y <= 100.0):
            raise ValidationError(f"Hotspot '{sid}' x/y coordinates must be within 0..100.")
        cleaned_spots.append(
            {
                "id": sid,
                "x": round(x, 2),
                "y": round(y, 2),
                "clue": str(raw.get("clue", "")).strip()[:80],
            }
        )
    if target_id not in seen:
        raise ValidationError("target_id must match one of the defined spot ids.")
    return {"target_id": target_id, "spots": cleaned_spots}


def public_hotspot_payload(question):
    """Return client-safe hotspot spots WITHOUT target_id or answer metadata."""
    hs = question.hotspot_json or {}
    spots = hs.get("spots") if isinstance(hs, dict) else []
    safe_spots = []
    for s in spots or []:
        if isinstance(s, dict) and s.get("id") is not None:
            safe_spots.append(
                {
                    "id": str(s["id"]),
                    "x": s.get("x", 50),
                    "y": s.get("y", 50),
                    "clue": str(s.get("clue", "")),
                }
            )
    return {"spots": safe_spots}


def evaluate_structured_answer(question, response_text):
    raw_kw = [
        k.strip().lower()
        for k in (question.expected_keywords or "").split(",")
        if k.strip()
    ]
    norm_text = re.sub(r"\s+", " ", (response_text or "").lower())
    matched = [kw for kw in raw_kw if kw in norm_text]
    missing = [kw for kw in raw_kw if kw not in norm_text]
    if raw_kw:
        needed = max(1, math.ceil(len(raw_kw) * 0.5))
        passed = len(matched) >= needed
    else:
        passed = len(norm_text.strip()) >= 12
    return passed, matched, missing


def question_competency_snapshot(question):
    """Return (competency_keys, competency_ids) for active tagged competencies."""
    comps = list(
        question.competencies.select_related("edition")
        .filter(is_active=True)
        .order_by("edition__slug", "code")
    )
    return [c.stable_key for c in comps], [c.pk for c in comps]


def evaluate_question_answer(question, raw_value):
    """Grade one question on the server and return an immutable snapshot dictionary."""
    comp_keys, comp_ids = question_competency_snapshot(question)
    base = {
        "question_id": question.pk,
        "question_version": question.version,
        "competency_keys": comp_keys,
        "competency_ids": comp_ids,
        "objective": question.objective,
        "prompt": question.prompt,
        "explanation": question.explanation,
    }
    if question.question_type == Question.TYPE_STRUCTURED:
        response_text = str(raw_value or "").strip()
        passed, matched, missing = evaluate_structured_answer(question, response_text)
        base.update(
            {
                "type": "structured",
                "selected": response_text,
                "correct": question.model_answer,
                "matched_keywords": matched,
                "missing_keywords": missing,
                "passed": passed,
            }
        )
        return base
    if question.question_type == Question.TYPE_HOTSPOT:
        hs = question.hotspot_json or {}
        target_id = str(hs.get("target_id", "")).strip()
        selected_id = str(raw_value or "").strip()
        passed = bool(selected_id and selected_id == target_id)
        base.update(
            {
                "type": "hotspot",
                "selected": selected_id,
                "correct": target_id,
                "passed": passed,
            }
        )
        return base

    options = question.options
    selected = str(raw_value or "").strip()
    if selected not in options:
        raise ValidationError("Selected answer is not a valid option for this question.")
    base.update(
        {
            "type": "mcq",
            "selected": options[selected],
            "selected_key": selected,
            "correct": options.get(question.correct, ""),
            "correct_key": question.correct,
            "passed": selected == question.correct,
        }
    )
    return base
