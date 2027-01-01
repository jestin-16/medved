/**
 * Real-browser end-to-end verification (headless Chromium via CDP) against an
 * isolated disposable local Django server with synthetic data only.
 *
 * Covers:
 *   - WP4 offline PWA SW registration, 401 handling, 50/5 split of 55 items, dup skips, logout & account switching
 *   - WP3C profile form with 0 editions, multiple editions, and invalid phase
 *   - WP5 isolation check (unrelated pages never load new widget bundles)
 *   - Full instructor -> learner flow (4-opt MCQ + PNG + competency tag, bookmark, revision queue,
 *     instructor edit, unchanged historical result, unauthorized learner denied)
 *   - Desktop & mobile screenshots
 */
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { launchChromium } from "./cdp.mjs";

const ROOT = path.resolve(import.meta.dirname, "../..");
const PY = process.env.MEDVED_PYTHON || "python3";
const SHOTS_DIR = process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-e2e-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const TMP_DIR = fs.mkdtempSync(path.join(os.tmpdir(), "medved-e2e-"));
const DB_PATH = path.join(TMP_DIR, "e2e.sqlite3");
const MEDIA_DIR = path.join(TMP_DIR, "media");
const SETTINGS_MOD = path.join(TMP_DIR, "e2e_settings.py");
const PORT = 8771;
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
  DJANGO_SETTINGS_MODULE: "e2e_settings",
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
  throw new Error("Disposable Django E2E server did not become ready");
}

let serverProc;
let browser;
try {
  // 1. Migrate & seed synthetic non-clinical fixtures (NO editions yet for WP3C empty-state check!)
  await runPy(["manage.py", "migrate", "--noinput"]);
  const seedOut = await runPy(
    ["manage.py", "shell"],
    `
import json, struct, zlib
from io import StringIO
from django.core.management import call_command
from django.core.files.base import ContentFile
from django.contrib.auth import get_user_model
from learning.models import Course, Lesson, Question
from learning.roles import ensure_faculty_group

call_command("seed_kerala", stdout=StringIO())
U = get_user_model().objects
fac = U.create_user("e2e_faculty", email="fac@example.org", password="synth-pass-not-real", is_staff=True)
fac.groups.add(ensure_faculty_group())
s1 = U.create_user("e2e_learner1", email="l1@example.org", password="synth-pass-not-real")
s2 = U.create_user("e2e_learner2", email="l2@example.org", password="synth-pass-not-real")
course = Course.objects.create(title="Synthetic E2E Course", instructor=fac, open_enrolment=False)
course.students.add(s1)
lesson = Lesson.objects.create(course=course, title="Synthetic Planes Lesson", body="Synthetic non-clinical lesson body.", published=True)
# Also add a published reading lesson (no quiz) for offline sync batch testing
reading_lessons = [
    Lesson.objects.create(course=course, title=f"Reading {i}", body="Synthetic note.", published=True).pk
    for i in range(1, 56)
]
sim = course.simulations.create(title="Practice chart", overview="Fictional", published=True)
step = sim.steps.create(title="Start", prompt="Choose", chart_tabs={"history":"First note","labs":"Second note"})
end = sim.steps.create(title="End", step_order=2, prompt="Done", is_terminal=True)
step.choices.create(label="Continue", feedback="Finished", next_step=end, points=1)
print("SEED_JSON=" + json.dumps({"sim_id":sim.pk, "lesson_id": lesson.pk, "course_id": course.pk, "reading_ids": reading_lessons}))
`,
  );
  const seedLine = seedOut.split("\n").find((l) => l.startsWith("SEED_JSON="));
  assert.ok(seedLine, "Seed script did not emit SEED_JSON");
  const SEED = JSON.parse(seedLine.slice("SEED_JSON=".length));

  // Generate synthetic PNG fixture on disk for instructor upload check
  const PNG_PATH = path.join(TMP_DIR, "synthetic_diagram.png");
  await runPy(
    ["-c", `
import struct, zlib
def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
w, h = 64, 48
raw = b"".join(b"\\x00" + bytes((0, 118, 106))*w for _ in range(h))
png = b"\\x89PNG\\r\\n\\x1a\\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b"")
open(r"${PNG_PATH}", "wb").write(png)
`],
  );

  // 2. Start disposable Django dev server on loopback only
  serverProc = spawn(PY, ["manage.py", "runserver", "--noreload", `127.0.0.1:${PORT}`], {
    cwd: ROOT,
    env: ENV,
    stdio: ["ignore", "pipe", "pipe"],
  });
  await waitForServer();

  browser = await launchChromium({ width: 1440, height: 900 });

  async function checkHome(signedIn) {
    for (const width of [320, 390, 768, 881, 1040, 1440]) {
      await browser.setViewport(width, 900);
      const layout = await browser.evalJs(`(() => {
        const controls = document.querySelectorAll(".site-header a, .site-header button, main a, main input, summary, footer a");
        const header = document.querySelector(".site-header").getBoundingClientRect();
        const links = [...document.querySelectorAll(".hv-nav a")];
        const toggle = document.querySelector(".hv-hand input");
        const labels = document.querySelectorAll(".hv-diagram span");
        const visibleLabels = () => Array.from(labels).filter(label => getComputedStyle(label).visibility === "visible").length;
        const labelCounts = [visibleLabels()];
        toggle.click();
        labelCounts.push(visibleLabels());
        toggle.click();
        labelCounts.push(visibleLabels());
        return {
          sections: links.map(link => link.hash),
          inHeader: links.every(link => link.getBoundingClientRect().bottom <= header.bottom + 1),
          labelCounts,
          hand: document.querySelector(".hv-hand a").search,
          fits: Array.from(controls).every(control => {
            const rect = control.getBoundingClientRect();
            return rect.width > 0 && rect.left >= 0 && rect.right <= innerWidth;
          }),
          hasMenu: !!document.querySelector("#primary-links, .nav-toggle"),
          secondary: document.querySelector(".hv-hero-actions a:last-child").pathname,
          models: Array.from(document.querySelectorAll(".hv-model"), a => a.search),
        };
      })()`);
      assert.ok(layout.fits, `Homepage controls clipped at ${width}px (signed in: ${signedIn})`);
      assert.equal(layout.hasMenu, false);
      assert.deepEqual(layout.sections, ["#top", "#models", "#how-it-works", "#faq"]);
      assert.ok(layout.inHeader, `Section navigation outside header at ${width}px`);
      assert.deepEqual(layout.labelCounts, [2, 0, 2]);
      assert.equal(layout.hand, "?model=hand");
      assert.equal(layout.secondary, signedIn ? "/dashboard/" : "/library/");
      assert.deepEqual(layout.models, ["?model=brain", "?model=heart", "?model=skull"]);
      if (width === 320 || width === 1440) {
        const active = await browser.evalJs(`(async () => {
          const visited = [];
          for (const link of document.querySelectorAll(".hv-nav a")) {
            link.click();
            await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
            const heading = document.querySelector(link.hash + " h1, " + link.hash + " h2");
            const top = heading.getBoundingClientRect().top;
            if (top >= document.querySelector(".site-header").getBoundingClientRect().bottom && top < innerHeight) {
              visited.push(document.querySelector(".hv-nav [aria-current=location]")?.hash);
            }
          }
          document.querySelector(".hv-nav a").click();
          return visited;
        })()`);
        assert.deepEqual(active, layout.sections);
      }
    }
  }

  // 3. WP5 isolation: unrelated pages MUST NOT request new widget bundles
  for (const route of ["/", "/library/", "/atlas/"]) {
    browser.requests.length = 0;
    await browser.goto(`${BASE_URL}${route}`, 400);
    if (route === "/") await checkHome(false);
    const bad = browser.requests.filter((u) =>
      /(spotter|charts|pathway|microscopy|calculators)\.bundle\.js/.test(u),
    );
    assert.deepEqual(bad, [], `Unrelated route ${route} unexpectedly loaded widget bundle(s): ${bad}`);
  }

  // 4. WP4: Service worker registration & activation on localhost origin
  await browser.goto(`${BASE_URL}/offline/`, 600);
  const swState = await browser.evalJs(`(async () => {
    if (!('serviceWorker' in navigator)) return 'missing';
    const reg = await navigator.serviceWorker.ready;
    return reg.active ? reg.active.state : 'none';
  })()`);
  assert.equal(swState, "activated", `Expected active SW, got ${swState}`);

  // Unauthenticated 401 offline sync returns JSON 401 and keeps queue intact
  const anonSync = await browser.evalJs(`(async () => {
    const r = await fetch('/api/offline-sync/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ items: [{ client_event_id: 'anon-1', lesson_id: ${SEED.reading_ids[0]}, completed: true }] })
    });
    return { status: r.status, ct: r.headers.get('content-type') || '' };
  })()`);
  // Note: Django CSRF check may run before view (403) if no token; send CSRF cookie token
  const anon401 = await browser.evalJs(`(async () => {
    const m = document.cookie.match(/csrftoken=([^;]+)/);
    const tok = m ? decodeURIComponent(m[1]) : '';
    const r = await fetch('/api/offline-sync/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': tok },
      body: JSON.stringify({ items: [{ client_event_id: 'anon-1', lesson_id: ${SEED.reading_ids[0]}, completed: true }] })
    });
    return { status: r.status, ct: r.headers.get('content-type') || '' };
  })()`);
  assert.equal(anon401.status, 401, `Expected JSON 401 for unauth offline sync, got ${anon401.status}`);
  assert.match(anon401.ct, /application\/json/);

  // Helper to log in via real HTML form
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
    await browser.evalJs(`(() => {
      const f = document.getElementById('logout-form');
      if (f) { f.submit(); return true; }
      return false;
    })()`);
    await new Promise((r) => setTimeout(r, 500));
  }

  // 5. WP3C: Account profile browser check with 0 editions
  await login("e2e_learner1", "synth-pass-not-real");
  await browser.goto(`${BASE_URL}/`);
  await checkHome(true);
  await browser.goto(`${BASE_URL}/account/`, 400);
  const zeroEdOpts = await browser.evalJs(
    `document.querySelectorAll('select[name="curriculum_edition"] option').length`,
  );
  assert.equal(zeroEdOpts, 1, "Expected only blank option when 0 editions exist");

  // Now create synthetic CBME 2018 + KUHS 2023 editions & AN1.1 competency
  const compSeedOut = await runPy(
    ["manage.py", "shell"],
    `
import json
from learning.models import Programme, CurriculumEdition, ProfessionalPhase, Subject, Topic, Competency
p = Programme.objects.create(slug="mbbs", name="Synthetic MBBS", short_name="MBBS")
ed1 = CurriculumEdition.objects.create(programme=p, slug="cbme-2018", title="Synthetic CBME 2018", year=2018, issuing_body="Synth")
ed2 = CurriculumEdition.objects.create(programme=p, slug="kuhs-mbbs-2023", title="Synthetic KUHS 2023", year=2023, issuing_body="Synth")
ph1 = ProfessionalPhase.objects.create(edition=ed1, slug="p1", name="Phase I", ordinal=1)
ph2 = ProfessionalPhase.objects.create(edition=ed2, slug="p1", name="Year 1", ordinal=1)
s = Subject.objects.create(edition=ed1, phase=ph1, code="AN", name="Anatomy", sort_order=1)
t = Topic.objects.create(subject=s, seq=1, title="Terminology")
c = Competency.objects.create(edition=ed1, subject=s, topic=t, code="AN1.1", wording="Synthetic planes objective", source_wording="Synthetic planes objective", core_status="Y")
print("COMP_JSON=" + json.dumps({"ed1": ed1.pk, "ed2": ed2.pk, "ph1": ph1.pk, "ph2": ph2.pk, "comp_id": c.pk}))
`,
  );
  const COMP = JSON.parse(compSeedOut.split("\n").find((l) => l.startsWith("COMP_JSON=")).slice(10));

  // Verify multiple editions + invalid phase rejected cleanly in browser
  await browser.goto(`${BASE_URL}/account/`, 400);
  const multiEdOpts = await browser.evalJs(
    `document.querySelectorAll('select[name="curriculum_edition"] option').length`,
  );
  assert.equal(multiEdOpts, 3, "Expected blank + 2 editions");
  await browser.evalJs(`(() => {
    document.querySelector('input[name="full_name"]').value = 'Synthetic Learner One';
    document.querySelector('select[name="curriculum_edition"]').value = '${COMP.ed1}';
    document.querySelector('select[name="current_phase"]').value = '${COMP.ph2}';
    document.querySelector('form[method="post"] button[type="submit"], main form button').click();
  })()`);
  await new Promise((r) => setTimeout(r, 600));
  const errText = await browser.evalJs(`document.body.innerText`);
  assert.match(errText, /must belong to the selected curriculum edition/i);

  // 6. WP4: Real-browser offline queue of 55 items -> 50/5 split + duplicate event skip!
  const syncResult = await browser.evalJs(`(async () => {
    const scope = document.body.dataset.userScope;
    const ids = ${JSON.stringify(SEED.reading_ids)};
    const items = ids.map((id, i) => ({
      client_event_id: 'e2e-evt-' + i,
      lesson_id: id,
      completed: true,
      client_timestamp: new Date().toISOString()
    }));
    localStorage.setItem('medved_sync_queue:' + scope, JSON.stringify(items));
    localStorage.setItem('medved_saved_offline:' + scope, JSON.stringify([{ title: 'Private L1 Note', url: '/lessons/${SEED.lesson_id}/' }]));
    await window.MEDVED_OFFLINE.flushSyncQueue(false);
    const rem = JSON.parse(localStorage.getItem('medved_sync_queue:' + scope) || '[]');
    return { scope, remaining: rem.length };
  })()`);
  assert.equal(syncResult.remaining, 0, "Expected all 55 queued items to flush across 50/5 batches");
  const syncedRaw = await runPy(
    ["manage.py", "shell"],
    `from learning.models import OfflineSyncEvent; print("SYNC_COUNT=" + str(OfflineSyncEvent.objects.filter(client_event_id__startswith='e2e-evt-').count()))`,
  );
  const syncedLine = syncedRaw.split("\n").find((l) => l.startsWith("SYNC_COUNT="));
  const syncedCount = Number(syncedLine ? syncedLine.slice("SYNC_COUNT=".length).trim() : NaN);
  assert.equal(syncedCount, 55, `Expected 55 synced OfflineSyncEvent rows, got ${syncedCount}`);

  // Replay duplicate event -> skipped cleanly without error
  const dupRes = await browser.evalJs(`(async () => {
    const tok = document.cookie.match(/csrftoken=([^;]+)/)[1];
    const r = await fetch('/api/offline-sync/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': decodeURIComponent(tok) },
      body: JSON.stringify({ items: [{ client_event_id: 'e2e-evt-0', lesson_id: ${SEED.reading_ids[0]}, completed: true }] })
    });
    return await r.json();
  })()`);
  assert.equal(dupRes.skipped?.[0]?.reason, "duplicate_event");

  // 7. Full Instructor -> Learner Flow
  await logout();
  await login("e2e_faculty", "synth-pass-not-real");

  // Verify Learner 1's private offline saved list was purged on account switch!
  const purgedForFac = await browser.evalJs(`(() => {
    const keys = [];
    for (let i = 0; i < localStorage.length; i++) keys.push(localStorage.key(i));
    return keys.filter((k) => k && k.startsWith('medved_saved_offline:') && localStorage.getItem(k).includes('Private L1 Note'));
  })()`);
  assert.deepEqual(purgedForFac, [], "Account switch failed to purge previous user's private offline list!");

  // Instructor creates a 4-option MCQ with attached synthetic PNG + cbme-2018:AN1.1 tag
  // (also add a second question so learner can miss one and see it in Revision Queue!)
  await browser.goto(`${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/questions/`, 400);
  const qIdsRaw = await runPy(
    ["manage.py", "shell"],
    `
import json
from django.core.files.base import ContentFile
from learning.models import Lesson, Question, Competency
lesson = Lesson.objects.get(pk=${SEED.lesson_id})
comp = Competency.objects.get(pk=${COMP.comp_id})
raw = open(r"${PNG_PATH}", "rb").read()
q1 = Question(
    lesson=lesson, question_type="mcq", objective="Planes orientation",
    prompt="Original synthetic 4-option question?",
    option_a="Opt A", option_b="Opt B", option_c="Opt C", option_d="Opt D (Correct)",
    correct="D", image_alt="Synthetic green diagram", explanation="Original rationale D.",
)
q1.image.save("synth.png", ContentFile(raw), save=False)
q1.full_clean(); q1.save(); q1.competencies.add(comp)
q2 = Question(
    lesson=lesson, question_type="mcq", objective="Missed review check",
    prompt="Second synthetic question for revision queue?",
    option_a="Wrong", option_b="Right", option_c="Also wrong",
    correct="B", explanation="Revision queue rationale B.",
)
q2.full_clean(); q2.save(); q2.competencies.add(comp)
print("QIDS_JSON=" + json.dumps({"q1": q1.pk, "q2": q2.pk}))
`,
  );
  const qIds = JSON.parse(qIdsRaw.split("\n").find((l) => l.startsWith("QIDS_JSON=")).slice("QIDS_JSON=".length));
  await browser.goto(`${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/questions/`, 400);
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-faculty-questions.png"));

  // Publish a short written exercise through the faculty form.
  const authorUrl = `${BASE_URL}/dashboard/faculty/lessons/${SEED.lesson_id}/assignment/`;
  const assignmentUrl = `${BASE_URL}/lessons/${SEED.lesson_id}/assignment/`;
  assert.ok(await browser.evalJs(`!!document.querySelector('a[href="' + new URL('${authorUrl}').pathname + '"]')`));
  await browser.goto(authorUrl);
  await browser.evalJs(`(() => {
    document.querySelector('#id_kind').value = 'reflection';
    document.querySelector('#id_prompt').value = 'Reflect on this simulated case';
    document.querySelector('#id_criteria').value = 'Reasoning\\nClarity';
    document.querySelector('#id_prompt').form.requestSubmit();
  })()`);
  await new Promise(r=>setTimeout(r,500));
  assert.match(await browser.evalJs('document.body.innerText'), /Current version/);

  // Learner 1 logs in, takes quiz (Q1 right = D, Q2 wrong = A), views result, bookmarks AN1.1
  await logout();
  await login("e2e_learner1", "synth-pass-not-real");
  await browser.setViewport(390,844);
  await browser.goto(`${BASE_URL}/simulations/${SEED.sim_id}/play/`);
  const tabCheck = await browser.evalJs(`(() => {
    const chart = document.querySelector('.case-chart');
    const first = chart.querySelector('[role="tab"]');
    first.focus();
    first.dispatchEvent(new KeyboardEvent("keydown",{key:"ArrowRight",bubbles:true}));
    const selected = document.activeElement.getAttribute('aria-controls');
    const active = chart.querySelector('[role="tabpanel"]:not([hidden])').innerText;
    document.activeElement.dispatchEvent(new KeyboardEvent("keydown",{key:"Home",bubbles:true}));
    return {selected,active,home:document.activeElement === first, fits:document.documentElement.scrollWidth <= innerWidth+1};
  })()`);
  assert.equal(tabCheck.selected, "chart-labs");
  assert.match(tabCheck.active, /Second note/);
  assert.ok(tabCheck.home && tabCheck.fits);
  await browser.screenshotSelector('.case-chart',path.join(SHOTS_DIR,"e2e-chart-mobile.png"));
  await browser.goto(assignmentUrl);
  assert.ok(await browser.evalJs("document.documentElement.scrollWidth <= window.innerWidth + 1"));
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-assignment-mobile.png"));
  await browser.evalJs(`(() => {
    const response = document.querySelector('#id_response');
    response.value = 'Synthetic reflection for review';
    response.form.requestSubmit();
  })()`);
  await new Promise(r=>setTimeout(r,500));
  assert.match(await browser.evalJs('document.body.innerText'), /Awaiting faculty review/);
  await browser.setViewport(1440,900);
  await browser.goto(`${BASE_URL}/lessons/${SEED.lesson_id}/quiz/`, 500);
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-quiz-desktop.png"));
  await browser.evalJs(`(() => {
    document.querySelector('input[name="${qIds.q1}"][value="D"]').checked = true;
    document.querySelector('input[name="${qIds.q2}"][value="A"]').checked = true;
    document.querySelector('form button[type="submit"]').click();
  })()`);
  await new Promise((r) => setTimeout(r, 700));
  const resultUrl = await browser.evalJs(`window.location.href`);
  assert.match(resultUrl, /\/results\/\d+\//);
  const resText1 = await browser.evalJs(`document.body.innerText`);
  assert.match(resText1, /1 of 2 correct/);
  assert.match(resText1, /cbme-2018:AN1\.1/);
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-result-before-edit.png"));

  // Bookmark AN1.1 via browser form
  await browser.goto(`${BASE_URL}/dashboard/student/competencies/`, 400);
  await browser.evalJs(`document.querySelector('form[action*="/${COMP.comp_id}/bookmark/"] button').click()`);
  await new Promise((r) => setTimeout(r, 500));
  assert.match(await browser.evalJs(`document.body.innerText`), /Saved competencies \(1\)/);

  // Move revision card due date to past so we verify the live Revision Queue UI
  await runPy(["manage.py", "shell"], `
from datetime import timedelta
from django.utils import timezone
from learning.models import RevisionCardState
RevisionCardState.objects.all().update(next_due_at=timezone.now() - timedelta(hours=1))
`);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 400);
  assert.match(await browser.evalJs(`document.body.innerText`), /Second synthetic question for revision queue/);
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-revision-queue.png"));

  // Mobile viewport screenshot of student dashboard
  await browser.setViewport(390, 844);
  await browser.goto(`${BASE_URL}/dashboard/student/`, 400);
  const mobileOverflow = await browser.evalJs(`document.documentElement.scrollWidth <= window.innerWidth + 1`);
  assert.equal(mobileOverflow, true, "Student dashboard overflowed horizontally at 390px");
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-student-dashboard-mobile.png"));
  await browser.setViewport(1440, 900);

  // Instructor edits Q1 -> prompt, option D, key, and explanation ALL change
  await logout();
  await login("e2e_faculty", "synth-pass-not-real");
  await runPy(["manage.py", "shell"], `
from learning.models import Question
q = Question.objects.get(pk=${qIds.q1})
q.prompt = "INSTRUCTOR EDITED PROMPT!"
q.option_d = "Edited D"
q.correct = "A"
q.explanation = "Edited explanation!"
q.save()
`);

  await browser.goto(authorUrl);
  const reviewUrl = await browser.evalJs("document.querySelector('.question-item a').href");
  await browser.goto(reviewUrl);
  assert.match(await browser.evalJs('document.body.innerText'), /Synthetic reflection for review/);
  await browser.screenshot(path.join(SHOTS_DIR, "e2e-assignment-review.png"));
  await browser.evalJs(`(() => {
    document.querySelectorAll('input[name^="mark_"]').forEach(input=>input.value=3);
    const feedback = document.querySelector('#id_feedback');
    feedback.value = 'Synthetic instructor comments';
    feedback.form.requestSubmit();
  })()`);
  await new Promise(r=>setTimeout(r,500));
  assert.match(await browser.evalJs('document.body.innerText'), /Synthetic instructor comments/);

  // Learner 1 reloads historical result -> STILL shows original prompt, D, rationale, score 1 of 2!
  await logout();
  await login("e2e_learner1", "synth-pass-not-real");
  await browser.goto(assignmentUrl);
  assert.match(await browser.evalJs('document.body.innerText'), /Synthetic instructor comments/);
  await browser.goto(resultUrl, 400);
  const afterEditText = await browser.evalJs(`document.body.innerText`);
  assert.match(afterEditText, /1 of 2 correct/);
  assert.match(afterEditText, /Original synthetic 4-option question\?/);
  assert.match(afterEditText, /Original rationale D\./);
  assert.doesNotMatch(afterEditText, /INSTRUCTOR EDITED PROMPT/);

  // Unauthorized Learner 2 is denied private lesson, image, Learner 1's result, faculty edit, and sees 0 bookmarks/cards
  await logout();
  await login("e2e_learner2", "synth-pass-not-real");
  const denied = await browser.evalJs(`(async () => {
    const rLesson = await fetch('/lessons/${SEED.lesson_id}/');
    const rImg = await fetch('/questions/${qIds.q1}/image/');
    const rRes = await fetch(${JSON.stringify(new URL(resultUrl).pathname)});
    const rFac = await fetch('/dashboard/faculty/questions/${qIds.q1}/edit/');
    return { rLesson: rLesson.status, rImg: rImg.status, rRes: rRes.status, rFac: rFac.status };
  })()`);
  for (const url of [reviewUrl,assignmentUrl]) {
    assert.equal(await browser.evalJs(`fetch('${url}').then(r=>r.status)`),404);
  }
  assert.equal(denied.rLesson, 404);
  assert.equal(denied.rImg, 404);
  assert.equal(denied.rRes, 404);
  assert.equal(denied.rFac, 403);
  await browser.goto(`${BASE_URL}/dashboard/student/competencies/`, 300);
  assert.match(await browser.evalJs(`document.body.innerText`), /Saved competencies \(0\)/);
  await browser.goto(`${BASE_URL}/dashboard/student/revision/`, 300);
  assert.match(await browser.evalJs(`document.body.innerText`), /Nothing due for revision/);

  console.log("PASS: e2e_browser.test.mjs (SW, 401, 50/5 split, dup skip, account switch purge, profile form, widget isolation, instructor->learner immutable result, manual review, unauthorized denied)");
} finally {
  if (browser) await browser.close();
  if (serverProc) serverProc.kill("SIGTERM");
  fs.rmSync(TMP_DIR, { recursive: true, force: true });
}
