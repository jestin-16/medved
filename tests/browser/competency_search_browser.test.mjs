/**
 * Focused headless Chromium verification for competency search, edition-qualified
 * subject filtering, scoped themed selects, keyboard navigation, no-JS fallback,
 * and responsive layout at 320/390/768/1440px.
 *
 * Run:
 *   MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/competency_search_browser.test.mjs
 */
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { launchChromium } from "./cdp.mjs";

const ROOT = path.resolve(import.meta.dirname, "../..");
const PYTHON =
  process.env.MEDVED_PYTHON ||
  (fs.existsSync("/home/jestin/Projects/MEDVED/.venv/bin/python")
    ? "/home/jestin/Projects/MEDVED/.venv/bin/python"
    : "python3");

const DJANGO_PORT = 8778;
const BASE_URL = `http://127.0.0.1:${DJANGO_PORT}`;

const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "medved-comp-browser-"));
const dbPath = path.join(tmpDir, "test.sqlite3");
const mediaPath = path.join(tmpDir, "media");
fs.mkdirSync(mediaPath, { recursive: true });

function makeSettingsFile() {
  const settingsFile = path.join(tmpDir, "isolated_settings.py");
  fs.writeFileSync(
    settingsFile,
    `from config.settings import *  # noqa
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ${JSON.stringify(dbPath)}}}
MEDIA_ROOT = ${JSON.stringify(mediaPath)}
`,
  );
  return "isolated_settings";
}

async function waitForUrl(url, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const r = await fetch(url);
      if (r.ok) return;
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error(`Timed out waiting for ${url}`);
}

async function runCmd(cmd, args, env) {
  await new Promise((resolve, reject) => {
    const p = spawn(cmd, args, { env, stdio: "inherit" });
    p.on("exit", (code) =>
      code === 0 ? resolve() : reject(new Error(`${cmd} exited ${code}`)),
    );
  });
}

let djangoProc;
let browser;

try {
  const settingsMod = makeSettingsFile();
  const env = {
    ...process.env,
    DJANGO_DEBUG: "1",
    DJANGO_SECRET_KEY: "isolated-comp-browser-test-key",
    DJANGO_ALLOWED_HOSTS: "127.0.0.1,localhost",
    PYTHONPATH: `${tmpDir}:${ROOT}`,
    DJANGO_SETTINGS_MODULE: settingsMod,
  };

  await runCmd(PYTHON, ["manage.py", "migrate", "--noinput"], env);

  const seedScript = `
from django.contrib.auth import get_user_model
from learning.models import Programme, CurriculumEdition, ProfessionalPhase, Subject, Topic, Competency

User = get_user_model()
u, _ = User.objects.get_or_create(username="s10student", defaults={"email": "s10@example.org", "first_name": "S10", "last_name": "Student"})
u.email = "s10@example.org"
u.first_name = "S10"
u.last_name = "Student"
u.set_password("TestPass123!")
u.save()

prog = Programme.objects.create(slug="mbbs-s10", name="MBBS Synthetic", short_name="MBBS")
ed_a = CurriculumEdition.objects.create(programme=prog, slug="ed-alpha", title="Alpha Edition", year=2024, issuing_body="Synthetic", is_default=True)
ed_b = CurriculumEdition.objects.create(programme=prog, slug="ed-beta", title="Beta Edition", year=2025, issuing_body="Synthetic")

p_a = ProfessionalPhase.objects.create(edition=ed_a, slug="p1", name="Phase I", ordinal=1)
p_b = ProfessionalPhase.objects.create(edition=ed_b, slug="p1", name="Phase I", ordinal=1)

s_a_pa = Subject.objects.create(edition=ed_a, phase=p_a, code="PA", name="Pathology", sort_order=1)
s_a_an = Subject.objects.create(edition=ed_a, phase=p_a, code="AN", name="Human Anatomy", sort_order=2)
s_b_pa = Subject.objects.create(edition=ed_b, phase=p_b, code="PA", name="Pathology Alt", sort_order=1)

t_a_pa = Topic.objects.create(subject=s_a_pa, seq=1, title="Alpha Path Topic")
t_a_an = Topic.objects.create(subject=s_a_an, seq=1, title="Alpha Anat Topic")
t_b_pa = Topic.objects.create(subject=s_b_pa, seq=1, title="Beta Path Topic")

Competency.objects.create(edition=ed_a, subject=s_a_pa, topic=t_a_pa, code="PA1.1", wording="Alpha pathology item one", source_wording="Alpha pathology item one", core_status="Y")
Competency.objects.create(edition=ed_a, subject=s_a_an, topic=t_a_an, code="AN1.1", wording="Alpha anatomy item one", source_wording="Alpha anatomy item one", core_status="Y")
Competency.objects.create(edition=ed_b, subject=s_b_pa, topic=t_b_pa, code="PA1.1", wording="Beta pathology item one", source_wording="Beta pathology item one", core_status="Y")
`;
  await runCmd(PYTHON, ["manage.py", "shell", "-c", seedScript], env);

  djangoProc = spawn(
    PYTHON,
    ["manage.py", "runserver", `127.0.0.1:${DJANGO_PORT}`, "--noreload"],
    { env, stdio: ["ignore", "pipe", "pipe"] },
  );
  await waitForUrl(`${BASE_URL}/`);

  browser = await launchChromium({ width: 1440, height: 900 });
  const { send, consoleErrors, requests } = browser;

  // Helper to evaluate JS expression
  const evalJs = async (expression) => {
    const res = await send("Runtime.evaluate", {
      expression,
      returnByValue: true,
      awaitPromise: true,
    });
    if (res.exceptionDetails) {
      throw new Error(`JS error: ${res.exceptionDetails.text}`);
    }
    return res.result?.value;
  };

  const navigate = async (url) => {
    await send("Page.navigate", { url });
    await new Promise((r) => setTimeout(r, 400));
  };

  // 1. Login
  await navigate(`${BASE_URL}/login/`);
  await evalJs(`
    document.querySelector('input[name="username"]').value = 's10student';
    document.querySelector('input[name="password"]').value = 'TestPass123!';
    document.querySelector('form button[type="submit"], form input[type="submit"]').click();
  `);
  await new Promise((r) => setTimeout(r, 600));

  // 2. Dashboard must NOT load themed_select.js and shows Study shortcuts + sidebar links
  requests.length = 0;
  await navigate(`${BASE_URL}/dashboard/student/`);
  const dashLoadedThemed = requests.some((u) => u.includes("themed_select.js"));
  assert.equal(dashLoadedThemed, false, "themed_select.js should not load on student dashboard");
  const dashCheck = await evalJs(`({
    hasShortcuts: Boolean(document.querySelector('.dash-quick-actions[aria-label="Study shortcuts"]')),
    navText: document.querySelector('.dash-links')?.textContent || '',
  })`);
  assert.equal(dashCheck.hasShortcuts, true, "Student dashboard should render Study shortcuts");
  for (const label of ["Competency bookmarks", "Practice sets", "Revision queue"]) {
    assert.ok(dashCheck.navText.includes(label), `Sidebar missing link: ${label}`);
  }
  for (const width of [320, 390, 768, 1440]) {
    await send("Emulation.setDeviceMetricsOverride", { width, height: 800, deviceScaleFactor: 1, mobile: width < 768 });
    await new Promise((r) => setTimeout(r, 150));
    const ov = await evalJs(`document.documentElement.scrollWidth > window.innerWidth + 1`);
    assert.equal(ov, false, `Horizontal overflow on student dashboard at ${width}px`);
  }

  // 2b. Profile page: scoped themed_select.js?v=2, hash focus on #id_study_period, save & invalid edition/phase
  requests.length = 0;
  await navigate(`${BASE_URL}/account/#id_study_period`);
  const profScripts = await evalJs(`Array.from(document.querySelectorAll('script[src*="themed_select.js"]')).map(s => s.getAttribute('src'))`);
  assert.equal(profScripts.length, 1, "account_profile must load themed_select.js exactly once");
  assert.ok(profScripts[0].includes("?v=2"), `Expected themed_select.js?v=2, got ${profScripts[0]}`);
  const profCheck = await evalJs(`({
    themedCount: document.querySelectorAll('.themed-select-trigger').length,
    activeFocused: Boolean(document.activeElement && document.activeElement.classList.contains('themed-select-trigger')),
    activeControlsStudyPeriod: Boolean(document.activeElement && document.activeElement.closest('.themed-select')?.querySelector('#id_study_period')),
  })`);
  assert.equal(profCheck.themedCount, 3, "Profile should enhance study_period, curriculum_edition, current_phase");
  assert.equal(profCheck.activeFocused, true, "Hash #id_study_period should focus themed select trigger");
  assert.equal(profCheck.activeControlsStudyPeriod, true, "Focused trigger should control #id_study_period");

  // Save valid edition/phase combination
  await evalJs(`
    const edSel = document.querySelector('#id_curriculum_edition');
    const phSel = document.querySelector('#id_current_phase');
    const edAlpha = Array.from(edSel.options).find(o => o.textContent.includes('Alpha Edition'));
    const phAlpha = Array.from(phSel.options).find(o => o.textContent.includes('ed-alpha'));
    edSel.value = edAlpha.value;
    phSel.value = phAlpha.value;
    edSel.dispatchEvent(new Event('change', { bubbles: true }));
    phSel.dispatchEvent(new Event('change', { bubbles: true }));
    document.querySelector('.loginform form button[type="submit"]').click();
  `);
  await new Promise((r) => setTimeout(r, 600));
  const savedOk = await evalJs(`document.body.innerText.includes('Profile updated')`);
  assert.equal(savedOk, true, "Valid edition/phase profile save should succeed");
  const persisted = await evalJs(`({
    edText: document.querySelector('#id_curriculum_edition')?.selectedOptions[0]?.textContent || '',
    phText: document.querySelector('#id_current_phase')?.selectedOptions[0]?.textContent || '',
  })`);
  assert.ok(persisted.edText.includes("Alpha Edition"), "Saved edition should persist after redirect");
  assert.ok(persisted.phText.includes("ed-alpha"), "Saved phase should persist after redirect");

  // Invalid edition/phase combination fails safely
  await evalJs(`
    const edSel = document.querySelector('#id_curriculum_edition');
    const phSel = document.querySelector('#id_current_phase');
    const edAlpha = Array.from(edSel.options).find(o => o.textContent.includes('Alpha Edition'));
    const phBeta = Array.from(phSel.options).find(o => o.textContent.includes('ed-beta'));
    edSel.value = edAlpha.value;
    phSel.value = phBeta.value;
    document.querySelector('.loginform form button[type="submit"]').click();
  `);
  await new Promise((r) => setTimeout(r, 600));
  const invalidHandled = await evalJs(`document.body.innerText.includes('must belong to the selected curriculum edition')`);
  assert.equal(invalidHandled, true, "Mismatched edition/phase combination must fail safely");

  // No-JS fallback on /account/
  await send("Emulation.setScriptExecutionDisabled", { value: true });
  await navigate(`${BASE_URL}/account/`);
  const profNoJs = await evalJs(`({
    selects: document.querySelectorAll('#id_study_period, #id_curriculum_edition, #id_current_phase').length,
    triggers: document.querySelectorAll('.themed-select-trigger').length,
  })`);
  await send("Emulation.setScriptExecutionDisabled", { value: false });
  assert.equal(profNoJs.selects, 3, "All 3 native profile selects must exist without JS");
  assert.equal(profNoJs.triggers, 0, "No themed triggers should render without JS");

  // 3. Home must NOT load themed_select.js
  requests.length = 0;
  await navigate(`${BASE_URL}/`);
  assert.equal(
    requests.some((u) => u.includes("themed_select.js")),
    false,
    "themed_select.js should not load on home page",
  );

  // 4. Competency bookmarks: themed select + edition-qualified filtering
  requests.length = 0;
  await navigate(`${BASE_URL}/dashboard/student/competencies/`);
  assert.equal(
    requests.some((u) => u.includes("themed_select.js")),
    true,
    "themed_select.js must load on competency bookmarks",
  );

  const enhanced = await evalJs(`Boolean(document.querySelector('.themed-select-trigger'))`);
  assert.equal(enhanced, true, "themed select trigger should be rendered");

  // Open via keyboard, filter, Escape closes & restores focus
  const kbCheck = await evalJs(`
    (function() {
      const trigger = document.querySelector('.themed-select-trigger');
      trigger.focus();
      trigger.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowDown', bubbles: true, cancelable: true }));
      const expandedOpen = trigger.getAttribute('aria-expanded') === 'true';
      const search = document.querySelector('.themed-select-search');
      const optionTexts = Array.from(document.querySelectorAll('.themed-select-option-text')).map(n => n.textContent.trim());
      search.value = 'Beta';
      search.dispatchEvent(new Event('input', { bubbles: true }));
      const visibleAfterFilter = Array.from(document.querySelectorAll('.themed-select-option')).filter(n => !n.hidden).map(n => n.dataset.value);
      search.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
      const closedAfterEsc = trigger.getAttribute('aria-expanded') === 'false';
      const focusReturned = document.activeElement === trigger;
      return { expandedOpen, optionTexts, visibleAfterFilter, closedAfterEsc, focusReturned };
    })()
  `);
  assert.equal(kbCheck.expandedOpen, true);
  assert.ok(kbCheck.optionTexts.some((t) => t.includes("ed-alpha · PA — Pathology")));
  assert.ok(kbCheck.optionTexts.some((t) => t.includes("ed-beta · PA — Pathology Alt")));
  assert.deepEqual(kbCheck.visibleAfterFilter, ["ed-beta:PA"]);
  assert.equal(kbCheck.closedAfterEsc, true);
  assert.equal(kbCheck.focusReturned, true);

  // Select ed-alpha:PA via dropdown option click + submit
  await evalJs(`
    document.querySelector('.themed-select-trigger').click();
    const opt = document.querySelector('.themed-select-option[data-value="ed-alpha:PA"]');
    opt.click();
    document.querySelector('.competency-search-form').submit();
  `);
  await new Promise((r) => setTimeout(r, 600));
  const filteredBody = await evalJs(`document.body.innerText`);
  assert.ok(filteredBody.includes("ed-alpha:PA1.1"), "ed-alpha:PA1.1 must be shown");
  assert.ok(!filteredBody.includes("ed-beta:PA1.1"), "ed-beta:PA1.1 must NOT leak into ed-alpha:PA filter");

  // 5. Responsive overflow + open dropdown bounds at 320, 390, 768, 1440px
  for (const width of [320, 390, 768, 1440]) {
    await send("Emulation.setDeviceMetricsOverride", {
      width,
      height: 800,
      deviceScaleFactor: 1,
      mobile: width < 768,
    });
    await new Promise((r) => setTimeout(r, 150));
    const layout = await evalJs(`
      (function() {
        const trigger = document.querySelector('.themed-select-trigger');
        trigger.click();
        const panel = document.querySelector('.themed-select-panel');
        const pr = panel.getBoundingClientRect();
        const overflow = document.documentElement.scrollWidth > window.innerWidth + 1;
        const panelOut = pr.left < -1 || pr.right > window.innerWidth + 1;
        const info = { scrollW: document.documentElement.scrollWidth, winW: window.innerWidth, prLeft: pr.left, prRight: pr.right, overflow, panelOut };
        trigger.click();
        return info;
      })()
    `);
    assert.equal(layout.overflow, false, `Horizontal overflow on competencies at ${width}px: ${JSON.stringify(layout)}`);
    assert.equal(layout.panelOut, false, `Themed select panel overflows viewport at ${width}px: ${JSON.stringify(layout)}`);
  }

  // 6. Practice sets page: themed selects, edition-qualified topics, responsive 320/390/768/1440
  await navigate(`${BASE_URL}/practice/sets/`);
  const psCheck = await evalJs(`
    ({
      themedCount: document.querySelectorAll('.themed-select-trigger').length,
      topicText: document.querySelector('#ps-topic')?.innerText || '',
    })
  `);
  assert.equal(psCheck.themedCount, 3, "Practice sets should enhance subject, topic, and competency selects");
  assert.ok(psCheck.topicText.includes("ed-alpha · PA"), "Topic dropdown should include edition slug");

  for (const width of [320, 390, 768, 1440]) {
    await send("Emulation.setDeviceMetricsOverride", {
      width,
      height: 800,
      deviceScaleFactor: 1,
      mobile: width < 768,
    });
    await new Promise((r) => setTimeout(r, 150));
    const overflow = await evalJs(`document.documentElement.scrollWidth > window.innerWidth + 1`);
    assert.equal(overflow, false, `Horizontal overflow on practice sets at ${width}px`);
  }

  // 7. JS disabled fallback: native <select> remains visible & usable
  await send("Emulation.setScriptExecutionDisabled", { value: true });
  await navigate(`${BASE_URL}/dashboard/student/competencies/`);
  const noJsCheck = await evalJs(`
    (function() {
      const sel = document.querySelector('#competency-subject');
      const style = sel ? getComputedStyle(sel) : null;
      return {
        hasSelect: Boolean(sel),
        hasTrigger: Boolean(document.querySelector('.themed-select-trigger')),
        display: style ? style.display : null,
        optionCount: sel ? sel.options.length : 0,
      };
    })()
  `);
  await send("Emulation.setScriptExecutionDisabled", { value: false });
  assert.equal(noJsCheck.hasSelect, true, "Native select must exist without JS");
  assert.equal(noJsCheck.hasTrigger, false, "Custom trigger must not render without JS");
  assert.ok(noJsCheck.optionCount >= 4, "All options must be available in native select without JS");

  // 8. Ignore expected non-critical favicon errors if any
  const realErrors = consoleErrors.filter((e) => !e.includes("favicon"));
  assert.deepEqual(realErrors, [], `Unexpected browser console errors: ${realErrors.join("; ")}`);

  console.log("PASS: competency_search_browser.test.mjs (scoped loading, edition-qualified filter, keyboard nav, panel & page responsive at 320/390/768/1440px, no-JS fallback, 0 console errors)");
} finally {
  if (browser) await browser.close().catch(() => {});
  if (djangoProc) djangoProc.kill("SIGTERM");
  fs.rmSync(tmpDir, { recursive: true, force: true });
}
