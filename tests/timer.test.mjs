import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import vm from "node:vm";

test("MBBS-042 countdown catches up after hidden tabs and stops at zero", () => {
  const script = readFileSync(
    new URL("../learning/static/learning/practice-timer.js", import.meta.url),
    "utf8",
  );
  const clock = { dataset: { seconds: "121" } },
    note = {};
  let now = 0,
    callback,
    resume;
  vm.runInNewContext(script, {
    Date: { now: () => now },
    document: {
      getElementById: (id) => (id === "practice-timer" ? clock : note),
      addEventListener: (name, fn) => {
        if (name === "visibilitychange") resume = fn;
      },
    },
    window: { addEventListener() {} },
    setTimeout(fn) {
      callback = fn;
    },
    clearTimeout() {
      callback = null;
    },
  });
  assert.equal(clock.textContent, "2:01 left");
  now = 1000;
  callback();
  assert.equal(clock.textContent, "2:00 left");
  now = 119501;
  resume();
  assert.equal(clock.textContent, "0:02 left");
  now = 130000;
  resume();
  assert.equal(clock.textContent, "0:00 left");
  assert.match(note.textContent, /Time is up/);
  assert.equal(callback, null);
});
