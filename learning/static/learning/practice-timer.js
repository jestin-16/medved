// The server keeps the start time. Recompute on each tick so background tabs
// catch up without counting missed intervals or submitting unfinished work.
(() => {
  const clock = document.getElementById("practice-timer");
  const note = document.getElementById("timer-note");
  const end = Date.now() + Number(clock.dataset.seconds) * 1000;
  let tick;
  function update() {
    clearTimeout(tick);
    const remaining = Math.max(0, Math.ceil((end - Date.now()) / 1000));
    const minutes = Math.floor(remaining / 60);
    const seconds = String(remaining % 60).padStart(2, "0");
    clock.textContent = minutes + ":" + seconds + " left";
    if (remaining) {
      tick = setTimeout(update, 1000);
    } else {
      note.textContent = "Time is up. Finish your answers and submit for feedback.";
    }
  }
  document.addEventListener("visibilitychange", update);
  window.addEventListener("pageshow", update);
  update();
})();
