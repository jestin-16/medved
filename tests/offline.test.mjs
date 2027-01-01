import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import vm from "node:vm";

const flushMicrotasks = () => new Promise((r) => setTimeout(r, 0));
const OFFLINE_JS = fs.readFileSync(
  path.resolve(process.cwd(), "learning/static/learning/offline.js"),
  "utf8",
);

function createSandbox({
  scope = "user:1",
  authenticated = true,
  online = true,
  initialStorage = {},
  initialCaches = {},
  fetchHandler = async () => ({
    ok: true,
    status: 200,
    headers: { get: () => "application/json" },
    json: async () => ({ synced: [], skipped: [], failed: [] }),
  }),
} = {}) {
  const storage = new Map(Object.entries(initialStorage));
  const cachesStore = new Map();
  for (const [k, entries] of Object.entries(initialCaches)) {
    cachesStore.set(k, new Map(Object.entries(entries)));
  }
  const swMessages = [];
  const domListeners = new Map();
  const winListeners = new Map();
  const elements = new Map();

  const makeEl = (id, attrs = {}) => ({
    id,
    textContent: "",
    innerHTML: "",
    hidden: false,
    disabled: false,
    value: attrs.value || "test-csrf",
    dataset: attrs.dataset || {},
    appendChild() {},
    addEventListener() {},
    querySelector: () => null,
  });
  for (const id of [
    "offline-conn-badge",
    "offline-pending-count",
    "offline-last-sync",
    "offline-queue-status",
    "offline-sync-btn",
    "offline-sync-error",
    "offline-sync-note",
    "offline-saved-list",
    "offline-status",
    "logout-form",
  ]) {
    elements.set(id, makeEl(id));
  }

  const localStorage = {
    getItem: (k) => (storage.has(k) ? storage.get(k) : null),
    setItem: (k, v) => storage.set(k, String(v)),
    removeItem: (k) => storage.delete(k),
  };
  const caches = {
    open: async (name) => {
      if (!cachesStore.has(name)) cachesStore.set(name, new Map());
      const bucket = cachesStore.get(name);
      return {
        put: async (k, v) => bucket.set(k, v),
        match: async (k) => bucket.get(k),
        delete: async (k) => bucket.delete(k),
      };
    },
    delete: async (name) => cachesStore.delete(name),
  };

  const navigator = {
    onLine: online,
    serviceWorker: {
      controller: { postMessage: (msg) => swMessages.push(msg) },
      register: async () => ({ active: { postMessage: (msg) => swMessages.push(msg) } }),
      ready: Promise.resolve({ active: { postMessage: (msg) => swMessages.push(msg) } }),
    },
  };

  const document = {
    body: { dataset: { userScope: scope, authenticated: authenticated ? "1" : "0" } },
    cookie: "csrftoken=test-csrf",
    getElementById: (id) => elements.get(id) || null,
    querySelector: (sel) => (sel === "[name=csrfmiddlewaretoken]" ? { value: "test-csrf" } : null),
    createElement: (tag) => makeEl(tag),
    addEventListener: (evt, fn) => {
      if (!domListeners.has(evt)) domListeners.set(evt, []);
      domListeners.get(evt).push(fn);
    },
  };

  const windowObj = {
    location: { href: "/offline/" },
    caches,
    localStorage,
    navigator,
    crypto: { randomUUID: () => `uuid-${Math.random().toString(16).slice(2)}` },
    confirm: () => true,
    addEventListener: (evt, fn) => {
      if (!winListeners.has(evt)) winListeners.set(evt, []);
      winListeners.get(evt).push(fn);
    },
  };

  const sandbox = {
    window: windowObj,
    document,
    localStorage,
    caches,
    navigator,
    fetch: fetchHandler,
    URL,
    Date,
    Set,
    Map,
    Array,
    JSON,
    Number,
    String,
    Boolean,
    Promise,
    console,
    setTimeout,
    clearTimeout,
  };
  vm.runInNewContext(OFFLINE_JS, sandbox, { filename: "offline.js" });
  return { sandbox, storage, cachesStore, swMessages, domListeners, winListeners, elements, navigator, windowObj };
}

test("MBBS-003: account switching purges previous user private cache and preserves new user", async () => {
  const ctx = createSandbox({
    scope: "user:2",
    initialStorage: {
      medved_last_user_scope: "user:1",
      "medved_saved_offline:user:1": JSON.stringify([{ title: "User 1 Private" }]),
      "medved_saved_offline:user:2": JSON.stringify([{ title: "User 2 Saved" }]),
    },
    initialCaches: {
      "medved-offline-lessons-v2:user:1": { "/lessons/1/offline-content/": "u1" },
      "medved-offline-lessons-v2:user:2": { "/lessons/2/offline-content/": "u2" },
    },
  });
  await flushMicrotasks();
  assert.equal(ctx.storage.has("medved_saved_offline:user:1"), false);
  assert.equal(ctx.cachesStore.has("medved-offline-lessons-v2:user:1"), false);
  assert.equal(ctx.storage.has("medved_saved_offline:user:2"), true);
  assert.equal(ctx.cachesStore.has("medved-offline-lessons-v2:user:2"), true);
  assert.equal(ctx.storage.get("medved_last_user_scope"), "user:2");
  assert.ok(ctx.swMessages.some((m) => m.type === "CLEAR_PRIVATE_CACHE" && m.scope === "user:1"));
});

test("MBBS-003: 401 unauthorized response preserves queued offline updates", async () => {
  const queued = [{ client_event_id: "evt-1", lesson_id: 1, completed: true }];
  const ctx = createSandbox({
    scope: "user:1",
    initialStorage: { "medved_sync_queue:user:1": JSON.stringify(queued) },
    fetchHandler: async () => ({
      ok: false,
      status: 401,
      headers: { get: () => "application/json" },
      json: async () => ({ code: "auth_required" }),
    }),
  });
  await ctx.windowObj.MEDVED_OFFLINE.flushSyncQueue(false);
  const after = JSON.parse(ctx.storage.get("medved_sync_queue:user:1"));
  assert.equal(after.length, 1);
  assert.equal(after[0].client_event_id, "evt-1");
  assert.match(ctx.elements.get("offline-sync-error").textContent, /session expired/i);
});

test("MBBS-003: 50-item batching splits 55 updates across two requests", async () => {
  const queued = Array.from({ length: 55 }, (_, i) => ({
    client_event_id: `evt-${i}`,
    lesson_id: i + 1,
    completed: true,
  }));
  const batchSizes = [];
  const ctx = createSandbox({
    scope: "user:1",
    initialStorage: { "medved_sync_queue:user:1": JSON.stringify(queued) },
    fetchHandler: async (_url, opts) => {
      const payload = JSON.parse(opts.body);
      batchSizes.push(payload.items.length);
      return {
        ok: true,
        status: 200,
        headers: { get: () => "application/json" },
        json: async () => ({
          synced: payload.items.map((item) => ({
            client_event_id: item.client_event_id,
            status: "synced",
          })),
          skipped: [],
          failed: [],
        }),
      };
    },
  });
  await ctx.windowObj.MEDVED_OFFLINE.flushSyncQueue(false);
  assert.deepEqual(batchSizes, [50, 5]);
  assert.deepEqual(JSON.parse(ctx.storage.get("medved_sync_queue:user:1")), []);
});

test("MBBS-003: duplicate, stale, and quiz_required skips acknowledged; failed items stay queued", async () => {
  const queued = [
    { client_event_id: "dup", lesson_id: 1, completed: true },
    { client_event_id: "stale", lesson_id: 2, completed: true },
    { client_event_id: "quiz", lesson_id: 3, completed: true },
    { client_event_id: "tmp-fail", lesson_id: 4, completed: true },
  ];
  const ctx = createSandbox({
    scope: "user:1",
    initialStorage: { "medved_sync_queue:user:1": JSON.stringify(queued) },
    fetchHandler: async (_url, opts) => {
      const ids = new Set(JSON.parse(opts.body).items.map((x) => x.client_event_id));
      return {
        ok: true,
        status: 200,
        headers: { get: () => "application/json" },
        json: async () => ({
          synced: [],
          skipped: [
            { client_event_id: "dup", reason: "duplicate_event" },
            { client_event_id: "stale", reason: "stale_event" },
            { client_event_id: "quiz", reason: "quiz_required" },
          ].filter((e) => ids.has(e.client_event_id)),
          failed: [{ client_event_id: "tmp-fail", reason: "server_error" }].filter((e) =>
            ids.has(e.client_event_id),
          ),
        }),
      };
    },
  });
  await ctx.windowObj.MEDVED_OFFLINE.flushSyncQueue(false);
  const remaining = JSON.parse(ctx.storage.get("medved_sync_queue:user:1"));
  assert.deepEqual(remaining.map((r) => r.client_event_id), ["tmp-fail"]);
  assert.match(ctx.elements.get("offline-sync-note").textContent, /quiz online/i);
});

test("MBBS-003: reconnection event triggers automatic sync and zero-ack stops infinite loop", async () => {
  let calls = 0;
  const queued = [{ client_event_id: "stuck", lesson_id: 1, completed: true }];
  const ctx = createSandbox({
    scope: "user:1",
    online: false,
    initialStorage: { "medved_sync_queue:user:1": JSON.stringify(queued) },
    fetchHandler: async () => {
      calls += 1;
      return {
        ok: true,
        status: 200,
        headers: { get: () => "application/json" },
        json: async () => ({ synced: [], skipped: [], failed: [] }),
      };
    },
  });
  // Online handler fires after reconnecting.
  ctx.navigator.onLine = true;
  for (const fn of ctx.winListeners.get("online") || []) fn();
  await flushMicrotasks();
  assert.equal(calls, 1);
  assert.equal(JSON.parse(ctx.storage.get("medved_sync_queue:user:1")).length, 1);
});

test("MBBS-003: logout form submit clears private cache and posts CLEAR_PRIVATE_CACHE", async () => {
  const submitHandlers = [];
  const ctx = createSandbox({
    scope: "user:7",
    initialStorage: {
      medved_last_user_scope: "user:7",
      "medved_saved_offline:user:7": JSON.stringify([{ title: "Private" }]),
    },
    initialCaches: {
      "medved-offline-lessons-v2:user:7": { "/lessons/7/offline-content/": "u7" },
    },
  });
  ctx.elements.get("logout-form").addEventListener = (evt, fn) => {
    if (evt === "submit") submitHandlers.push(fn);
  };
  for (const fn of ctx.domListeners.get("DOMContentLoaded") || []) fn();
  submitHandlers.forEach((fn) => fn());
  await flushMicrotasks();
  assert.equal(ctx.storage.has("medved_saved_offline:user:7"), false);
  assert.equal(ctx.storage.has("medved_last_user_scope"), false);
  assert.equal(ctx.cachesStore.has("medved-offline-lessons-v2:user:7"), false);
  assert.ok(ctx.swMessages.some((m) => m.type === "CLEAR_PRIVATE_CACHE" && m.scope === "user:7"));
});
