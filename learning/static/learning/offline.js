(function () {
  const BATCH_SIZE = 50;
  const LEGACY_SAVED_KEY = "medved_saved_offline";
  const LEGACY_QUEUE_KEY = "medved_sync_queue";
  const LEGACY_CACHE_NAME = "medved-offline-lessons-v1";
  const CACHE_PREFIX = "medved-offline-lessons-v2:";
  const TERMINAL_SKIP_REASONS = new Set([
    "duplicate_event",
    "stale_event",
    "not_enrolled",
    "quiz_required",
    "lesson_unavailable",
    "invalid_lesson",
    "invalid_item",
  ]);

  const body = document.body;
  const USER_SCOPE = (body && body.dataset.userScope) || "guest";
  const IS_AUTHENTICATED = Boolean(body && body.dataset.authenticated === "1");

  const LAST_SCOPE_KEY = "medved_last_user_scope";
  const SAVED_KEY = `medved_saved_offline:${USER_SCOPE}`;
  const QUEUE_KEY = `medved_sync_queue:${USER_SCOPE}`;
  const META_KEY = `medved_sync_meta:${USER_SCOPE}`;
  const CACHE_NAME = `${CACHE_PREFIX}${USER_SCOPE}`;

  let syncing = false;

  function readJson(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      if (!raw) return fallback;
      return JSON.parse(raw) ?? fallback;
    } catch {
      return fallback;
    }
  }

  function writeJson(key, val) {
    try {
      localStorage.setItem(key, JSON.stringify(val));
    } catch {}
  }

  function removeKey(key) {
    try {
      localStorage.removeItem(key);
    } catch {}
  }

  function makeEventId() {
    if (window.crypto && typeof window.crypto.randomUUID === "function") {
      return window.crypto.randomUUID();
    }
    return `evt-${Date.now()}-${Math.random().toString(36).slice(2, 12)}`;
  }

  function cleanupLegacyStorage() {
    removeKey(LEGACY_SAVED_KEY);
    removeKey(LEGACY_QUEUE_KEY);
    if ("caches" in window) {
      caches.delete(LEGACY_CACHE_NAME).catch(() => {});
    }
  }

  function getCsrfToken() {
    const input = document.querySelector("[name=csrfmiddlewaretoken]");
    if (input && input.value) return input.value;
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : "";
  }

  function notifyServiceWorker(msg) {
    if (!("serviceWorker" in navigator)) return;
    const send = (sw) => {
      try {
        sw.postMessage(msg);
      } catch {}
    };
    if (navigator.serviceWorker.controller) {
      send(navigator.serviceWorker.controller);
    }
    navigator.serviceWorker.ready
      .then((reg) => {
        if (reg.active) send(reg.active);
      })
      .catch(() => {});
  }

  function updateConnectionUI() {
    const badge = document.getElementById("offline-conn-badge");
    if (!badge) return;
    if (navigator.onLine) {
      badge.textContent = "Online";
      badge.className = "pill pill-approved";
    } else {
      badge.textContent = "Offline";
      badge.className = "pill pill-pending";
    }
  }

  function setStatusMessage(id, text, show) {
    const el = document.getElementById(id);
    if (!el) return;
    el.textContent = text || "";
    el.hidden = !show;
  }

  function formatTimestamp(iso) {
    if (!iso) return "Never";
    const dt = new Date(iso);
    if (Number.isNaN(dt.getTime())) return "Never";
    return dt.toLocaleString();
  }

  function renderOfflineSummary() {
    const pendingEl = document.getElementById("offline-pending-count");
    const lastSyncEl = document.getElementById("offline-last-sync");
    const qEl = document.getElementById("offline-queue-status");
    const syncBtn = document.getElementById("offline-sync-btn");
    const queue = readJson(QUEUE_KEY, []);
    const meta = readJson(META_KEY, {});

    if (pendingEl) pendingEl.textContent = String(queue.length);
    if (lastSyncEl) lastSyncEl.textContent = formatTimestamp(meta.lastSyncedAt);
    if (qEl) {
      if (!queue.length) {
        qEl.textContent = meta.lastSyncedAt
          ? "All offline progress updates are synchronized."
          : "No pending offline progress updates.";
      } else if (!navigator.onLine) {
        qEl.textContent = `${queue.length} update(s) queued while offline. They will sync when you reconnect.`;
      } else {
        qEl.textContent = `${queue.length} pending update(s) waiting to synchronize.`;
      }
    }
    if (syncBtn && IS_AUTHENTICATED) {
      syncBtn.disabled = syncing || !navigator.onLine || queue.length === 0;
      syncBtn.textContent = syncing
        ? "Synchronizing…"
        : queue.length
          ? `Sync ${queue.length} pending update${queue.length === 1 ? "" : "s"}`
          : "All progress synced";
    }
    if (meta.lastError) {
      setStatusMessage("offline-sync-error", meta.lastError, true);
    } else {
      setStatusMessage("offline-sync-error", "", false);
    }
  }

  async function removeSavedLesson(offlineUrl, liveUrl) {
    try {
      if ("caches" in window) {
        const cache = await caches.open(CACHE_NAME);
        await cache.delete(offlineUrl);
        if (liveUrl) await cache.delete(liveUrl);
      }
    } catch {}
    const list = readJson(SAVED_KEY, []).filter(
      (item) => (item.offlineUrl || item.url) !== offlineUrl,
    );
    writeJson(SAVED_KEY, list);
    renderSavedList();
  }

  async function clearAllSavedLessons() {
    if ("caches" in window) {
      try {
        await caches.delete(CACHE_NAME);
      } catch {}
    }
    removeKey(SAVED_KEY);
    renderSavedList();
    setStatusMessage(
      "offline-sync-note",
      "Removed saved offline lesson copies for this account.",
      true,
    );
  }

  function renderSavedList() {
    const listEl = document.getElementById("offline-saved-list");
    if (!listEl) return;
    listEl.innerHTML = "";
    const saved = readJson(SAVED_KEY, []);
    if (!saved.length) {
      const p = document.createElement("p");
      p.className = "empty-note";
      p.textContent =
        "No lessons saved for offline study in this account yet. Open any accessible lesson and select “Save for offline study”.";
      listEl.appendChild(p);
      return;
    }

    saved.forEach((item) => {
      const row = document.createElement("div");
      row.className = "lesson-row";

      const info = document.createElement("div");
      const titleLink = document.createElement("a");
      titleLink.className = "lesson-title";
      titleLink.href = item.offlineUrl || item.url;
      titleLink.textContent = item.title || "Saved lesson";
      info.appendChild(titleLink);

      const meta = document.createElement("div");
      meta.className = "lesson-meta";
      const courseSpan = document.createElement("span");
      courseSpan.textContent = item.course || "";
      meta.appendChild(courseSpan);
      if (item.savedAt) {
        const timeSpan = document.createElement("span");
        timeSpan.className = "muted-text";
        timeSpan.textContent = ` · Saved ${formatTimestamp(item.savedAt)}`;
        meta.appendChild(timeSpan);
      }
      info.appendChild(meta);

      const actions = document.createElement("div");
      actions.className = "card-actions";

      const openLink = document.createElement("a");
      openLink.className = "button secondary btn-sm";
      openLink.href = item.offlineUrl || item.url;
      openLink.textContent = "Open offline";
      actions.appendChild(openLink);

      const removeBtn = document.createElement("button");
      removeBtn.type = "button";
      removeBtn.className = "button danger-soft btn-sm";
      removeBtn.textContent = "Remove";
      removeBtn.addEventListener("click", () =>
        removeSavedLesson(item.offlineUrl || item.url, item.url),
      );
      actions.appendChild(removeBtn);

      row.appendChild(info);
      row.appendChild(actions);
      listEl.appendChild(row);
    });
  }

  async function saveLessonOffline(btn) {
    const liveUrl = btn.dataset.url;
    const offlineUrl = btn.dataset.offlineUrl || liveUrl;
    const lessonId = Number(btn.dataset.lessonId || 0);
    const title = btn.dataset.title;
    const course = btn.dataset.course;
    const thumb = btn.dataset.thumb;
    const statusEl = document.getElementById("offline-status");
    try {
      const cache = await caches.open(CACHE_NAME);
      const resp = await fetch(offlineUrl, { credentials: "same-origin" });
      if (!resp.ok) {
        throw new Error(`HTTP ${resp.status}`);
      }
      await cache.put(offlineUrl, resp.clone());
      if (thumb) {
        try {
          const thumbResp = await fetch(thumb);
          if (thumbResp.ok) await cache.put(thumb, thumbResp.clone());
        } catch {}
      }
      const list = readJson(SAVED_KEY, []).filter(
        (x) => (x.offlineUrl || x.url) !== offlineUrl,
      );
      list.unshift({
        lessonId,
        url: liveUrl,
        offlineUrl,
        title,
        course,
        savedAt: new Date().toISOString(),
      });
      writeJson(SAVED_KEY, list.slice(0, 40));
      btn.textContent = "Saved for offline study ✓";
      if (statusEl) {
        statusEl.textContent =
          "Clean lesson copy saved privately for this account (no personal dashboard data cached).";
      }
    } catch {
      if (statusEl) {
        statusEl.textContent =
          "Could not save lesson for offline study in this browser.";
      }
    }
  }

  async function flushSyncQueue(manual) {
    if (syncing) return;
    let queue = readJson(QUEUE_KEY, []);
    if (!queue.length) {
      renderOfflineSummary();
      return;
    }
    if (!IS_AUTHENTICATED) {
      if (manual) {
        window.location.href = "/login/?next=/offline/";
      }
      renderOfflineSummary();
      return;
    }
    if (!navigator.onLine) {
      const meta = readJson(META_KEY, {});
      meta.lastError = "You are offline. Queued updates remain saved for retry.";
      writeJson(META_KEY, meta);
      renderOfflineSummary();
      return;
    }
    const csrfToken = getCsrfToken();
    if (!csrfToken) {
      const meta = readJson(META_KEY, {});
      meta.lastError =
        "Security token unavailable on this page. Open the Offline page while online to retry.";
      writeJson(META_KEY, meta);
      renderOfflineSummary();
      return;
    }

    syncing = true;
    renderOfflineSummary();
    let totalSynced = 0;
    let totalSkipped = 0;
    let totalFailed = 0;
    let quizBlocked = 0;
    let lastError = "";

    try {
      while (queue.length > 0 && navigator.onLine) {
        const batch = queue.slice(0, BATCH_SIZE);
        const resp = await fetch("/api/offline-sync/", {
          method: "POST",
          credentials: "same-origin",
          headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": csrfToken,
          },
          body: JSON.stringify({ items: batch }),
        });

        const contentType = resp.headers.get("content-type") || "";
        if (resp.status === 401 || resp.status === 403 || !contentType.includes("application/json")) {
          lastError =
            resp.status === 401
              ? "Your session expired. Sign in again to synchronize your pending updates — none were discarded."
              : "Synchronization could not be completed. Pending updates remain saved for retry.";
          break;
        }
        if (!resp.ok) {
          lastError = `Server returned HTTP ${resp.status}. Pending updates remain saved for retry.`;
          break;
        }

        const data = await resp.json();
        if (!Array.isArray(data.synced) || !Array.isArray(data.skipped)) {
          lastError = "Unexpected sync response. Pending updates remain saved.";
          break;
        }

        const acknowledgedIds = new Set();
        data.synced.forEach((entry) => {
          if (entry && entry.client_event_id) {
            acknowledgedIds.add(String(entry.client_event_id));
            totalSynced += 1;
          }
        });
        data.skipped.forEach((entry) => {
          if (entry && entry.client_event_id && TERMINAL_SKIP_REASONS.has(entry.reason)) {
            acknowledgedIds.add(String(entry.client_event_id));
            totalSkipped += 1;
            if (entry.reason === "quiz_required") quizBlocked += 1;
          }
        });
        const failedCount = Array.isArray(data.failed) ? data.failed.length : 0;
        totalFailed += failedCount;

        // Safety: if a batch returned zero acknowledged IDs, stop looping to prevent infinite retries
        if (acknowledgedIds.size === 0) {
          lastError =
            failedCount > 0
              ? `${failedCount} update(s) failed temporarily and remain queued for retry.`
              : "Updates could not be acknowledged and remain queued for retry.";
          break;
        }

        queue = readJson(QUEUE_KEY, []).filter(
          (item) => !acknowledgedIds.has(String(item.client_event_id)),
        );
        writeJson(QUEUE_KEY, queue);
      }
    } catch {
      lastError = "Network error during sync. Pending updates remain saved for retry.";
    } finally {
      syncing = false;
    }

    const meta = readJson(META_KEY, {});
    if (totalSynced > 0 || (totalSkipped > 0 && !lastError)) {
      meta.lastSyncedAt = new Date().toISOString();
    }
    meta.lastError = lastError;
    if (!lastError && totalFailed > 0) {
      meta.lastError = `${totalFailed} update(s) failed temporarily and will retry later.`;
    }
    writeJson(META_KEY, meta);

    if (totalSynced > 0 || totalSkipped > 0) {
      const parts = [];
      if (totalSynced > 0) parts.push(`${totalSynced} synced`);
      if (totalSkipped > 0) parts.push(`${totalSkipped} skipped`);
      if (quizBlocked > 0) {
        parts.push(`${quizBlocked} require submitting the lesson quiz online`);
      }
      setStatusMessage(
        "offline-sync-note",
        `Offline sync complete: ${parts.join(", ")}.`,
        true,
      );
    }
    renderOfflineSummary();
  }

  function clearPrivateCacheForScope(scope) {
    if (!scope || !scope.startsWith("user:")) return;
    removeKey(`medved_saved_offline:${scope}`);
    if ("caches" in window) {
      caches.delete(`${CACHE_PREFIX}${scope}`).catch(() => {});
    }
    notifyServiceWorker({ type: "CLEAR_PRIVATE_CACHE", scope });
  }

  function clearPrivateCacheOnLogout() {
    clearPrivateCacheForScope(USER_SCOPE);
    removeKey(LAST_SCOPE_KEY);
  }

  function enforceScopeTransitionCleanup() {
    try {
      const prevScope = localStorage.getItem(LAST_SCOPE_KEY) || "";
      if (prevScope && prevScope !== USER_SCOPE && prevScope.startsWith("user:")) {
        clearPrivateCacheForScope(prevScope);
      }
      if (USER_SCOPE.startsWith("user:")) {
        localStorage.setItem(LAST_SCOPE_KEY, USER_SCOPE);
      } else {
        localStorage.removeItem(LAST_SCOPE_KEY);
      }
    } catch {}
  }

  cleanupLegacyStorage();
  enforceScopeTransitionCleanup();
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker
      .register("/sw.js", { scope: "/" })
      .then(() => notifyServiceWorker({ type: "SET_SCOPE", scope: USER_SCOPE }))
      .catch(() => {});
  }

  document.addEventListener("DOMContentLoaded", () => {
    notifyServiceWorker({ type: "SET_SCOPE", scope: USER_SCOPE });
    updateConnectionUI();

    const logoutForm = document.getElementById("logout-form");
    if (logoutForm) {
      logoutForm.addEventListener("submit", () => {
        clearPrivateCacheOnLogout();
      });
    }

    const saveBtn = document.getElementById("save-offline-btn");
    if (saveBtn && "caches" in window) {
      const saved = readJson(SAVED_KEY, []);
      const targetUrl = saveBtn.dataset.offlineUrl || saveBtn.dataset.url;
      if (saved.some((x) => (x.offlineUrl || x.url) === targetUrl)) {
        saveBtn.textContent = "Saved for offline study ✓";
      }
      saveBtn.addEventListener("click", () => saveLessonOffline(saveBtn));
    }

    const completeForm = document.getElementById("lesson-complete-form");
    if (completeForm) {
      completeForm.addEventListener("submit", (e) => {
        if (navigator.onLine) return;
        e.preventDefault();
        if (completeForm.dataset.hasQuiz === "1") {
          const statusEl = document.getElementById("offline-status");
          if (statusEl) {
            statusEl.textContent =
              "This lesson requires completing its graded quiz online.";
          }
          return;
        }
        const btn = completeForm.querySelector("[name=mark_complete]");
        const lessonId = Number(completeForm.dataset.lessonId);
        const completed = btn ? btn.value === "1" : true;
        const queue = readJson(QUEUE_KEY, []).filter(
          (item) => Number(item.lesson_id) !== lessonId,
        );
        queue.push({
          client_event_id: makeEventId(),
          lesson_id: lessonId,
          completed,
          client_timestamp: new Date().toISOString(),
        });
        writeJson(QUEUE_KEY, queue);
        const statusEl = document.getElementById("offline-status");
        if (statusEl) {
          statusEl.textContent =
            "Offline: progress queued privately for this account and will sync when online.";
        }
      });
    }

    const syncBtn = document.getElementById("offline-sync-btn");
    if (syncBtn) {
      syncBtn.addEventListener("click", () => flushSyncQueue(true));
    }
    const clearBtn = document.getElementById("offline-clear-cache-btn");
    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        if (window.confirm("Remove all locally cached lesson copies for this account?")) {
          clearAllSavedLessons();
        }
      });
    }

    renderSavedList();
    renderOfflineSummary();
    if (IS_AUTHENTICATED) {
      flushSyncQueue(false);
    }
  });

  window.addEventListener("online", () => {
    updateConnectionUI();
    renderOfflineSummary();
    if (IS_AUTHENTICATED) {
      flushSyncQueue(false);
    }
  });
  window.addEventListener("offline", () => {
    updateConnectionUI();
    renderOfflineSummary();
  });

  // Expose minimal debug-free helper for unit/browser testing
  window.MEDVED_OFFLINE = {
    scope: USER_SCOPE,
    flushSyncQueue,
    renderSavedList,
    renderOfflineSummary,
  };
})();
