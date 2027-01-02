/**
 * Focused headless Chromium browser verification for MBBS-040 multi-organ 3D viewer.
 * Exercises:
 *   1. Real Django `/library/kerala/anatomy/uterus/` (no organ switcher, guest notes hidden,
 *      controls & keyboard rotation/zoom/isolate/reset, responsive 320/390/768/1440px, WebGL render)
 *   2. Dev-only `tests/preview/organ_preview.py` (switching between Uterus v1.1 and
 *      non-anatomical synthetic fixture, rapid switching cancellation, metadata mismatch
 *      fallback, missing GLB fallback + Retry button, 0 console errors)
 *
 * Run:
 *   MEDVED_PYTHON="$PWD/.venv/bin/python" node tests/browser/organ_viewer_browser.test.mjs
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
const SHOTS_DIR =
  process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-organ-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const PREVIEW_PORT = 8776;
const DJANGO_PORT = 8777;
const PREVIEW_URL = `http://127.0.0.1:${PREVIEW_PORT}`;
const DJANGO_URL = `http://127.0.0.1:${DJANGO_PORT}`;

const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "medved-organ-db-"));
const dbPath = path.join(tmpDir, "test.sqlite3");
const mediaPath = path.join(tmpDir, "media");
fs.mkdirSync(mediaPath, { recursive: true });

const djangoEnv = {
  ...process.env,
  DJANGO_DEBUG: "1",
  DJANGO_SECRET_KEY: "isolated-organ-browser-test-key",
  DJANGO_ALLOWED_HOSTS: "127.0.0.1,localhost",
  PYTHONPATH: ROOT,
};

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

let previewProc;
let djangoProc;
let browser;

try {
  const settingsMod = makeSettingsFile();
  const envWithSettings = {
    ...djangoEnv,
    PYTHONPATH: `${tmpDir}:${ROOT}`,
    DJANGO_SETTINGS_MODULE: settingsMod,
  };
  await runCmd(PYTHON, ["manage.py", "migrate", "--noinput"], envWithSettings);

  previewProc = spawn(
    PYTHON,
    [path.join(ROOT, "tests/preview/organ_preview.py"), "--port", String(PREVIEW_PORT)],
    { stdio: ["ignore", "pipe", "pipe"] },
  );
  djangoProc = spawn(
    PYTHON,
    ["manage.py", "runserver", `127.0.0.1:${DJANGO_PORT}`, "--noreload"],
    { cwd: ROOT, env: envWithSettings, stdio: ["ignore", "pipe", "pipe"] },
  );

  await Promise.all([
    waitForUrl(`${PREVIEW_URL}/`),
    waitForUrl(`${DJANGO_URL}/healthz/`),
  ]);

  browser = await launchChromium({ width: 1440, height: 900, enableWebGL: true });

  // --- PART 1: Verify real Django /library/kerala/anatomy/uterus/ ---
  await browser.goto(`${DJANGO_URL}/library/kerala/anatomy/uterus/`, 800);
  await browser.evalJs(`window.__medvedOrganViewer?.ready`);

  const uterusState = await browser.evalJs(`({
    state: document.getElementById('organ-study')?.dataset.state,
    hasSwitcher: Boolean(document.querySelector('.organ-switcher')),
    hasDraftNote: Boolean(document.querySelector('[data-note]')),
    hasEndometrium: document.body.textContent.includes('endometrium'),
    parts: Array.from(document.querySelectorAll('.organ-parts button')).map(b => b.dataset.title),
    loadMs: Number(document.getElementById('organ-study')?.dataset.loadMs || 0),
    viewerState: window.__medvedOrganViewer?.getState(),
  })`);
  assert.equal(uterusState.state, "ready", `Expected uterus ready, got ${JSON.stringify(uterusState)}`);
  assert.equal(uterusState.hasSwitcher, false, "Organ switcher must stay hidden with only 1 eligible study");
  assert.equal(uterusState.hasDraftNote, false, "Guest must not receive faculty draft notes");
  assert.equal(uterusState.hasEndometrium, false, "Guest must not see unreviewed text");
  assert.deepEqual(uterusState.parts, ["Body", "Fundus", "Cervix"]);
  assert.equal(uterusState.viewerState.meshCount, 4, "3 regional meshes + lower uterine segment");

  // Controls: select Fundus, isolate, reset, keyboard cycle + isolate
  const controlCheck = await browser.evalJs(`(() => {
    const btns = Array.from(document.querySelectorAll('.organ-parts button'));
    btns[1].click();
    const afterSelect = document.getElementById('current-name').textContent;
    document.getElementById('isolate').click();
    const isolatedLabel = document.getElementById('isolate').textContent;
    const isolatedState = window.__medvedOrganViewer.getState().isolated;
    document.getElementById('restore').click();
    const afterReset = window.__medvedOrganViewer.getState();
    const canvas = document.getElementById('organ-canvas');
    canvas.dispatchEvent(new KeyboardEvent('keydown', { key: ']', bubbles: true }));
    const afterBracket = window.__medvedOrganViewer.getState().activeTitle;
    canvas.dispatchEvent(new KeyboardEvent('keydown', { key: 'i', bubbles: true }));
    const afterKeyIsolate = window.__medvedOrganViewer.getState().isolated;
    canvas.dispatchEvent(new KeyboardEvent('keydown', { key: 'r', bubbles: true }));
    const afterKeyReset = window.__medvedOrganViewer.getState();
    return { afterSelect, isolatedLabel, isolatedState, afterReset, afterBracket, afterKeyIsolate, afterKeyReset };
  })()`);
  assert.equal(controlCheck.afterSelect, "Fundus");
  assert.equal(controlCheck.isolatedLabel, "Show all");
  assert.equal(controlCheck.isolatedState, true);
  assert.equal(controlCheck.afterReset.isolated, false);
  assert.equal(controlCheck.afterReset.activeTitle, "Body");
  assert.equal(controlCheck.afterBracket, "Fundus");
  assert.equal(controlCheck.afterKeyIsolate, true);
  assert.equal(controlCheck.afterKeyReset.isolated, false);
  assert.equal(controlCheck.afterKeyReset.activeTitle, "Body");

  // Responsive checks at 1440, 768, 390, 320 + touch target >= 44px
  for (const [w, h, shotName] of [
    [1440, 900, "organ-uterus-1440.png"],
    [768, 1024, "organ-uterus-768.png"],
    [390, 844, "organ-uterus-390.png"],
    [320, 740, "organ-uterus-320.png"],
  ]) {
    await browser.setViewport(w, h);
    await new Promise((r) => setTimeout(r, 250));
    const layout = await browser.evalJs(`({
      scrollW: document.documentElement.scrollWidth,
      innerW: window.innerWidth,
      smallButtons: Array.from(document.querySelectorAll('.organ-controls button, .organ-parts button'))
        .map(b => ({ t: b.textContent.trim().slice(0, 20), r: b.getBoundingClientRect() }))
        .filter(x => x.r.width > 0 && (x.r.width < 43.5 || x.r.height < 43.5))
        .map(x => ({ t: x.t, w: Math.round(x.r.width), h: Math.round(x.r.height) })),
    })`);
    assert.ok(
      layout.scrollW <= layout.innerW + 1,
      `Horizontal overflow on uterus page at ${w}px: ${layout.scrollW} > ${layout.innerW}`,
    );
    assert.deepEqual(
      layout.smallButtons,
      [],
      `Buttons smaller than 44x44 at ${w}px: ${JSON.stringify(layout.smallButtons)}`,
    );
    await browser.screenshot(path.join(SHOTS_DIR, shotName));
  }

  // Homepage must NOT load organ.bundle.js or VH_F_Uterus.glb
  const reqCountBefore = browser.requests.length;
  await browser.goto(`${DJANGO_URL}/`, 400);
  const homeReqs = browser.requests.slice(reqCountBefore);
  assert.ok(
    !homeReqs.some((u) => u.includes("organ.bundle.js") || u.includes("VH_F_Uterus.glb")),
    `Homepage unexpectedly loaded organ assets: ${homeReqs.filter((u) => /organ|uterus/i.test(u)).join(", ")}`,
  );

  // --- PART 2: Dev preview harness (synthetic fixture, rapid switch, fallbacks) ---
  await browser.setViewport(1440, 900);
  await browser.goto(`${PREVIEW_URL}/`, 800);
  await browser.evalJs(`window.__organPreview.controller.ready`);

  // Switch to synthetic non-anatomical fixture
  await browser.evalJs(`document.querySelector('[data-study="synthetic"]').click()`);
  await new Promise((r) => setTimeout(r, 700));
  const synthState = await browser.evalJs(`window.__organPreview.controller.getState()`);
  assert.equal(synthState.state, "ready");
  assert.equal(synthState.slug, "synthetic-assembly");
  assert.equal(synthState.meshCount, 4, "3 synthetic boxes + auxiliary collar");
  assert.equal(synthState.activeTitle, "Base block");
  await browser.screenshot(path.join(SHOTS_DIR, "organ-synthetic-1440.png"));

  // Rapid switch test: fire synthetic -> uterus -> synthetic back-to-back
  await browser.evalJs(`(async () => {
    const { controller, configs } = window.__organPreview;
    const p1 = controller.loadStudy(configs.uterus);
    const p2 = controller.loadStudy(configs.synthetic);
    const p3 = controller.loadStudy(configs.uterus);
    const results = await Promise.all([p1, p2, p3]);
    window.__rapidResults = results;
  })()`);
  const rapid = await browser.evalJs(`({
    results: window.__rapidResults,
    finalState: window.__organPreview.controller.getState(),
  })`);
  assert.equal(rapid.results[0].cancelled, true, "First stale load should be cancelled");
  assert.equal(rapid.results[1].cancelled, true, "Second stale load should be cancelled");
  assert.equal(rapid.results[2].ok, true, "Final load should succeed");
  assert.equal(rapid.finalState.slug, "uterus");

  // Metadata mismatch fallback
  await browser.evalJs(`document.querySelector('[data-study="mismatch"]').click()`);
  await new Promise((r) => setTimeout(r, 500));
  const mismatchCheck = await browser.evalJs(`({
    state: document.getElementById('organ-study').dataset.state,
    msg: document.getElementById('organ-message').textContent,
    canvasHidden: document.getElementById('organ-canvas').hidden,
    hasRetry: Boolean(document.querySelector('.organ-retry')),
  })`);
  assert.equal(mismatchCheck.state, "fallback");
  assert.match(mismatchCheck.msg, /metadata did not match/i);
  assert.equal(mismatchCheck.canvasHidden, true);
  assert.equal(mismatchCheck.hasRetry, true);

  // Missing GLB fallback
  await browser.evalJs(`document.querySelector('[data-study="missing"]').click()`);
  await new Promise((r) => setTimeout(r, 500));
  const missingCheck = await browser.evalJs(`({
    state: document.getElementById('organ-study').dataset.state,
    msg: document.getElementById('organ-message').textContent,
    canvasHidden: document.getElementById('organ-canvas').hidden,
  })`);
  assert.equal(missingCheck.state, "fallback");
  assert.match(missingCheck.msg, /could not be loaded/i);
  assert.equal(missingCheck.canvasHidden, true);
  await browser.screenshot(path.join(SHOTS_DIR, "organ-fallback-1440.png"));

  // Filter out the intentional 404 console error from missing-model test
  const unexpectedErrors = browser.consoleErrors.filter(
    (e) => !/does-not-exist\.glb|404|status of 404/i.test(e),
  );
  assert.deepEqual(
    unexpectedErrors,
    [],
    `Unexpected console errors: ${unexpectedErrors.join(" | ")}`,
  );

  // --- PART 3: Verify non-WebGL fallback in Chromium without GPU/SwiftShader ---
  const noGlBrowser = await launchChromium({ width: 390, height: 844, enableWebGL: false });
  try {
    await noGlBrowser.goto(`${DJANGO_URL}/library/kerala/anatomy/uterus/`, 600);
    await noGlBrowser.evalJs(`window.__medvedOrganViewer?.ready`);
    const noGlState = await noGlBrowser.evalJs(`({
      state: document.getElementById('organ-study')?.dataset.state,
      msg: document.getElementById('organ-message')?.textContent || '',
      canvasHidden: document.getElementById('organ-canvas')?.hidden,
      partsCount: document.querySelectorAll('.organ-parts button').length,
      hasReadingLink: Boolean(document.querySelector('a[href*="NBK470297"]')),
      hasRetry: Boolean(document.querySelector('.organ-retry')),
    })`);
    assert.equal(noGlState.state, "fallback");
    assert.equal(noGlState.canvasHidden, true);
    assert.equal(noGlState.partsCount, 3);
    assert.equal(noGlState.hasReadingLink, true);
    assert.equal(noGlState.hasRetry, true);
    await noGlBrowser.screenshot(path.join(SHOTS_DIR, "organ-uterus-nowebgl-390.png"));
  } finally {
    await noGlBrowser.close();
  }

  console.log(
    `PASS: organ_viewer_browser.test.mjs (uterus load=${uterusState.loadMs}ms, 320/390/768/1440px, synthetic switch, rapid cancel, fallbacks + no-WebGL check, screenshots in ${SHOTS_DIR})`,
  );
} finally {
  if (browser) await browser.close();
  previewProc?.kill("SIGTERM");
  djangoProc?.kill("SIGTERM");
  await new Promise((r) => setTimeout(r, 200));
  fs.rmSync(tmpDir, { recursive: true, force: true });
}
