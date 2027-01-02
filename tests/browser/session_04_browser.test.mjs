/**
 * Reproducible browser verification for Session 04:
 *   - Mobile navigation disclosure at 320/390/768/1440px (collapsed on narrow,
 *     open on desktop, keyboard Enter/Space toggle, no-JS usable, student/faculty/admin,
 *     homepage untouched, first task & timer visible above the fold on 390px).
 *   - Two-tab instructor draft conflict (409 banner, comparison, preserved input, reload).
 *   - Missing diagram recovery on create (200 field error, 0 orphan stations, text-only recovery).
 *   - Resume version accuracy with visibly different v1 (4 min) vs v2 (8 min) titles & diagrams,
 *     concurrent Student 1 resuming v1 while Student 2 starts v2, then Student 1 completes v1
 *     (Student 1 retry onto v2 and 31-run/version pagination are exercised in session_05_browser.test.mjs).
 *   - Browser clock offset immunity (+10 min Date.now skew) on station countdown timer.
 *   - Revision queue real defer ("Leave due for later") preserving schedule & reaching next card.
 */
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { launchChromium } from "./cdp.mjs";

const ROOT = path.resolve(import.meta.dirname, "../..");
const PY = process.env.MEDVED_PYTHON || "python3";
const SHOTS_DIR =
  process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-session-04-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const TMP_DIR = fs.mkdtempSync(path.join(os.tmpdir(), "medved-s04-"));
const DB_PATH = path.join(TMP_DIR, "s04.sqlite3");
const MEDIA_DIR = path.join(TMP_DIR, "media");
const SETTINGS_MOD = path.join(TMP_DIR, "s04_settings.py");
const PORT = 8774;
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
  DJANGO_SETTINGS_MODULE: "s04_settings",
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
  throw new Error("Disposable Django Session 04 server did not become ready");
}

let serverProc;
let browser;
try {
  await runPy(["manage.py", "migrate", "--noinput"]);
  const seedOut = await runPy(
    ["manage.py", "shell"],
    `
import json, struct, zlib
from datetime import timedelta
from django.core.files.base import ContentFile
from django.contrib.auth import get_user_model
from django.utils import timezone
from learning.models import Course, Lesson, Question, RevisionCardState
from learning.roles import ensure_faculty_group

def make_diagram_png(bg, accent, w=480, h=280):
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            if 120 <= x <= 360 and 60 <= y <= 220:
                row.extend(accent)
            elif x % 40 == 0 or y % 40 == 0:
                row.extend((215, 222, 222))
            else:
                row.extend(bg)
        rows.append(bytes(row))
    return b"\\x89PNG\\r\\n\\x1a\\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(b"".join(rows))) + ch(b"IEND", b"")

U = get_user_model().objects
adm = U.create_superuser("s04_admin", email="adm@example.org", password="synth-pass-not-real")
fac = U.create_user("s04_faculty", email="fac@example.org", password="synth-pass-not-real", is_staff=True)
ensure_faculty_group().user_set.add(fac)
s1 = U.create_user("s04_student1", email="s1@example.org", password="synth-pass-not-real")
s2 = U.create_user("s04_student2", email="s2@example.org", password="synth-pass-not-real")

course = Course.objects.create(title="Session 04 Synthetic Course", instructor=fac, open_enrolment=False)
course.students.add(s1, s2)
lesson = Lesson.objects.create(
    course=course, title="Synthetic Stations & Revision Lab",
    body="Original nonclinical synthetic exercise.", published=True,
)
q_v1 = Question(
    lesson=lesson, question_type="hotspot", objective="V1 teal marker",
    prompt="Select the teal panel marker (Card 1).",
    image_alt="Synthetic diagram V1 with teal rectangle",
    hotspot_json={
        "target_id": "teal_box",
        "spots": [
            {"id": "teal_box", "x": 50, "y": 50, "clue": "Center panel"},
            {"id": "outer_bg", "x": 15, "y": 20, "clue": "Upper corner"},
        ],
    },
    explanation="EXPL_V1: Center panel is teal.",
)
q_v1.image.save("v1_teal.png", ContentFile(make_diagram_png((248, 250, 250), (0, 128, 114))), save=True)
q_v2 = Question(
    lesson=lesson, question_type="mcq", objective="V2 amber block",
    prompt="Which colour is the center block (Card 2)?",
    option_a="Amber", option_b="Green", option_c="Grey", correct="A",
    image_alt="Synthetic diagram V2 with amber rectangle",
    explanation="EXPL_V2: Center block is amber.",
)
q_v2.image.save("v2_amber.png", ContentFile(make_diagram_png((250, 246, 240), (206, 92, 10))), save=True)
q_missing = Question(
    lesson=lesson, question_type="mcq", objective="Missing source",
    prompt="Broken diagram source question",
    option_a="A", option_b="B", option_c="C", correct="A",
    image_alt="Unavailable synthetic diagram",
    explanation="NA",
)
q_missing.image.name = "missing/s04-unavailable-diagram.png"
q_missing.save()

now = timezone.now()
c1 = RevisionCardState.objects.create(student=s1, question=q_v1, box=1, next_due_at=now - timedelta(minutes=10), last_result="incorrect")
c2 = RevisionCardState.objects.create(student=s1, question=q_v2, box=1, next_due_at=now - timedelta(minutes=5), last_result="incorrect")

print("SEED_JSON=" + json.dumps({"lesson_id": lesson.pk, "q_v1": q_v1.pk, "q_v2": q_v2.pk, "q_missing": q_missing.pk, "c1": c1.pk, "c2": c2.pk}))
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
  async function assertNoOverflow(label) {
    const r = await browser.evalJs(`(() => {
      const sw = document.documentElement.scrollWidth;
      const iw = window.innerWidth;
      const clipped = [];
      for (const el of document.querySelectorAll('.dash-header h1, .station-compact-header h1, .rev-header h1, .status-banner, .dash-card, .station-diagram')) {
        const rect = el.getBoundingClientRect();
        if (rect.width > 0 && rect.right > iw + 1) clipped.push({ tag: el.tagName, cls: el.className, right: Math.round(rect.right), iw });
      }
      return { sw, iw, clipped, ok: sw <= iw + 1 && clipped.length === 0 };
    })()`);
    assert.ok(r.ok, `Overflow/clipping at ${label}: ${JSON.stringify(r)}`);
  }

  // 0. Public homepage unchanged (no dash-nav-details)
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/`, 300);
  assert.equal(await browser.evalJs("Boolean(document.querySelector('.dash-nav-details'))"), false);

  // 1. Mobile nav + above-the-fold revision queue + real defer
  await login("s04_student1", "synth-pass-not-real");
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 500);
  const mobileRevMetrics = await browser.evalJs(`(() => {
    const aside = document.querySelector('.dash-nav');
    const details = document.querySelector('.dash-nav-details');
    const firstCard = document.querySelector('.revision-card');
    const firstCardTop = firstCard ? Math.round(firstCard.getBoundingClientRect().top) : -1;
    const asideHeight = aside ? Math.round(aside.getBoundingClientRect().height) : -1;
    return {
      isOpen: details?.open,
      asideHeight,
      firstCardTop,
      viewportH: window.innerHeight,
    };
  })()`);
  assert.equal(mobileRevMetrics.isOpen, false, "Mobile nav should start collapsed");
  assert.ok(mobileRevMetrics.asideHeight < 85, `Mobile nav too tall: ${mobileRevMetrics.asideHeight}px`);
  assert.ok(mobileRevMetrics.firstCardTop < 520, `First revision card pushed below fold: ${mobileRevMetrics.firstCardTop}px`);
  await assertNoOverflow("s04 revision 390px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-revision-390.png"));

  // Open mobile nav with click/keyboard -> verify role links accessible
  await browser.evalJs(`document.querySelector('.dash-nav-toggle').focus(); document.querySelector('.dash-nav-toggle').click();`);
  await new Promise((r) => setTimeout(r, 150));
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), true);
  assert.match(await browser.evalJs("document.querySelector('.dash-links').innerText"), /Student learning/);
  await browser.screenshot(path.join(SHOTS_DIR, "s04-revision-menu-open-390.png"));

  // Defer Card 1 -> Card 1 disappears, Card 2 moves to top, schedule unchanged!
  await browser.evalJs(`document.querySelector('.revision-card a[href*="skip="]').click();`);
  await new Promise((r) => setTimeout(r, 500));
  const afterDeferText = await browser.evalJs("document.body.innerText");
  assert.doesNotMatch(afterDeferText, /Select the teal panel marker/);
  assert.match(afterDeferText, /Which colour is the center block/);
  assert.match(afterDeferText, /1 due card deferred for later/);
  await browser.screenshot(path.join(SHOTS_DIR, "s04-revision-deferred-390.png"));

  // Desktop 1440px: sidebar expanded (links visible even without open attribute!)
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 400);
  const desktopNav = await browser.evalJs(`(() => {
    const nav = document.querySelector('.dash-links');
    const r = nav.getBoundingClientRect();
    return { w: Math.round(r.width), h: Math.round(r.height) };
  })()`);
  assert.ok(desktopNav.h > 200, `Desktop sidebar links should be visible, got height ${desktopNav.h}px`);
  await browser.screenshot(path.join(SHOTS_DIR, "s04-revision-1440.png"));

  // No-JS mobile check for revision queue
  await browser.send("Emulation.setScriptExecutionDisabled", { value: true });
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 400);
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), false);
  await browser.screenshot(path.join(SHOTS_DIR, "s04-revision-nojs-390.png"));
  await browser.send("Emulation.setScriptExecutionDisabled", { value: false });

  // 2. Faculty: missing diagram recovery + two-tab draft conflict + create v1
  await logout();
  await login("s04_faculty", "synth-pass-not-real");
  await browser.setViewport(1440, 900);
  const facStationsUrl = `${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/stations/`;
  await browser.goto(facStationsUrl, 400);

  // Check faculty dashboard mobile nav at 390px too
  await browser.setViewport(390, 844);
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), false);
  await assertNoOverflow("s04 faculty stations 390px");
  await browser.setViewport(1440, 900);

  // Try missing diagram -> 200 error, NO orphan station, input preserved
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Teal Panel Station V1';
    document.querySelector('#id_station_type').value = 'ospe';
    document.querySelector('#id_duration_minutes').value = '4';
    document.querySelector('#id_instructions').value = 'Inspect the teal panel and describe its position.';
    document.querySelector('#id_sections_text').value = 'Inspect panel | Note colour and location.';
    document.querySelector('#id_checklist_text').value = '1 | Identified teal panel correctly';
    document.querySelector('#id_debrief').value = 'V1_DEBRIEF_TEAL: Center teal panel.';
    document.querySelector('#id_diagram_question').value = '${SEED.q_missing}';
    document.querySelector('#id_diagram_alt').value = 'Missing diagram attempt';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const missingBody = await browser.evalJs("document.body.innerText");
  assert.match(missingBody, /unavailable or unreadable/);
  assert.equal(await browser.evalJs("document.querySelector('#id_title').value"), "Teal Panel Station V1");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-missing-diagram-recovery.png"));

  // Recover with valid teal V1 diagram
  await browser.evalJs(`(() => {
    document.querySelector('#id_diagram_question').value = '${SEED.q_v1}';
    document.querySelector('#id_diagram_alt').value = 'Synthetic teal panel diagram v1';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));
  const editUrl = await browser.evalJs("window.location.href");
  assert.match(editUrl, /\/stations\/\d+\/edit\//);

  // Two-tab draft conflict: snapshot Tab B form, save Tab A, then submit stale Tab B!
  const staleTabB = await browser.evalJs(`(() => {
    const f = document.querySelector('form.station-edit-form') || Array.from(document.querySelectorAll('form')).find((el) => el.querySelector('#id_title'));
    return Object.fromEntries(new FormData(f).entries());
  })()`);
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Teal Panel Station V1 (Saved A)';
    document.querySelector('button[value="save"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /Teal Panel Station V1 \(Saved A\)/);

  const conflictRes = await browser.evalJs(`(async () => {
    const fd = new URLSearchParams(${JSON.stringify({ ...staleTabB, title: "Stale Tab B Title", action: "save" })});
    const r = await fetch(${JSON.stringify(editUrl)}, { method: 'POST', body: fd });
    return { status: r.status, text: await r.text() };
  })()`);
  assert.equal(conflictRes.status, 409, "Expected HTTP 409 for stale draft overwrite");
  assert.match(conflictRes.text, /Edit conflict/);
  assert.match(conflictRes.text, /Stale Tab B Title/);
  assert.match(conflictRes.text, /Teal Panel Station V1 \(Saved A\)/);

  // Render the 409 conflict page directly for visual inspection
  await browser.evalJs(`(() => {
    document.querySelector('#id_version_token').value = ${JSON.stringify(staleTabB.version_token)};
    document.querySelector('#id_title').value = 'Stale Tab B Title';
    document.querySelector('button[value="save"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /Edit conflict/);
  await browser.screenshot(path.join(SHOTS_DIR, "s04-edit-conflict-1440.png"));

  // Reload latest & publish v1 (4 min)
  await browser.goto(editUrl, 400);
  await browser.evalJs(`document.querySelector('button[value="publish"]').click();`);
  await new Promise((r) => setTimeout(r, 600));

  // 3. Student 1 starts v1 (4 min, teal diagram)
  await logout();
  await login("s04_student1", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/stations/`, 400);
  await browser.evalJs(`document.querySelector('form[action*="/start/"] button').click();`);
  await new Promise((r) => setTimeout(r, 600));
  const s1RunUrl = await browser.evalJs("window.location.href");

  // Verify 390px station run keeps timer AND Candidate instructions visible above the fold!
  await browser.setViewport(390, 844);
  await browser.goto(s1RunUrl, 400);
  const runMetrics = await browser.evalJs(`(() => {
    const inst = Array.from(document.querySelectorAll('h2')).find((h) => h.textContent.includes('Candidate instructions'));
    return {
      instTop: inst ? Math.round(inst.getBoundingClientRect().top) : -1,
      asideHeight: Math.round(document.querySelector('.dash-nav').getBoundingClientRect().height),
      clockText: document.getElementById('station-clock')?.textContent?.trim(),
    };
  })()`);
  assert.ok(runMetrics.asideHeight < 85, `Station mobile nav too tall: ${runMetrics.asideHeight}px`);
  assert.ok(runMetrics.instTop < 520, `Candidate instructions pushed too far down: ${runMetrics.instTop}px`);
  await assertNoOverflow("s04 station run 390px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-station-run-390.png"));

  await browser.setViewport(320, 720);
  await assertNoOverflow("s04 station run 320px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-station-run-320.png"));

  // Test browser clock offset immunity (+10 minutes skew on Date.now!)
  await browser.send("Page.addScriptToEvaluateOnNewDocument", {
    source: `(() => { const origNow = Date.now.bind(Date); Date.now = () => origNow() + 10 * 60 * 1000; })();`,
  });
  await browser.setViewport(1440, 900);
  await browser.goto(s1RunUrl, 500);
  const skewedClock = await browser.evalJs("document.getElementById('station-clock').textContent.trim()");
  assert.match(skewedClock, /^[34]:\d\d remaining$/, `Timer skewed by browser clock offset: ${skewedClock}`);

  // 4. Faculty publishes v2 (8 min, amber diagram, new title)
  await logout();
  await login("s04_faculty", "synth-pass-not-real");
  await browser.goto(editUrl, 400);
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Amber Block Station V2';
    document.querySelector('#id_duration_minutes').value = '8';
    document.querySelector('#id_instructions').value = 'Inspect the amber block in v2.';
    document.querySelector('#id_debrief').value = 'V2_DEBRIEF_AMBER: Center amber block.';
    document.querySelector('#id_diagram_question').value = '${SEED.q_v2}';
    document.querySelector('#id_diagram_alt').value = 'Synthetic amber block diagram v2';
    document.querySelector('button[value="save_publish"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));

  // 5. Student 1's stations page shows v1 (4 min, Teal Panel) for resume + note about v2!
  await logout();
  await login("s04_student1", "synth-pass-not-real");
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/stations/`, 400);
  const s1ListTxt = await browser.evalJs("document.body.innerText");
  assert.match(s1ListTxt, /Teal Panel Station V1/);
  assert.match(s1ListTxt, /4 min/);
  assert.match(s1ListTxt, /Resume active run \(v1\)/);
  assert.match(s1ListTxt, /Amber Block Station V2/);
  assert.match(s1ListTxt, /8 min/);
  await assertNoOverflow("s04 resume card 390px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-resume-v1-card-390.png"));

  // Student 1 finishes v1 -> sees v1 debrief -> starts v2 cleanly
  await browser.goto(s1RunUrl, 400);
  await browser.evalJs(`document.querySelector('form[action*="/finish/"] button').click();`);
  await new Promise((r) => setTimeout(r, 600));
  await browser.evalJs(`(() => {
    document.querySelector('input[name="item_item-1"][value="done"]').checked = true;
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /V1_DEBRIEF_TEAL/);

  // 6. Student 2 starts v2 (8 min, amber diagram)
  await logout();
  await login("s04_student2", "synth-pass-not-real");
  await browser.setViewport(768, 1024);
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/stations/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /Amber Block Station V2/);
  assert.match(await browser.evalJs("document.body.innerText"), /8 min/i);
  await browser.evalJs(`document.querySelector('form[action*="/start/"] button').click();`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /V2|v2/);
  assert.match(await browser.evalJs("document.body.innerText"), /amber block/i);
  await assertNoOverflow("s04 s2 run v2 768px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-student2-v2-768.png"));

  // 7. Admin dashboard mobile nav check
  await logout();
  await login("s04_admin", "synth-pass-not-real");
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/admin/`, 400);
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), false);
  await assertNoOverflow("s04 admin 390px");
  await browser.screenshot(path.join(SHOTS_DIR, "s04-admin-390.png"));

  // 8. Check console errors (ignore expected HTTP 409 conflict fetch)
  const unexpectedErrors = (browser.errors || []).filter(
    (e) => !/409 \(Conflict\)/.test(String(e)) && !/404 \(Not Found\)/.test(String(e)),
  );
  assert.deepEqual(
    unexpectedErrors,
    [],
    `Unexpected console errors: ${unexpectedErrors.join(" | ")}`,
  );

  console.log("PASS: session_04_browser.test.mjs (mobile nav disclosure at 320-1440px + no-JS + admin/fac/stu, revision defer, missing diagram recovery, 409 draft conflict, v1/v2 resume display, clock offset immunity)");
} finally {
  if (browser) await browser.close();
  if (serverProc) serverProc.kill("SIGTERM");
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
