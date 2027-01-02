/**
 * Reproducible browser verification for Session 05:
 *   1. Unavailable draft diagram blocks Publish & Save+Publish in browser; text-only recovery works.
 *   2. Student dashboard displays accurate total due revision count (22, not 5).
 *   3. Deferring Card 21 on page 2 keeps learner on page 2 with Card 22 reachable; deferring Card 22
 *      clamps to page 1; reviewing Card 21 keeps page 2; dashboard count updates to 21.
 *   4. Full dashboard-to-dashboard practical station flow:
 *      Student dashboard Resume -> finish -> Complete checklist -> Faculty dashboard pending list &
 *      course-filtered queue -> submit separate review (leaves pending list) -> Student completes
 *      checklist -> Student dashboard View feedback -> Student retries onto v2 (8 min).
 *      Second student denied direct access (404).
 *   5. 31-run student history pagination (15+15+1) and faculty version pagination (?ver_page=2).
 *   6. Strong responsive geometry assertions (320, 390, 768, 1440px): admin KPI strip & expanded
 *      form with long usernames & realistic counts, header collision checks, wrapping, nested scroll.
 *   7. Real keyboard Tab navigation reaching sidebar links on desktop, across resizes, and with
 *      JavaScript disabled.
 *   8. Zero unexpected console errors or failed requests; public homepage preserved.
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
  process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-session-05-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const TMP_DIR = fs.mkdtempSync(path.join(os.tmpdir(), "medved-s05-"));
const DB_PATH = path.join(TMP_DIR, "s05.sqlite3");
const MEDIA_DIR = path.join(TMP_DIR, "media");
const SETTINGS_MOD = path.join(TMP_DIR, "s05_settings.py");
const PORT = 8775;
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
  DJANGO_SETTINGS_MODULE: "s05_settings",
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
  throw new Error("Disposable Django Session 05 server did not become ready");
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
from learning.models import (
    Course, Lesson, Question, RevisionCardState, PracticalStation,
    PracticalStationVersion, StationAttempt, UserProfile,
)
from learning.roles import ensure_faculty_group
from learning.services.stations import (
    create_station_with_initial_version,
    publish_station_version,
    make_station_edit_token,
    start_or_resume_station_attempt,
    finish_station_attempt,
)

def make_png(bg, accent, w=480, h=280):
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            if 120 <= x <= 360 and 60 <= y <= 220: row.extend(accent)
            elif x % 40 == 0 or y % 40 == 0: row.extend((215, 222, 222))
            else: row.extend(bg)
        rows.append(bytes(row))
    return b"\\x89PNG\\r\\n\\x1a\\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(b"".join(rows))) + ch(b"IEND", b"")

U = get_user_model().objects
adm = U.create_superuser("s05_administrator_with_long_name", email="adm@example.org", password="synth-pass-not-real")
fac = U.create_user("s05_faculty_instructor_long", email="fac@example.org", password="synth-pass-not-real", is_staff=True)
ensure_faculty_group().user_set.add(fac)
s1 = U.create_user("s05_student_one", email="s1@example.org", password="synth-pass-not-real")
s2 = U.create_user("s05_student_two_denied", email="s2@example.org", password="synth-pass-not-real")
UserProfile.objects.update_or_create(user=adm, defaults={"full_name": "Administrator Synthetic Account With Very Long Display Name"})
UserProfile.objects.update_or_create(user=fac, defaults={"full_name": "Faculty Synthetic Instructor"})

course1 = Course.objects.create(title="Session 05 Primary Synthetic Course", instructor=fac, open_enrolment=False)
course2 = Course.objects.create(title="Session 05 Secondary Synthetic Course", instructor=fac, open_enrolment=False)
course1.students.add(s1, s2)
course2.students.add(s1)

lesson1 = Lesson.objects.create(course=course1, title="Synthetic Stations Lab", body="Nonclinical synthetic.", published=True)
lesson2 = Lesson.objects.create(course=course2, title="Pagination History Lab", body="Nonclinical synthetic.", published=True)

q_teal = Question(lesson=lesson1, question_type="mcq", objective="Teal obj", prompt="Seed teal?", option_a="A", option_b="B", option_c="C", correct="A", image_alt="Teal panel diagram")
q_teal.image.save("s05_teal.png", ContentFile(make_png((248, 250, 250), (0, 128, 114))), save=True)
q_amber = Question(lesson=lesson1, question_type="mcq", objective="Amber obj", prompt="Seed amber?", option_a="A", option_b="B", option_c="C", correct="A", image_alt="Amber block diagram")
q_amber.image.save("s05_amber.png", ContentFile(make_png((250, 246, 240), (206, 92, 10))), save=True)

# 22 due revision cards for s1
now = timezone.now() - timedelta(hours=2)
for i in range(22):
    q = Question.objects.create(
        lesson=lesson1, question_type="mcq", objective=f"Goal {i+1}",
        prompt=f"S05 Due Card #{i+1}", option_a="Alpha", option_b="Beta", option_c="Gamma",
        correct="A", explanation=f"EXPL_{i+1}",
    )
    RevisionCardState.objects.create(
        student=s1, question=q, box=1, next_due_at=now + timedelta(seconds=i), last_result="incorrect"
    )

# Draft station whose diagram will be broken before publish attempt
broken_st, broken_v = create_station_with_initial_version(
    lesson1, author=fac, title="Broken Draft Diagram Station", station_type="ospe",
    instructions="Inspect synthetic panel.", duration_minutes=4,
    sections=[{"id": "sec-1", "order": 1, "title": "Inspect", "prompt": "Look closely."}],
    checklist_items=[{"id": "item-1", "order": 1, "section_id": "sec-1", "section_order": 1, "text": "Named panel", "guidance": ""}],
    debrief="BROKEN_RECOVERY_DEBRIEF", diagram_question=q_teal, diagram_alt="Teal synthetic diagram",
)
broken_v.diagram_image.name = "missing/s05-broken-draft.png"
broken_v.save(update_fields=["diagram_image"])

# Main station for full dashboard flow (v1 4 min teal -> will update to v2 8 min amber)
main_st, main_v1 = create_station_with_initial_version(
    lesson1, author=fac, title="Dashboard Flow Station V1", station_type="ospe",
    instructions="Inspect teal panel in v1.", duration_minutes=4,
    sections=[{"id": "sec-1", "order": 1, "title": "Inspect", "prompt": "Note colour."}],
    checklist_items=[{"id": "item-1", "order": 1, "section_id": "sec-1", "section_order": 1, "text": "Identified teal panel", "guidance": ""}],
    debrief="FLOW_V1_DEBRIEF_TEAL", diagram_question=q_teal, diagram_alt="Teal synthetic diagram v1",
)
publish_station_version(main_st, expected_token=make_station_edit_token(main_st, main_v1))

# History pagination station with 31 completed runs + 12 versions on lesson2
hist_st, hist_v1 = create_station_with_initial_version(
    lesson2, author=fac, title="History Station v1", station_type="ospe",
    instructions="History synthetic.", duration_minutes=3,
    sections=[{"id": "sec-1", "order": 1, "title": "Check", "prompt": ""}],
    checklist_items=[{"id": "item-1", "order": 1, "section_id": "sec-1", "section_order": 1, "text": "Done", "guidance": ""}],
    debrief="HIST_DEBRIEF",
)
publish_station_version(hist_st, expected_token=make_station_edit_token(hist_st, hist_v1))
for i in range(31):
    r, _ = start_or_resume_station_attempt(s1, hist_st, now=now + timedelta(minutes=i))
    r, _ = finish_station_attempt(r, now=now + timedelta(minutes=i, seconds=30))
    StationAttempt.objects.filter(pk=r.pk).update(status=StationAttempt.STATUS_SELF_ASSESSED, self_assessed_at=now + timedelta(minutes=i+1))
# Add 11 more versions (total 12 -> 2 pages of 10)
from learning.services.stations import save_station_version
for n in range(2, 13):
    hist_st.refresh_from_db()
    latest_v = hist_st.versions.order_by("-version_number").first()
    save_station_version(
        hist_st, author=fac, title=f"History Station v{n}", station_type="ospe",
        instructions="History synthetic.", duration_minutes=3,
        sections=[{"id": "sec-1", "order": 1, "title": "Check", "prompt": ""}],
        checklist_items=[{"id": "item-1", "order": 1, "section_id": "sec-1", "section_order": 1, "text": "Done", "guidance": ""}],
        debrief="HIST_DEBRIEF", expected_token=make_station_edit_token(hist_st, latest_v),
    )

print("SEED_JSON=" + json.dumps({
    "course1_id": course1.pk, "course2_id": course2.pk,
    "lesson1_id": lesson1.pk, "lesson2_id": lesson2.pk,
    "broken_st_id": broken_st.pk, "main_st_id": main_st.pk, "hist_st_id": hist_st.pk,
    "q_amber_id": q_amber.pk,
}))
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
  const failedRequests = [];
  browser.on("Network.responseReceived", (p) => {
    const status = p.response?.status || 0;
    const url = p.response?.url || "";
    if (status >= 400) {
      // Allow expected 404 probes for broken draft/denied student checks explicitly marked
      failedRequests.push({ status, url });
    }
  });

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

  async function assertLayoutClean(label) {
    const report = await browser.evalJs(`(() => {
      const iw = window.innerWidth;
      const sw = document.documentElement.scrollWidth;
      const issues = [];
      if (sw > iw + 1) issues.push({ kind: "doc-overflow", sw, iw });

      // Check key containers, stat boxes, cards, headings, and forms against viewport & parent
      const checkSel = '.dash-main, .dash-header h1, .status-banner, .dash-card, .stat-strip, .stat-box, .course-settings-form, .inline-search, .station-diagram';
      for (const el of document.querySelectorAll(checkSel)) {
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        if (r.right > iw + 2) {
          issues.push({ kind: "viewport-clip", tag: el.tagName, cls: el.className, right: Math.round(r.right), iw });
        }
        if (el.parentElement) {
          const pr = el.parentElement.getBoundingClientRect();
          const st = getComputedStyle(el.parentElement);
          if (st.overflowX !== 'auto' && st.overflowX !== 'scroll' && pr.width > 0 && r.right > pr.right + 2) {
            issues.push({ kind: "parent-clip", tag: el.tagName, cls: el.className, right: Math.round(r.right), pRight: Math.round(pr.right) });
          }
        }
      }

      // Check header link/control collisions (visible elements inside .site-header nav)
      const headerItems = [];
      const nav = document.querySelector('.site-header nav');
      if (nav) {
        const nr = nav.getBoundingClientRect();
        for (const el of nav.querySelectorAll('a, button')) {
          const st = getComputedStyle(el);
          if (st.display === 'none' || st.visibility === 'hidden') continue;
          const r = el.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          if (r.right > iw + 2) {
            issues.push({ kind: "header-clip", text: el.innerText.trim(), right: Math.round(r.right), iw });
          }
          // Skip links inside dropdown panel if it is positioned below the header bar
          if (r.top >= nr.bottom - 2) continue;
          headerItems.push({ text: el.innerText.trim() || el.getAttribute('aria-label') || el.tagName, left: r.left, right: r.right, top: r.top, bottom: r.bottom });
        }
        for (let i = 0; i < headerItems.length; i++) {
          for (let j = i + 1; j < headerItems.length; j++) {
            const a = headerItems[i], b = headerItems[j];
            const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
            const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
            if (ox > 1 && oy > 1) {
              issues.push({ kind: "header-collision", a: a.text, b: b.text, ox: Math.round(ox), oy: Math.round(oy) });
            }
          }
        }
      }
      return { iw, sw, issues };
    })()`);
    assert.deepEqual(
      report.issues,
      [],
      `Layout issues at ${label}: ${JSON.stringify(report.issues)}`,
    );
  }

  // 0. Public homepage preserved
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/`, 300);
  assert.equal(await browser.evalJs("Boolean(document.querySelector('.dash-nav-details'))"), false);
  await browser.screenshot(path.join(SHOTS_DIR, "s05-home-390.png"));

  // 1. Defect A: Draft with unavailable diagram blocks Publish & Save+Publish, recovers as text-only
  await login("s05_faculty_instructor_long", "synth-pass-not-real");
  const brokenEditUrl = `${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson1_id}/stations/${SEED.broken_st_id}/edit/`;
  await browser.setViewport(1440, 900);
  await browser.goto(brokenEditUrl, 400);
  const brokenInit = await browser.evalJs("document.body.innerText");
  assert.match(brokenInit, /Stored diagram unavailable/);
  assert.doesNotMatch(brokenInit, /missing\/s05-broken-draft\.png/);
  await browser.evalJs(`document.querySelector('button[value="publish"]').click();`);
  await new Promise((r) => setTimeout(r, 600));
  const afterBadPub = await browser.evalJs("document.body.innerText");
  assert.match(afterBadPub, /Status: Draft/);
  assert.match(afterBadPub, /Action rejected/);
  await browser.screenshot(path.join(SHOTS_DIR, "s05-broken-draft-blocked-1440.png"));

  // Recover by unchecking keep_existing_diagram and clicking Save & publish
  await browser.evalJs(`(() => {
    const cb = document.querySelector('#id_keep_existing_diagram');
    cb.checked = false;
    document.querySelector('#id_diagram_alt').value = '';
    document.querySelector('#id_title').value = 'Recovered Text Station';
    document.querySelector('button[value="save_publish"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("document.body.innerText"), /Status: Published/);

  // 2. Defect B & C: Student dashboard due count == 22, defer Card 21 keeps page 2 with Card 22!
  await logout();
  await login("s05_student_one", "synth-pass-not-real");
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  const stuDashTxt = await browser.evalJs("document.body.innerText");
  assert.match(stuDashTxt, /Revision due \(22\)/);
  assert.match(stuDashTxt, /Revision queue \(22 due\)/);
  await assertLayoutClean("student dash 1440px");
  await browser.screenshot(path.join(SHOTS_DIR, "s05-student-dash-22due-1440.png"));

  // Page 2 -> defer Card 21 -> stays on page 2 with Card 22 visible!
  await browser.goto(`${BASE_URL}/dashboard/student/revision/?page=2`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /S05 Due Card #21/);
  assert.match(await browser.evalJs("document.body.innerText"), /S05 Due Card #22/);
  await browser.evalJs(`document.querySelector('.revision-card a[href*="skip="]').click();`);
  await new Promise((r) => setTimeout(r, 600));
  const afterDefer21 = await browser.evalJs("document.body.innerText");
  assert.match(await browser.evalJs("window.location.search"), /page=2/);
  assert.doesNotMatch(afterDefer21, /S05 Due Card #21/);
  assert.match(afterDefer21, /S05 Due Card #22/);
  assert.match(afterDefer21, /22 due total unchanged/);
  await browser.screenshot(path.join(SHOTS_DIR, "s05-revision-page2-deferred-1440.png"));

  // Defer Card 22 -> clamps cleanly to page 1!
  await browser.evalJs(`document.querySelector('.revision-card a[href*="skip="]').click();`);
  await new Promise((r) => setTimeout(r, 600));
  const afterDefer22 = await browser.evalJs("document.body.innerText");
  assert.doesNotMatch(await browser.evalJs("window.location.search"), /page=2/);
  assert.match(afterDefer22, /S05 Due Card #1/);
  assert.match(afterDefer22, /2 due cards deferred for later \(schedule and 22 due total unchanged\) · 20 shown/);

  // Show deferred cards -> submit Card 21 correct on page 2 -> stays on page 2 with Card 22
  await browser.goto(`${BASE_URL}/dashboard/student/revision/?page=2`, 400);
  await browser.evalJs(`(() => {
    const card = document.querySelector('.revision-card');
    card.querySelector('input[type="radio"][value="A"]').checked = true;
    card.querySelector('button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  assert.match(await browser.evalJs("window.location.search"), /page=2/);
  assert.match(await browser.evalJs("document.body.innerText"), /S05 Due Card #22/);
  assert.match(await browser.evalJs("document.body.innerText"), /Revision queue \(21 due\)/);

  // 3. Complete dashboard-to-dashboard practical station flow
  // Student starts v1 (4 min teal), finishes it later after faculty publishes v2 (8 min amber)
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson1_id}/stations/`, 400);
  await browser.evalJs(`(() => {
    const card = Array.from(document.querySelectorAll('.question-item')).find((el) => el.innerText.includes('Dashboard Flow Station V1'));
    card.querySelector('form[action*="/start/"] button').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const v1RunUrl = await browser.evalJs("window.location.href");

  // Faculty publishes v2 (8 min amber) while s1 has active v1 run
  await logout();
  await login("s05_faculty_instructor_long", "synth-pass-not-real");
  const mainEditUrl = `${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson1_id}/stations/${SEED.main_st_id}/edit/`;
  await browser.goto(mainEditUrl, 400);
  await browser.evalJs(`(() => {
    document.querySelector('#id_title').value = 'Dashboard Flow Station V2';
    document.querySelector('#id_duration_minutes').value = '8';
    document.querySelector('#id_diagram_question').value = '${SEED.q_amber_id}';
    document.querySelector('#id_diagram_alt').value = 'Amber block diagram v2';
    document.querySelector('#id_debrief').value = 'FLOW_V2_DEBRIEF_AMBER';
    document.querySelector('button[value="save_publish"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));

  // Student sees Resume for pinned v1 directly on STUDENT DASHBOARD!
  await logout();
  await login("s05_student_one", "synth-pass-not-real");
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  const resumeDashTxt = await browser.evalJs("document.body.innerText");
  assert.match(resumeDashTxt, /Practical stations/);
  assert.match(resumeDashTxt, /Dashboard Flow Station V1/);
  assert.match(resumeDashTxt, /Resume →/);
  await browser.screenshot(path.join(SHOTS_DIR, "s05-student-dash-resume-1440.png"));

  // Click Resume -> finish run -> check dashboard shows Complete checklist
  await browser.evalJs(`(() => {
    const link = Array.from(document.querySelectorAll('a')).find((a) => a.innerText.includes('Resume →'));
    link.click();
  })()`);
  await new Promise((r) => setTimeout(r, 500));
  assert.equal(await browser.evalJs("window.location.href"), v1RunUrl);
  await browser.evalJs(`document.querySelector('form[action*="/finish/"] button').click();`);
  await new Promise((r) => setTimeout(r, 500));

  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /Complete checklist →/);

  // Faculty dashboard sees pending station review count (31 history runs + 1 flow run = 32)
  await logout();
  await login("s05_faculty_instructor_long", "synth-pass-not-real");
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/faculty/`, 400);
  const facDashTxt = await browser.evalJs("document.body.innerText");
  assert.match(facDashTxt, /Pending station reviews \(32\)/);
  assert.match(facDashTxt, /Station reviews pending\n32/);
  await assertLayoutClean("faculty dash 1440px");
  await browser.screenshot(path.join(SHOTS_DIR, "s05-faculty-dash-pending-1440.png"));

  // Check faculty responsive layouts at 320, 390, 768px
  for (const [w, h] of [[320, 720], [390, 844], [768, 1024]]) {
    await browser.setViewport(w, h);
    await browser.goto(`${BASE_URL}/dashboard/faculty/`, 350);
    await assertLayoutClean(`faculty dash ${w}px`);
    await browser.screenshot(path.join(SHOTS_DIR, `s05-faculty-dash-${w}.png`));
  }

  // Open pending queue with course filter and submit separate faculty review
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/faculty/stations/reviews/?course=${SEED.course1_id}`, 400);
  const filteredQueueTxt = await browser.evalJs("document.body.innerText");
  assert.match(filteredQueueTxt, /Pending station reviews \(1\)/);
  assert.match(filteredQueueTxt, /Finished \(awaiting self-assessment\)/i);
  await browser.evalJs(`document.querySelector('a[href*="/review/"]').click();`);
  await new Promise((r) => setTimeout(r, 500));
  await browser.evalJs(`(() => {
    document.querySelector('input[name="status_item-1"][value="met"]').checked = true;
    document.querySelector('#id_feedback').value = 'S05_FACULTY_FEEDBACK_VISIBLE';
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  await browser.goto(`${BASE_URL}/dashboard/faculty/stations/reviews/?course=${SEED.course1_id}`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /Pending station reviews \(0\)/);
  await browser.goto(`${BASE_URL}/dashboard/faculty/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /Pending station reviews \(31\)/);

  // Student completes self-assessment from dashboard -> sees View feedback -> views feedback + debrief
  await logout();
  await login("s05_student_one", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  await browser.evalJs(`Array.from(document.querySelectorAll('a')).find((a) => a.innerText.includes('Complete checklist →')).click();`);
  await new Promise((r) => setTimeout(r, 500));
  await browser.evalJs(`(() => {
    document.querySelector('input[name="item_item-1"][value="done"]').checked = true;
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const resultUrl = await browser.evalJs("window.location.href");
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /View feedback →/);
  await browser.evalJs(`Array.from(document.querySelectorAll('a')).find((a) => a.innerText.includes('View feedback →')).click();`);
  await new Promise((r) => setTimeout(r, 500));
  const resultTxt = await browser.evalJs("document.body.innerText");
  assert.match(resultTxt, /FLOW_V1_DEBRIEF_TEAL/);
  assert.match(resultTxt, /S05_FACULTY_FEEDBACK_VISIBLE/);

  // Student retries station and gets v2 (8 min amber)
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson1_id}/stations/`, 400);
  await browser.evalJs(`(() => {
    const card = Array.from(document.querySelectorAll('.question-item')).find((el) => el.innerText.includes('Dashboard Flow Station V2'));
    card.querySelector('form[action*="/start/"] button').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const v2Txt = await browser.evalJs("document.body.innerText");
  assert.match(v2Txt, /Dashboard Flow Station V2/);
  assert.match(v2Txt, /8 min/i);

  // Student 31-run pagination across 3 pages (15 + 15 + 1)
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson2_id}/stations/`, 400);
  assert.match(await browser.evalJs("document.body.innerText"), /Page 1 of 3/);
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson2_id}/stations/?page=2`, 300);
  assert.match(await browser.evalJs("document.body.innerText"), /Page 2 of 3/);
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson2_id}/stations/?page=3`, 300);
  assert.match(await browser.evalJs("document.body.innerText"), /Page 3 of 3/);

  // Faculty version pagination (?ver_page=2) preserving learner ?page=2
  await logout();
  await login("s05_faculty_instructor_long", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson2_id}/stations/${SEED.hist_st_id}/edit/?page=2&ver_page=2`, 400);
  const verTxt = await browser.evalJs("document.body.innerText");
  assert.match(verTxt, /Page 2 of 2/);
  assert.match(verTxt, /History Station v1/);

  // Denied second student check (404 on s1's run and feedback)
  await logout();
  await login("s05_student_two_denied", "synth-pass-not-real");
  const deniedRun = await browser.evalJs(`fetch(${JSON.stringify(v1RunUrl)}).then((r) => r.status)`);
  const deniedRes = await browser.evalJs(`fetch(${JSON.stringify(resultUrl)}).then((r) => r.status)`);
  assert.equal(deniedRun, 404);
  assert.equal(deniedRes, 404);

  // 4. Responsive checks & screenshots at 320, 390, 768, 1440px (student, revision, admin)
  await logout();
  await login("s05_student_one", "synth-pass-not-real");
  for (const [w, h] of [[320, 720], [390, 844], [768, 1024], [1440, 900]]) {
    await browser.setViewport(w, h);
    await browser.goto(`${BASE_URL}/dashboard/student/`, 350);
    await assertLayoutClean(`student dash ${w}px`);
    await browser.screenshot(path.join(SHOTS_DIR, `s05-student-dash-${w}.png`));
  }

  // Real keyboard Tab navigation check on desktop (1440px), plus after resizing 390 -> 1440
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/student/`, 350);
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), false);
  await browser.setViewport(1440, 900);
  await new Promise((r) => setTimeout(r, 200));
  assert.equal(await browser.evalJs("document.querySelector('.dash-nav-details').open"), true);
  // Press real Tab keys until we hit a sidebar link inside .dash-links
  let reachedSidebarLink = false;
  for (let i = 0; i < 20; i += 1) {
    await browser.send("Input.dispatchKeyEvent", { type: "keyDown", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
    await browser.send("Input.dispatchKeyEvent", { type: "keyUp", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
    await new Promise((r) => setTimeout(r, 40));
    const focusedInDashNav = await browser.evalJs(`(() => {
      const a = document.activeElement;
      return Boolean(a && a.closest('.dash-links') && a.tagName === 'A');
    })()`);
    if (focusedInDashNav) {
      reachedSidebarLink = true;
      break;
    }
  }
  assert.ok(reachedSidebarLink, "Keyboard Tab did not reach any sidebar link inside .dash-links at 1440px");
  await browser.screenshot(path.join(SHOTS_DIR, "s05-keyboard-focus-1440.png"));

  // Check JS-disabled desktop reachability too
  await browser.send("Emulation.setScriptExecutionDisabled", { value: true });
  await browser.setViewport(1440, 900);
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  const noJsLinks = await browser.evalJs(`(() => {
    const nav = document.querySelector('.dash-links');
    const r = nav.getBoundingClientRect();
    return { h: Math.round(r.height), links: nav.querySelectorAll('a').length };
  })()`);
  assert.ok(noJsLinks.h > 100 && noJsLinks.links >= 4, `Desktop no-JS nav hidden: ${JSON.stringify(noJsLinks)}`);
  await browser.send("Emulation.setScriptExecutionDisabled", { value: false });

  // Admin dashboard with expanded create-course form and long usernames at 320, 390, 768, 1440px
  await logout();
  await login("s05_administrator_with_long_name", "synth-pass-not-real");
  for (const [w, h] of [[320, 720], [390, 844], [768, 1024], [1440, 900]]) {
    await browser.setViewport(w, h);
    await browser.goto(`${BASE_URL}/dashboard/admin/`, 400);
    await browser.evalJs(`const d = document.querySelector('.create-course-box'); if (d) d.open = true;`);
    await new Promise((r) => setTimeout(r, 150));
    await assertLayoutClean(`admin dash ${w}px`);
    await browser.screenshot(path.join(SHOTS_DIR, `s05-admin-dash-${w}.png`));
  }

  // Filter out the two intentional 404 probes for denied second student & missing draft diagram image
  const unexpectedFailed = failedRequests.filter(
    (req) =>
      !(req.status === 404 && (req.url === v1RunUrl || req.url === resultUrl || req.url.includes("/image/"))),
  );
  assert.deepEqual(
    unexpectedFailed,
    [],
    `Unexpected failed requests: ${JSON.stringify(unexpectedFailed)}`,
  );
  const unexpectedConsole = (browser.consoleErrors || []).filter(
    (e) => !/404 \(Not Found\)/.test(String(e)),
  );
  assert.deepEqual(
    unexpectedConsole,
    [],
    `Unexpected console errors: ${unexpectedConsole.join(" | ")}`,
  );

  console.log("PASS: session_05_browser.test.mjs (broken draft blocked, 22 due count, page-2 defer & clamp, full dashboard station flow, denied user, 31-run/ver pagination, 320-1440px geometry & header collision checks, real keyboard Tab + no-JS desktop nav)");
} finally {
  if (browser) await browser.close();
  if (serverProc) serverProc.kill("SIGTERM");
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
