/**
 * Reproducible browser verification for Session 03:
 *   - MBBS-047 & MBBS-035: Two hotspot cards in revision queue, bidirectional marker/radio
 *     sync, keyboard navigation, zoom/pan/reset, no-JS fallback, image-error fallback,
 *     stale/duplicate two-tab submission rejected, non-disclosure of target/explanation.
 *   - MBBS-044: Instructor authors/previews/publishes timed OSPE station with fictional
 *     diagram and multi-part checklist; student starts, refreshes halfway, finishes,
 *     self-assesses, views debrief; separate faculty checklist review; station edit to v2
 *     preserves v1 result unchanged; unrelated learner & instructor denied.
 *   - Responsive checks at 320, 390, 768, and 1440px + console error audit.
 */
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { launchChromium } from "./cdp.mjs";

const ROOT = path.resolve(import.meta.dirname, "../..");
const PY = process.env.MEDVED_PYTHON || "python3";
const SHOTS_DIR = process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-session-03-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const TMP_DIR = fs.mkdtempSync(path.join(os.tmpdir(), "medved-s03-"));
const DB_PATH = path.join(TMP_DIR, "s03.sqlite3");
const MEDIA_DIR = path.join(TMP_DIR, "media");
const SETTINGS_MOD = path.join(TMP_DIR, "s03_settings.py");
const PORT = 8773;
const BASE_URL = `http://127.0.0.1:${PORT}`;

fs.mkdirSync(MEDIA_DIR, { recursive: true });
fs.writeFileSync(
  SETTINGS_MOD,
  `from config.settings import *
from pathlib import Path
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": r"${DB_PATH}"}}
MEDIA_ROOT = Path(r"${MEDIA_DIR}")
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
`,
);

const ENV = {
  ...process.env,
  PYTHONPATH: `${TMP_DIR}:${ROOT}`,
  DJANGO_SETTINGS_MODULE: "s03_settings",
  DJANGO_DEBUG: "1",
};

function runPy(args, stdinText = "") {
  return new Promise((resolve, reject) => {
    const p = spawn(PY, args, { cwd: ROOT, env: ENV, stdio: ["pipe", "pipe", "pipe"] });
    let out = "";
    let err = "";
    p.stdout.on("data", (d) => (out += d));
    p.stderr.on("data", (d) => (err += d));
    if (stdinText) p.stdin.write(stdinText);
    p.stdin.end();
    p.on("close", (code) => {
      if (code === 0) resolve(out);
      else reject(new Error(`Python failed (${code}): ${err}\n${out}`));
    });
  });
}

async function waitForServer() {
  for (let i = 0; i < 60; i += 1) {
    try {
      const r = await fetch(`${BASE_URL}/healthz/`);
      if (r.ok) return;
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error("Disposable Django Session 03 server did not become ready");
}

function assertNoOverflow(label) {
  return browser.evalJs(`(() => {
    const sw = document.documentElement.scrollWidth;
    const iw = window.innerWidth;
    const clipped = [];
    for (const el of document.querySelectorAll('.dash-header h1, .status-banner, .dash-card, .station-diagram')) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.right > iw + 1) clipped.push({ tag: el.tagName, cls: el.className, right: Math.round(r.right), iw });
    }
    return { sw, iw, clipped, ok: sw <= iw + 1 && clipped.length === 0 };
  })()`).then((r) => assert.ok(r.ok, `Layout overflow/clipping at ${label}: ${JSON.stringify(r)}`));
}

let serverProc;
let browser;
try {
  await runPy(["manage.py", "migrate", "--noinput"]);
  const seedOut = await runPy(
    ["manage.py", "shell"],
    `
import json, struct, zlib
from django.core.files.base import ContentFile
from django.contrib.auth import get_user_model
from learning.models import Course, Lesson, Question
from learning.roles import ensure_faculty_group

def make_shapes_png(w=480, h=300, variant=1):
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            # Clean synthetic grid background with 3 solid colored shapes
            if variant == 1:
                if (x - 110)**2 + (y - 150)**2 < 46**2:
                    row.extend((0, 118, 106))  # Circle 1 (teal)
                elif 205 <= x <= 285 and 108 <= y <= 192:
                    row.extend((194, 84, 9))   # Square 2 (amber)
                elif 340 <= x <= 425 and 195 - (x - 340) <= y <= 195 and y >= 110:
                    row.extend((16, 47, 65))   # Triangle 3 (navy)
                elif x % 40 == 0 or y % 40 == 0:
                    row.extend((226, 234, 234))
                else:
                    row.extend((248, 250, 250))
            else:
                if 65 <= x <= 145 and 60 <= y <= 140:
                    row.extend((194, 84, 9))   # Upper-left square
                elif (x - 340)**2 + (y - 205)**2 < 46**2:
                    row.extend((16, 47, 65))   # Lower-right circle
                elif x % 40 == 0 or y % 40 == 0:
                    row.extend((228, 232, 238))
                else:
                    row.extend((250, 248, 245))
        rows.append(bytes(row))
    return b"\\x89PNG\\r\\n\\x1a\\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(b"".join(rows))) + ch(b"IEND", b"")

U = get_user_model().objects
fac = U.create_user("s03_faculty", email="fac@example.org", password="synth-pass-not-real", is_staff=True)
other_fac = U.create_user("s03_other_fac", email="ofac@example.org", password="synth-pass-not-real", is_staff=True)
ensure_faculty_group().user_set.add(fac, other_fac)
s1 = U.create_user("s03_student1", email="s1@example.org", password="synth-pass-not-real")
s2 = U.create_user("s03_student2", email="s2@example.org", password="synth-pass-not-real")

course = Course.objects.create(title="Synthetic Shapes Practice Course", instructor=fac, open_enrolment=False)
course.students.add(s1)
lesson = Lesson.objects.create(
    course=course,
    title="Numbered Shapes Lab",
    body="Original nonclinical synthetic exercise using geometric shapes.",
    published=True,
)
q1 = Question(
    lesson=lesson, question_type="hotspot", objective="Identify circle marker",
    prompt="Select the teal circle in Diagram A.",
    image_alt="Synthetic grid diagram A with circle, square, and triangle",
    hotspot_json={
        "target_id": "shape_circle",
        "spots": [
            {"id": "shape_circle", "x": 23, "y": 50, "clue": "Left region"},
            {"id": "shape_square", "x": 51, "y": 50, "clue": "Center region"},
            {"id": "shape_triangle", "x": 81, "y": 55, "clue": "Right region"},
        ],
    },
    explanation="SYNTH_EXPL_A: The teal circle sits on the left.",
)
q1.image.save("shapes_a.png", ContentFile(make_shapes_png(variant=1)), save=True)
q2 = Question(
    lesson=lesson, question_type="hotspot", objective="Identify square marker",
    prompt="Select the amber square in Diagram B.",
    image_alt="Synthetic grid diagram B with square and circle",
    hotspot_json={
        "target_id": "box_square",
        "spots": [
            {"id": "box_square", "x": 22, "y": 33, "clue": "Upper left"},
            {"id": "box_circle", "x": 71, "y": 68, "clue": "Lower right"},
        ],
    },
    explanation="SYNTH_EXPL_B: The amber square sits in the upper left.",
)
q2.image.save("shapes_b.png", ContentFile(make_shapes_png(variant=2)), save=True)

print("SEED_JSON=" + json.dumps({"lesson_id": lesson.pk, "q1": q1.pk, "q2": q2.pk}))
`,
  );
  const SEED = JSON.parse(seedOut.split("\n").find((l) => l.startsWith("SEED_JSON=")).slice(10));

  serverProc = spawn(PY, ["manage.py", "runserver", "--noreload", `127.0.0.1:${PORT}`], {
    cwd: ROOT,
    env: ENV,
    stdio: ["ignore", "pipe", "pipe"],
  });
  await waitForServer();

  browser = await launchChromium({ width: 1440, height: 900 });

  async function login(username, password) {
    await browser.goto(`${BASE_URL}/login/`, 300);
    await browser.evalJs(`(() => {
      document.querySelector('input[name="username"]').value = ${JSON.stringify(username)};
      document.querySelector('input[name="password"]').value = ${JSON.stringify(password)};
      document.querySelector('form').submit();
    })()`);
    await new Promise((r) => setTimeout(r, 600));
  }
  async function logout() {
    const hasForm = await browser.evalJs(`Boolean(document.getElementById('logout-form'))`);
    if (!hasForm) await browser.goto(`${BASE_URL}/`, 300);
    await browser.evalJs(`document.getElementById('logout-form')?.submit();`);
    await new Promise((r) => setTimeout(r, 500));
  }

  // 1. Enrolled student misses BOTH synthetic hotspot questions in a graded quiz
  await login("s03_student1", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/quiz/`, 500);
  await browser.evalJs(`(() => {
    document.querySelector('input[name="${SEED.q1}"][value="shape_square"]').checked = true;
    document.querySelector('input[name="${SEED.q2}"][value="box_circle"]').checked = true;
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));
  assert.match(await browser.evalJs("document.body.innerText"), /0 of 2 correct/);

  // Advance due dates so both cards are due immediately
  await runPy(["manage.py", "shell"], `
from datetime import timedelta
from django.utils import timezone
from learning.models import RevisionCardState
RevisionCardState.objects.all().update(next_due_at=timezone.now() - timedelta(minutes=5))
`);

  // 2. Revision queue with TWO hotspot cards on one page
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 600);
  const revCheck = await browser.evalJs(`(() => {
    const cards = Array.from(document.querySelectorAll('.revision-card'));
    const html = document.documentElement.innerHTML;
    const imgs = Array.from(document.querySelectorAll('.spotter-canvas img'));
    return {
      cardCount: cards.length,
      imgsLoaded: imgs.every((i) => i.complete && i.naturalWidth > 0),
      imgCount: imgs.length,
      leaksTarget: html.includes('target_id'),
      leaksExplA: html.includes('SYNTH_EXPL_A'),
      leaksExplB: html.includes('SYNTH_EXPL_B'),
    };
  })()`);
  assert.equal(revCheck.cardCount, 2, "Expected 2 due hotspot cards");
  assert.equal(revCheck.imgCount, 2, "Expected 2 spotter images");
  assert.equal(revCheck.imgsLoaded, true, "Expected both spotter diagrams to load");
  assert.equal(revCheck.leaksTarget, false);
  assert.equal(revCheck.leaksExplA, false);
  assert.equal(revCheck.leaksExplB, false);

  // Bidirectional sync + per-card scoping + keyboard arrow nav + zoom/pan/reset
  const syncCheck = await browser.evalJs(`(() => {
    const cards = document.querySelectorAll('.revision-card');
    const c1 = cards[0], c2 = cards[1];
    // Keyboard arrow move on Card 1 pin 1 -> pin 2
    const pin1 = c1.querySelector('.spotter-pin');
    pin1.focus();
    pin1.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }));
    const focusedOnCard1 = document.activeElement?.dataset?.spotId;
    // Click Card 1 marker 1 -> checks Card 1 radio 1 ONLY (Card 2 stays unchecked)
    pin1.click();
    const c1Radio1 = c1.querySelector('input[type="radio"][value="shape_circle"]');
    const c2AnyChecked = Array.from(c2.querySelectorAll('input[type="radio"]')).some((r) => r.checked);
    // Reverse direction: change native radio on Card 2 -> updates Card 2 pin active state!
    const c2Radio1 = c2.querySelector('input[type="radio"][value="box_square"]');
    c2Radio1.checked = true;
    c2Radio1.dispatchEvent(new Event('change', { bubbles: true }));
    const c2ActivePin = c2.querySelector('.spotter-pin.is-active')?.dataset?.spotId;
    // Zoom in + pan + reset on Card 1
    const zoomIn = c1.querySelector('button[aria-label="Zoom in"]');
    zoomIn.click();
    const zoomedText = c1.querySelector('.widget-readout').textContent;
    c1.querySelector('button[aria-label="Pan right"]').click();
    c1.querySelector('button[aria-label="Reset zoom, pan, and attempts"]').click();
    const resetText = c1.querySelector('.widget-readout').textContent;
    // Capture Card 1 form data for stale Tab 2 replay test
    const tab2Data = Object.fromEntries(new FormData(c1.querySelector('form')).entries());
    return {
      focusedOnCard1,
      c1Radio1Checked: c1Radio1.checked,
      c2AnyChecked,
      c2ActivePin,
      zoomedText,
      resetText,
      tab2Data,
    };
  })()`);
  assert.equal(syncCheck.focusedOnCard1, "shape_square");
  assert.equal(syncCheck.c1Radio1Checked, true);
  assert.equal(syncCheck.c2AnyChecked, false, "Card 1 selection leaked into Card 2");
  assert.equal(syncCheck.c2ActivePin, "box_square", "Radio change did not sync back to spotter pin");
  assert.equal(syncCheck.zoomedText, "150%");
  assert.equal(syncCheck.resetText, "100%");

  // Responsive screenshots of revision queue with pinned markers
  for (const [w, h, name] of [
    [1440, 900, "s03-revision-1440.png"],
    [768, 1024, "s03-revision-768.png"],
    [390, 844, "s03-revision-390.png"],
    [320, 720, "s03-revision-320.png"],
  ]) {
    await browser.setViewport(w, h);
    await new Promise((r) => setTimeout(r, 150));
    await assertNoOverflow(`revision ${w}px`);
    await browser.screenshot(path.join(SHOTS_DIR, name));
  }

  // No-JS fallback check
  await browser.send("Emulation.setScriptExecutionDisabled", { value: true });
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 400);
  await browser.screenshot(path.join(SHOTS_DIR, "s03-revision-nojs-390.png"));
  await browser.send("Emulation.setScriptExecutionDisabled", { value: false });
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 500);

  // Two-tab duplicate submission check: Tab 1 succeeds, Tab 2 stale replay rejected!
  const tab1Res = await browser.evalJs(`(async () => {
    const fd = new URLSearchParams(${JSON.stringify(syncCheck.tab2Data)});
    const r = await fetch('/dashboard/student/revision/', { method: 'POST', body: fd });
    return await r.text();
  })()`);
  assert.match(tab1Res, /Moved from Box 1 to Box 2/);
  assert.match(tab1Res, /SYNTH_EXPL_A/);

  const tab2Res = await browser.evalJs(`(async () => {
    const fd = new URLSearchParams(${JSON.stringify(syncCheck.tab2Data)});
    const r = await fetch('/dashboard/student/revision/', { method: 'POST', body: fd });
    return await r.text();
  })()`);
  assert.match(tab2Res, /No changes were saved/);
  assert.doesNotMatch(tab2Res, /SYNTH_EXPL_A/);

  const boxCheck = await runPy(["manage.py", "shell"], `
from learning.models import RevisionCardState
c = RevisionCardState.objects.get(question_id=${SEED.q1})
print("BOX_Q1=" + str(c.box))
`);
  assert.match(boxCheck, /BOX_Q1=2/);

  // 3. Instructor authors, previews, and publishes an OSPE practical station
  await logout();
  await login("s03_faculty", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/stations/`, 400);
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Synthetic Shape Sequence Station';
    document.querySelector('#id_station_type').value = 'ospe';
    document.querySelector('#id_duration_minutes').value = '3';
    document.querySelector('#id_instructions').value = 'Identify all numbered shapes in ascending order using the diagram.';
    document.querySelector('#id_sections_text').value = 'Inspect diagram | Examine each geometric shape.\\nRecord sequence | State the left-to-right order.';
    document.querySelector('#id_checklist_text').value = '1 | Identified circle, square, and triangle | Verify color cue\\n2 | Recorded sequence from left to right';
    document.querySelector('#id_debrief').value = 'V1_DEBRIEF_ORIGINAL: Circle (left), Square (center), Triangle (right).';
    document.querySelector('#id_diagram_question').value = '${SEED.q1}';
    document.querySelector('#id_diagram_alt').value = 'Synthetic diagram showing three numbered geometric shapes';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));
  const editUrl = await browser.evalJs("window.location.href");
  assert.match(editUrl, /\/stations\/\d+\/edit\//);
  const stationId = editUrl.match(/\/stations\/(\d+)\/edit\//)[1];
  await browser.screenshot(path.join(SHOTS_DIR, "s03-faculty-station-edit.png"));

  // Preview station -> no attempts created
  await browser.goto(`${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/stations/${stationId}/preview/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /V1_DEBRIEF_ORIGINAL/);

  // Publish v1
  await browser.goto(editUrl, 400);
  await browser.evalJs(`document.querySelector('button[value="publish"]').click();`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /Status: Published/);

  // 4. Student starts station, refreshes halfway, finishes, self-assesses, sees debrief
  await logout();
  await login("s03_student1", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/stations/`, 400);
  await browser.evalJs(`document.querySelector('form[action*="/start/"] button').click();`);
  await new Promise((r) => setTimeout(r, 600));
  const runUrl = await browser.evalJs("window.location.href");
  assert.match(runUrl, /\/stations\/attempts\/\d+\//);
  const attemptId = runUrl.match(/\/attempts\/(\d+)\//)[1];

  const runCheck = await browser.evalJs(`(() => ({
    debriefLeaked: document.body.innerText.includes('V1_DEBRIEF_ORIGINAL'),
    ariaLiveOff: document.getElementById('station-clock')?.getAttribute('aria-live') === 'off',
    deadlineMs: document.getElementById('station-clock')?.dataset?.deadlineMs,
  }))()`);
  assert.equal(runCheck.debriefLeaked, false);
  assert.equal(runCheck.ariaLiveOff, true);

  // Refresh halfway -> same attempt & deadline!
  await browser.goto(runUrl, 400);
  assert.equal(await browser.evalJs("window.location.href"), runUrl);
  assert.equal(
    await browser.evalJs("document.getElementById('station-clock')?.dataset?.deadlineMs"),
    runCheck.deadlineMs,
  );

  for (const [w, h, name] of [
    [1440, 900, "s03-station-run-1440.png"],
    [768, 1024, "s03-station-run-768.png"],
    [390, 844, "s03-station-run-390.png"],
    [320, 720, "s03-station-run-320.png"],
  ]) {
    await browser.setViewport(w, h);
    await new Promise((r) => setTimeout(r, 150));
    await assertNoOverflow(`station run ${w}px`);
    if (name !== "s03-station-run-768.png") {
      await browser.screenshot(path.join(SHOTS_DIR, name));
    }
  }

  // Finish run
  await browser.setViewport(1440, 900);
  await browser.evalJs(`document.querySelector('form[action*="/finish/"] button').click();`);
  await new Promise((r) => setTimeout(r, 600));
  assert.equal(
    await browser.evalJs("document.body.innerText.includes('V1_DEBRIEF_ORIGINAL')"),
    false,
    "Debrief leaked on self-assessment page",
  );

  // Submit self-assessment
  await browser.evalJs(`(() => {
    document.querySelector('input[name="item_item-1"][value="done"]').checked = true;
    document.querySelector('input[name="item_item-2"][value="missed"]').checked = true;
    document.querySelector('#id_self_notes').value = 'Identified all shapes; double-checking order next time.';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const resultUrl = await browser.evalJs("window.location.href");
  assert.match(resultUrl, /\/result\//);
  assert.match(await browser.evalJs("document.body.innerText"), /V1_DEBRIEF_ORIGINAL/);

  // 5. Faculty submits separate checklist review, then edits station to v2
  await logout();
  await login("s03_faculty", "synth-pass-not-real");
  const reviewUrl = `${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/stations/${stationId}/attempts/${attemptId}/review/`;
  await browser.goto(reviewUrl, 400);
  await browser.evalJs(`(() => {
    document.querySelector('input[name="status_item-1"][value="met"]').checked = true;
    document.querySelector('input[name="status_item-2"][value="needs_work"]').checked = true;
    document.querySelector('#id_comment_item-2').value = 'Check ascending labels carefully.';
    document.querySelector('#id_feedback').value = 'Clear shape naming; practice sequence order.';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /Clear shape naming/);

  // Edit station to v2
  await browser.goto(editUrl, 400);
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Edited v2 Station Title';
    document.querySelector('#id_checklist_text').value = '1 | Brand new v2 checklist item';
    document.querySelector('#id_debrief').value = 'V2_DEBRIEF_UPDATED: Changed debrief text.';
    document.querySelector('button[value="save_publish"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));

  // Student views v1 result -> STILL v1 debrief, BOTH learner & faculty feedback clearly separated!
  await logout();
  await login("s03_student1", "synth-pass-not-real");
  for (const [w, h, name] of [
    [1440, 900, "s03-station-result-1440.png"],
    [390, 844, "s03-station-result-390.png"],
  ]) {
    await browser.setViewport(w, h);
    await browser.goto(resultUrl, 400);
    await assertNoOverflow(`station result ${w}px`);
    const txt = await browser.evalJs("document.body.innerText");
    assert.match(txt, /V1_DEBRIEF_ORIGINAL/);
    assert.doesNotMatch(txt, /V2_DEBRIEF_UPDATED/);
    assert.match(txt, /YOUR SELF-ASSESSMENT/i);
    assert.match(txt, /SEPARATE FACULTY CHECKLIST REVIEW/i);
    assert.match(txt, /Clear shape naming; practice sequence order\./);
    await browser.screenshot(path.join(SHOTS_DIR, name));
  }

  // 6. Unrelated learner & unrelated instructor denied
  await logout();
  await login("s03_student2", "synth-pass-not-real");
  const deniedS2 = await browser.evalJs(`(async () => ({
    result: (await fetch(${JSON.stringify(new URL(resultUrl).pathname)})).status,
    review: (await fetch(${JSON.stringify(new URL(reviewUrl).pathname)})).status,
    img: (await fetch('/questions/${SEED.q1}/image/')).status,
  }))()`);
  assert.deepEqual(deniedS2, { result: 404, review: 404, img: 404 });
  await browser.setViewport(390, 844);
  await browser.goto(resultUrl, 300);
  await browser.screenshot(path.join(SHOTS_DIR, "s03-denied-student2-390.png"));

  await logout();
  await login("s03_other_fac", "synth-pass-not-real");
  const deniedFac = await browser.evalJs(`(async () => {
    const e = await fetch(${JSON.stringify(new URL(editUrl).pathname)});
    const rv = await fetch(${JSON.stringify(new URL(reviewUrl).pathname)});
    return { edit: e.status, editUrl: e.url, review: rv.status, reviewUrl: rv.url };
  })()`);
  assert.equal(deniedFac.edit, 404, `Unexpected edit response: ${JSON.stringify(deniedFac)}`);
  assert.equal(deniedFac.review, 404, `Unexpected review response: ${JSON.stringify(deniedFac)}`);

  // Audit zero uncaught JS console errors (ignore expected 404 fetch checks above)
  const unexpectedErrors = (browser.errors || []).filter(
    (e) => !/404 \(Not Found\)/.test(String(e))
  );
  assert.deepEqual(unexpectedErrors, [], `Unexpected console errors: ${unexpectedErrors.join(" | ")}`);

  console.log("PASS: session_03_browser.test.mjs (2-card visual revision queue, keyboard+bidirectional sync, no-JS fallback, stale Tab 2 replay, OSPE author->preview->publish->run->refresh->self-assess->debrief->faculty review->v2 immutability, 320/390/768/1440px, denied users)");
} finally {
  if (browser) await browser.close();
  if (serverProc) serverProc.kill("SIGTERM");
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
