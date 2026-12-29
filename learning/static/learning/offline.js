(function () {
  const SAVED_KEY = "medved_saved_offline";
  const QUEUE_KEY = "medved_sync_queue";

  function readJson(key, fallback) {
    try {
      return JSON.parse(localStorage.getItem(key) || "null") || fallback;
    } catch {
      return fallback;
    }
  }

  function writeJson(key, val) {
    try {
      localStorage.setItem(key, JSON.stringify(val));
    } catch {}
  }

  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("/sw.js", { scope: "/" }).catch(() => {});
  }

  async function saveLessonOffline(btn) {
    const url = btn.dataset.url;
    const title = btn.dataset.title;
    const course = btn.dataset.course;
    const thumb = btn.dataset.thumb;
    const statusEl = document.getElementById("offline-status");
    try {
      const cache = await caches.open("medved-offline-lessons-v1");
      const targets = [url];
      if (thumb) targets.push(thumb);
      await cache.addAll(targets);
      const list = readJson(SAVED_KEY, []).filter((x) => x.url !== url);
      list.unshift({
        url,
        title,
        course,
        savedAt: new Date().toISOString(),
      });
      writeJson(SAVED_KEY, list.slice(0, 40));
      btn.textContent = "Saved for offline study ✓";
      if (statusEl) statusEl.textContent = "Available offline on this device.";
    } catch {
      if (statusEl) statusEl.textContent = "Could not cache lesson in this browser.";
    }
  }

  async function flushSyncQueue() {
    const queue = readJson(QUEUE_KEY, []);
    if (!queue.length || !navigator.onLine) return;
    const csrfInput = document.querySelector("[name=csrfmiddlewaretoken]");
    if (!csrfInput) return;
    try {
      const resp = await fetch("/api/offline-sync/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfInput.value,
        },
        body: JSON.stringify({ items: queue }),
      });
      if (resp.ok) {
        writeJson(QUEUE_KEY, []);
        const note = document.getElementById("offline-sync-note");
        if (note) {
          note.textContent = "Offline lesson progress synced.";
          note.hidden = false;
        }
      }
    } catch {}
  }

  document.addEventListener("DOMContentLoaded", () => {
    const saveBtn = document.getElementById("save-offline-btn");
    if (saveBtn && "caches" in window) {
      const saved = readJson(SAVED_KEY, []);
      if (saved.some((x) => x.url === saveBtn.dataset.url)) {
        saveBtn.textContent = "Saved for offline study ✓";
      }
      saveBtn.addEventListener("click", () => saveLessonOffline(saveBtn));
    }

    const completeForm = document.getElementById("lesson-complete-form");
    if (completeForm) {
      completeForm.addEventListener("submit", (e) => {
        if (navigator.onLine) return;
        e.preventDefault();
        const btn = completeForm.querySelector("[name=mark_complete]");
        const lessonId = Number(completeForm.dataset.lessonId);
        const completed = btn ? btn.value === "1" : true;
        const queue = readJson(QUEUE_KEY, []).filter(
          (item) => item.lesson_id !== lessonId,
        );
        queue.push({
          lesson_id: lessonId,
          completed,
          client_timestamp: new Date().toISOString(),
        });
        writeJson(QUEUE_KEY, queue);
        const statusEl = document.getElementById("offline-status");
        if (statusEl) {
          statusEl.textContent =
            "Offline: progress queued and will sync automatically when online.";
        }
      });
    }

    const listEl = document.getElementById("offline-saved-list");
    if (listEl) {
      const saved = readJson(SAVED_KEY, []);
      if (!saved.length) {
        listEl.innerHTML =
          '<p class="empty-note">No lessons saved for offline study yet. Open any enrolled or sample lesson and select “Save for offline study”.</p>';
      } else {
        listEl.innerHTML = saved
          .map(
            (item) =>
              `<div class="lesson-row"><div><a href="${item.url}" class="lesson-title">${item.title}</a><div class="lesson-meta"><span>${item.course}</span></div></div><a class="button secondary" href="${item.url}">Open offline</a></div>`,
          )
          .join("");
      }
      const qEl = document.getElementById("offline-queue-status");
      if (qEl) {
        const q = readJson(QUEUE_KEY, []);
        qEl.textContent = q.length
          ? `${q.length} offline progress update(s) waiting to sync.`
          : "All progress is synced.";
      }
    }

    flushSyncQueue();
  });

  window.addEventListener("online", flushSyncQueue);
})();
