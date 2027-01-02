// Server-authoritative countdown for formative OSCE/OSPE practical stations.
// Anchors to server remaining time + monotonic performance.now() so browser
// clock offsets and background-tab throttling never skew the visible countdown.
// Does NOT announce every second to screen readers; only key threshold transitions.
(() => {
  const clock = document.getElementById("station-clock");
  const status = document.getElementById("station-timer-status");
  if (!clock) return;

  const deadlineMs = Number(clock.dataset.deadlineMs || 0);
  const serverNowMs = Number(clock.dataset.serverNowMs || 0);
  const initialRemaining = Number(clock.dataset.remainingSeconds || 0);
  const initialRemainingMs =
    deadlineMs > 0 && serverNowMs > 0
      ? deadlineMs - serverNowMs
      : initialRemaining * 1000;
  const monotonicStart = performance.now();
  let announcedMinute = Math.ceil(initialRemainingMs / 1000) <= 60;
  let announcedExpiry = initialRemainingMs <= 0;
  let timerId = null;

  function formatDuration(totalSec) {
    const m = Math.floor(totalSec / 60);
    const s = String(totalSec % 60).padStart(2, "0");
    return `${m}:${s}`;
  }

  function update() {
    clearTimeout(timerId);
    const elapsedMs = Math.max(0, performance.now() - monotonicStart);
    const diffSec = Math.ceil((initialRemainingMs - elapsedMs) / 1000);
    if (diffSec > 0) {
      clock.textContent = `${formatDuration(diffSec)} remaining`;
      clock.dataset.state = diffSec <= 60 ? "warning" : "active";
      if (!announcedMinute && diffSec <= 60) {
        announcedMinute = true;
        if (status) {
          status.textContent = "One minute remaining before target practice time ends.";
        }
      }
      timerId = setTimeout(update, 1000);
    } else {
      const overdueSec = Math.abs(diffSec);
      clock.textContent = `Past target time (+${formatDuration(overdueSec)})`;
      clock.dataset.state = "late";
      if (!announcedExpiry) {
        announcedExpiry = true;
        if (status) {
          status.textContent =
            "Target practice time reached. You can finish now or continue with a late practice indicator.";
        }
      }
      timerId = setTimeout(update, 5000);
    }
  }

  document.addEventListener("visibilitychange", update);
  window.addEventListener("pageshow", update);
  window.addEventListener("focus", update);
  update();
})();
