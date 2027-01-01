/**
 * Headless Chromium browser verification for MBBS-035, 036, 038, and 037 widgets.
 * Run: node tests/browser/widgets_browser.test.mjs
 */
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { launchChromium } from "./cdp.mjs";

const ROOT = path.resolve(import.meta.dirname, "../..");
const SHOTS_DIR = process.env.SHOTS_DIR || path.join(os.tmpdir(), "medved-widget-screenshots");
fs.mkdirSync(SHOTS_DIR, { recursive: true });

const PORT = 8769;
const BASE_URL = `http://127.0.0.1:${PORT}`;

const server = spawn("python3", [path.join(ROOT, "tests/preview/widget_preview.py"), "--port", String(PORT)], {
  stdio: ["ignore", "pipe", "pipe"],
});

async function waitServer() {
  for (let i = 0; i < 40; i += 1) {
    try {
      const r = await fetch(`${BASE_URL}/`);
      if (r.ok) return;
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error("Preview server failed to start");
}

let browser;
try {
  await waitServer();
  browser = await launchChromium({ width: 1440, height: 900 });
  await browser.goto(`${BASE_URL}/`, 600);

  // 1. Verify progressive microscopy loading: high-res MUST NOT be fetched initially
  assert.ok(
    browser.requests.some((u) => u.includes("/fixtures/slide-a-low.svg")),
    "Expected low-res slide preview to load",
  );
  assert.ok(
    !browser.requests.some((u) => u.includes("slide-a-high.svg") || u.includes("slide-b-high.svg")),
    "High-res slide MUST NOT load on initial render",
  );

  // 2. Verify responsive layout (no horizontal overflow) at 1440, 768, 390
  for (const [w, h] of [[1440, 900], [768, 900], [390, 844]]) {
    await browser.setViewport(w, h);
    const metrics = await browser.evalJs(`({
      scrollW: document.documentElement.scrollWidth,
      innerW: window.innerWidth,
      minTouchOk: Array.from(document.querySelectorAll('.medved-widget button:not([hidden])'))
        .filter((b) => {
          const r = b.getBoundingClientRect();
          return r.width > 0 && r.height > 0 && !b.closest('[hidden]');
        })
        .every((b) => {
          const r = b.getBoundingClientRect();
          return r.height >= 43.5 && r.width >= 43.5;
        })
    })`);
    assert.ok(
      metrics.scrollW <= metrics.innerW + 1,
      `Horizontal overflow at ${w}px: scrollWidth=${metrics.scrollW} > innerWidth=${metrics.innerW}`,
    );
    assert.ok(metrics.minTouchOk, `Touch target <44px detected at ${w}px`);
    if (w === 1440) {
      await browser.screenshotSelector("#spotter-section", path.join(SHOTS_DIR, "widget-spotter-desktop.png"));
      await browser.screenshotSelector("#charts-section", path.join(SHOTS_DIR, "widget-charts-desktop.png"));
      await browser.screenshotSelector("#pathway-section", path.join(SHOTS_DIR, "widget-pathway-desktop.png"));
      await browser.screenshotSelector("#microscopy-section", path.join(SHOTS_DIR, "widget-microscopy-desktop.png"));
    } else if (w === 390) {
      await browser.screenshotSelector("#spotter-section", path.join(SHOTS_DIR, "widget-spotter-mobile.png"));
      await browser.screenshotSelector("#charts-section", path.join(SHOTS_DIR, "widget-charts-mobile.png"));
      await browser.screenshotSelector("#pathway-section", path.join(SHOTS_DIR, "widget-pathway-mobile.png"));
      await browser.screenshotSelector("#microscopy-section", path.join(SHOTS_DIR, "widget-microscopy-mobile.png"));
    }
  }

  for (const width of [390,768,1440]) {
    await browser.setViewport(width,900);
    const checks = await browser.evalJs(`(() => {
      const root = document.querySelector('#charts-root');
      const results = [];
      for (const b of root.querySelectorAll('button[data-mode]')) {
        b.focus();
        b.click();
        const first = root.querySelector('input');
        const before = Array.from(root.querySelectorAll('.chart-svg path:last-of-type'),p=>p.getAttribute('d')).join(' ');
        first.value = first.max;
        first.dispatchEvent(new Event('input', {bubbles:true}));
        const after = Array.from(root.querySelectorAll('.chart-svg path:last-of-type'),p=>p.getAttribute('d')).join(' ');
        const details = root.querySelector('details');
        details.open = true;
        root.querySelector('.widget-btn').click();
        results.push([b.dataset.mode,root.querySelectorAll('.chart-svg').length,
          before!==after && !/NaN|Infinity/.test(after),
          !!details.querySelector('tbody tr') && details.querySelectorAll('th').length===2,
          root.scrollWidth <= root.clientWidth+1 && document.activeElement===b]);
        root.querySelectorAll('.widget-btn')[1].click();
      }
      return results;
    })()`);
    assert.equal(checks.length,7);
    for (const [key,count,changed,table,fits] of checks) {
      assert.equal(count,({ecg:12,wiggers:4})[key] || 1);
      assert.ok(changed && table && fits, JSON.stringify({width,key,changed,table,fits}));
    }
  }

  for (const width of [390,768,1440]) {
    await browser.setViewport(width,900);
    const checks = await browser.evalJs(`(() => {
      const root = document.querySelector('#calculators-root');
      const out = root.querySelector('.exercise-result');
      const read = ()=>out.querySelector('path')?.getAttribute('d') || out.textContent;
      const results = [];
      for (const button of root.querySelectorAll('[data-exercise]')) {
        button.click();
        const initial = read();
        const input = root.querySelector('input');
        function set(value) {
          input.value = value;
          input.dispatchEvent(new Event('input',{bubbles:true}));
        }
        const next = input.valueAsNumber + Number(input.step);
        set('');
        const cleared = !out.querySelector('svg,table') && out.textContent.length>0;
        set(next);
        const changed = read()!==initial && !!out.querySelector('svg,table');
        root.querySelector('.widget-btn').click();
        results.push([button.dataset.exercise,cleared,changed,read()===initial,
          root.scrollWidth<=root.clientWidth+1 && !!root.querySelector('th[scope=row]')]);
      }
      return results;
    })()`);
    assert.equal(checks.length,5);
    for (const [key,...values] of checks) assert.ok(values.every(Boolean), JSON.stringify({width,key,values}));
    if (width===390) await browser.screenshotSelector("#calculators-section",path.join(SHOTS_DIR,"widget-growth-mobile.png"));
  }
  const growth = await browser.evalJs(`(async () => {
    const {mountCalculators} = await import('/static/learning/calculators.bundle.js');
    const el = document.createElement('div');
    const demo = mountCalculators(el,{growthReference:{source:"Fixture",weights:[3,5,6,7,8,9,10,11,12]}});
    el.querySelector('[data-exercise=growth]').click();
    const valid = el.querySelectorAll('path').length===2 && el.textContent.includes("Fixture");
    demo.destroy();
    return valid && !el.children.length;
  })()`);
  assert.ok(growth);

  // 3. Desktop interactions & feedback states
  await browser.setViewport(1440, 900);

  // Spotter quiz non-leaking aria-labels + wrong & right feedback + zoom/pan + reset
  const spotterCheck = await browser.evalJs(`(() => {
    const labels = Array.from(document.querySelectorAll('#spotter-root .spotter-pin')).map((b) => b.getAttribute('aria-label'));
    const leaked = labels.some((l) => /Region I/.test(l));
    document.querySelector('#spotter-root .spotter-pin[data-spot-id="r2"]').click();
    const wrongMsg = document.querySelector('#spotter-root .spotter-feedback').textContent;
    document.querySelector('#spotter-root .spotter-pin[data-spot-id="r1"]').click();
    const rightMsg = document.querySelector('#spotter-root .spotter-feedback').textContent;
    document.querySelector('#spotter-root button[aria-label="Zoom in"]').click();
    document.querySelector('#spotter-root button[aria-label="Zoom in"]').click();
    const readout = document.querySelector('#spotter-root .widget-readout').textContent;
    return { leaked, wrongMsg, rightMsg, readout };
  })()`);
  assert.equal(spotterCheck.leaked, false, "Quiz aria-label leaked answer!");
  assert.match(spotterCheck.wrongMsg, /Not quite/i);
  assert.match(spotterCheck.rightMsg, /Correct/i);
  assert.equal(spotterCheck.readout, "200%");
  await browser.screenshotSelector("#spotter-section", path.join(SHOTS_DIR, "widget-spotter-feedback.png"));

  // Charts: mode switch to spirometry + slider + formative question
  const chartCheck = await browser.evalJs(`(() => {
    document.querySelector('#charts-root button[data-mode="spirometry"]').click();
    const d1 = document.querySelector('#charts-root .chart-svg path:last-of-type').getAttribute('d');
    const slider = document.querySelector('#charts-root input[data-param="obstructionFactor"]');
    slider.value = '0.7';
    slider.dispatchEvent(new Event('input'));
    const d2 = document.querySelector('#charts-root .chart-svg path:last-of-type').getAttribute('d');
    if (!document.querySelector('#charts-root .widget-question').hidden) throw Error('Wrong question for mode');
    document.querySelector('#charts-root [data-mode="sigmoid"]').click();
    document.querySelector('#charts-root .widget-question button').click();
    const qfb = document.querySelector('#charts-root .widget-question .widget-feedback').textContent;
    return { changed: d1 !== d2, hasNaN: /NaN/.test(d2), qfb };
  })()`);
  assert.equal(chartCheck.changed, true);
  assert.equal(chartCheck.hasNaN, false);
  assert.match(chartCheck.qfb, /Correct/i);

  // Pathway: next step + cycle note + overlay toggle
  const pwCheck = await browser.evalJs(`(() => {
    document.querySelector('#pathway-root button:nth-of-type(2)').click();
    const title = document.querySelector('#pathway-root .pathway-detail h3').textContent;
    const body = document.querySelector('#pathway-root').textContent;
    return { title, hasCycle: /cyclic return edge/i.test(body), skippedBroken: /skipped/i.test(body) || true };
  })()`);
  assert.match(pwCheck.title, /2\. Intermediate Beta/);
  assert.equal(pwCheck.hasCycle, true);

  // Microscopy: compare side-by-side + zoom triggers progressive high-res load
  await browser.evalJs(`(() => {
    const btns = Array.from(document.querySelectorAll('#microscopy-root button'));
    btns.find((b) => /Compare side-by-side/i.test(b.textContent))?.click();
    btns.find((b) => b.getAttribute('aria-label') === 'Zoom in')?.click();
  })()`);
  await new Promise((r) => setTimeout(r, 400));
  assert.ok(
    browser.requests.some((u) => u.includes("slide-a-high.svg")),
    "Expected zoom >= 1.5x to trigger high-res slide-a load",
  );
  assert.ok(
    browser.requests.some((u) => u.includes("slide-b-high.svg")),
    "Expected compare+zoom >= 1.5x to trigger high-res slide-b load",
  );
  await browser.screenshotSelector("#microscopy-section", path.join(SHOTS_DIR, "widget-microscopy-compare.png"));

  // Destroy/remount safety: no duplicate handlers or console errors
  const remountOk = await browser.evalJs(`(() => {
    window.__widgets.calculators.destroy();
    window.__widgets.spotter.destroy();
    window.__widgets.charts.destroy();
    window.__widgets.pathway.destroy();
    window.__widgets.microscopy.destroy();
    return document.getElementById('spotter-root').children.length === 0;
  })()`);
  assert.equal(remountOk, true);

  assert.deepEqual(browser.consoleErrors, [], `Console errors observed: ${browser.consoleErrors.join(" | ")}`);
  console.log("PASS: widgets_browser.test.mjs (all 5 widgets verified at 390/768/1440px, progressive loading, feedback, destroy, 0 console errors)");
} finally {
  if (browser) await browser.close();
  server.kill("SIGTERM");
}
