// MEDVED Homepage Interactions — Progressive, lightweight, accessible, reduced-motion aware.

document.body.classList.add("js-ready");

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const finePointer = window.matchMedia("(pointer: fine)");

// ── 1. Floating Navigation Scroll Morph + Mobile Drawer Close ───────────────
const header = document.querySelector(".site-header");
const nav = header?.querySelector("nav");
const navToggle = header?.querySelector(".nav-toggle");

function updateHeaderScroll() {
  if (!header) return;
  header.classList.toggle("is-scrolled", window.scrollY > 36);
}
window.addEventListener("scroll", updateHeaderScroll, { passive: true });
updateHeaderScroll();

if (nav && navToggle) {
  // Close mobile drawer when clicking a link, outside, or pressing Escape.
  nav.querySelectorAll(".links a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.classList.remove("nav-open");
      navToggle.setAttribute("aria-expanded", "false");
    });
  });
  document.addEventListener("click", (e) => {
    if (nav.classList.contains("nav-open") && !header.contains(e.target)) {
      nav.classList.remove("nav-open");
      navToggle.setAttribute("aria-expanded", "false");
    }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav.classList.contains("nav-open")) {
      nav.classList.remove("nav-open");
      navToggle.setAttribute("aria-expanded", "false");
      navToggle.focus();
    }
  });
}

// ── 2. Magnetic Effect on Primary Desktop Buttons ────────────────────────────
if (finePointer.matches && !reducedMotion.matches) {
  document.querySelectorAll("[data-magnetic]").forEach((btn) => {
    btn.addEventListener("pointermove", (e) => {
      if (reducedMotion.matches) return;
      const rect = btn.getBoundingClientRect();
      const dx = (e.clientX - (rect.left + rect.width / 2)) * 0.14;
      const dy = (e.clientY - (rect.top + rect.height / 2)) * 0.18;
      btn.style.transform = `translate3d(${dx.toFixed(2)}px, ${dy.toFixed(2)}px, 0)`;
    });
    btn.addEventListener("pointerleave", () => {
      btn.style.transform = "";
    });
  });
}

// The model index, study tools and workspace previews share keyboard behaviour.
function selectTab(tab, focus = false) {
  for (const item of tab.closest('[role="tablist"]').querySelectorAll('[role="tab"]')) {
    const selected = item === tab;
    item.setAttribute("aria-selected", String(selected));
    item.tabIndex = selected ? 0 : -1;
    document.getElementById(item.getAttribute("aria-controls")).hidden = !selected;
  }
  if (focus) tab.focus();
}

const stackedIndex = window.matchMedia("(max-width: 900px)");
function syncIndexOrientation() {
  document
    .querySelector(".hv-index")
    .setAttribute("aria-orientation", stackedIndex.matches ? "horizontal" : "vertical");
}
syncIndexOrientation();
stackedIndex.addEventListener("change", syncIndexOrientation);

document.querySelectorAll('.hv-study [role="tablist"]').forEach((list) => {
  const tabs = [...list.querySelectorAll('[role="tab"]')];
  tabs.forEach((tab, index) => {
    tab.addEventListener("click", () => selectTab(tab));
    tab.addEventListener("keydown", (event) => {
      const vertical = list.getAttribute("aria-orientation") === "vertical";
      let next;
      switch (event.key) {
        case "Home":
          next = 0;
          break;
        case "End":
          next = tabs.length - 1;
          break;
        case vertical ? "ArrowDown" : "ArrowRight":
          next = (index + 1) % tabs.length;
          break;
        case vertical ? "ArrowUp" : "ArrowLeft":
          next = (index - 1 + tabs.length) % tabs.length;
          break;
        default:
          return;
      }
      event.preventDefault();
      selectTab(tabs[next], true);
    });
  });
});
document.querySelectorAll("[data-role-tab]").forEach((link) => {
  link.addEventListener("click", () => selectTab(document.getElementById(link.dataset.roleTab)));
});
// ── 4. Scroll Reveals & Staggered Delays ─────────────────────────────────────
const revealItems = [...document.querySelectorAll(".hv-reveal")];
revealItems.forEach((el) => {
  const delay = Number(el.dataset.delay) || Number(el.dataset.stagger || 0) * 55;
  el.style.setProperty("--delay", Math.min(delay, 260) + "ms");
});

const revealObserver = new IntersectionObserver(
  (entries, obs) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("is-visible");
      obs.unobserve(entry.target);
    }
  },
  { threshold: 0.12, rootMargin: "0px 0px -40px 0px" },
);
revealItems.forEach((el) => revealObserver.observe(el));

// ── 5. Animated Numerical Counters (Real Database Values) ────────────────────
function animateCounter(el) {
  const target = Number(el.dataset.count);
  if (!Number.isFinite(target) || reducedMotion.matches) return;
  const comma = el.dataset.format === "comma";
  const duration = 950;
  const start = performance.now();
  function frame(now) {
    const p = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - p, 3);
    const val = Math.round(target * eased);
    el.textContent = comma ? val.toLocaleString("en-US") : String(val);
    if (p < 1) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
}

const counterObserver = new IntersectionObserver(
  (entries, obs) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      animateCounter(entry.target);
      obs.unobserve(entry.target);
    }
  },
  { threshold: 0.45 },
);
document.querySelectorAll("[data-count]").forEach((el) => counterObserver.observe(el));

// Study tools
document.querySelectorAll(".hv-layer-toggles button").forEach((btn) => {
  btn.addEventListener("click", () => {
    const next = btn.getAttribute("aria-pressed") !== "true";
    btn.setAttribute("aria-pressed", String(next));
    const layer = document.querySelector(`.hv-layer-${btn.dataset.layer}`);
    if (layer) layer.classList.toggle("is-off", !next);
  });
});

const AI_PRESETS = {
  plane: {
    q: "Which anatomical plane divides the upper and lower parts of the body?",
    a: "The transverse (horizontal) plane separates the body into superior (upper) and inferior (lower) portions.",
    cite: "Anatomical planes · Public sample lesson",
  },
  heart: {
    q: "Which chamber pumps oxygenated blood into the systemic circulation?",
    a: "The left ventricle ejects oxygenated blood through the aortic valve into the aorta to supply the systemic circulation.",
    cite: "Heart study guide · 3D Atlas & Foundations course",
  },
};

const aiUserMsg = document.querySelector("#ai-user-msg");
const aiBotMsg = document.querySelector("#ai-bot-msg");
const aiBotCite = document.querySelector("#ai-bot-cite");
document.querySelectorAll("[data-ai-prompt]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const data = AI_PRESETS[btn.dataset.aiPrompt];
    if (!data || !aiUserMsg || !aiBotMsg) return;
    document.querySelectorAll("[data-ai-prompt]").forEach((other) => {
      other.setAttribute("aria-pressed", String(other === btn));
    });
    aiUserMsg.textContent = data.q;
    aiBotMsg.textContent = data.a;
    if (aiBotCite) aiBotCite.textContent = data.cite;
  });
});

// Sample quiz
const quizDataEl = document.querySelector("#sample-quiz-data");
if (quizDataEl) {
  const questions = JSON.parse(quizDataEl.textContent);
  const topicEl = document.querySelector("#quiz-topic");
  const counterEl = document.querySelector("#quiz-counter");
  const barEl = document.querySelector("#quiz-progress-bar");
  const promptEl = document.querySelector("#quiz-prompt");
  const choicesEl = document.querySelector("#quiz-choices");
  const feedbackEl = document.querySelector("#quiz-feedback");
  const verdictEl = document.querySelector("#quiz-verdict");
  const expEl = document.querySelector("#quiz-explanation");
  const statusEl = document.querySelector("#quiz-status");
  const nextBtn = document.querySelector("#quiz-next");
  const stageEl = document.querySelector("#quiz-stage");
  const doneEl = document.querySelector("#quiz-done");
  const scoreHeading = document.querySelector("#quiz-score-heading");
  const retryBtn = document.querySelector("#quiz-retry");

  const CHECK_SVG = `<svg class="hv-choice-mark" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="#008F83"/><path d="m6.2 10.2 2.4 2.5 5.2-5.4" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const X_SVG = `<svg class="hv-choice-mark" viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="#BF3F33"/><path d="m7 7 6 6m0-6-6 6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>`;

  let qIndex = 0;
  let score = 0;
  let answered = false;

  function renderQuestion() {
    const q = questions[qIndex];
    answered = false;
    stageEl.hidden = false;
    doneEl.hidden = true;
    topicEl.textContent = q.topic || "Sample quiz";
    counterEl.textContent = `Question ${qIndex + 1} of ${questions.length}`;
    barEl.style.width = `${((qIndex + 1) / questions.length) * 100}%`;
    promptEl.textContent = q.prompt;
    choicesEl.replaceChildren();
    feedbackEl.classList.remove("is-open", "is-pass", "is-miss");
    feedbackEl.hidden = true;
    nextBtn.hidden = true;
    statusEl.textContent = "Select an answer.";

    q.choices.forEach((choice) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "hv-choice";
      btn.dataset.key = choice.key;
      const keySpan = document.createElement("span");
      keySpan.className = "hv-choice-key";
      keySpan.textContent = choice.key;
      const textSpan = document.createElement("span");
      textSpan.textContent = choice.label;
      btn.append(keySpan, textSpan);
      btn.addEventListener("click", () => handleChoice(btn, choice.key, q));
      choicesEl.append(btn);
    });
  }

  function handleChoice(selectedBtn, chosenKey, q) {
    if (answered) return;
    answered = true;
    const isCorrect = chosenKey === q.correct;
    if (isCorrect) score += 1;

    choicesEl.querySelectorAll(".hv-choice").forEach((b) => {
      b.disabled = true;
      if (b.dataset.key === q.correct) {
        b.classList.add("is-correct");
        b.insertAdjacentHTML("beforeend", CHECK_SVG);
      } else if (b === selectedBtn && !isCorrect) {
        b.classList.add("is-wrong");
        b.insertAdjacentHTML("beforeend", X_SVG);
      }
    });

    verdictEl.textContent = isCorrect ? "Correct answer" : `Not quite — correct choice is ${q.correct}`;
    expEl.textContent = q.explanation;
    feedbackEl.hidden = false;
    feedbackEl.classList.add(isCorrect ? "is-pass" : "is-miss");
    requestAnimationFrame(() => feedbackEl.classList.add("is-open"));

    const isLast = qIndex === questions.length - 1;
    statusEl.textContent = isCorrect ? "Well spotted." : "Review the explanation above.";
    nextBtn.hidden = false;
    nextBtn.firstChild.textContent = isLast ? "See score" : "Next question";
  }

  nextBtn?.addEventListener("click", () => {
    if (qIndex < questions.length - 1) {
      qIndex += 1;
      renderQuestion();
      promptEl.focus({ preventScroll: true });
    } else {
      stageEl.hidden = true;
      doneEl.hidden = false;
      topicEl.textContent = "Summary";
      counterEl.textContent = `${score} / ${questions.length} correct`;
      scoreHeading.textContent = `You scored ${score} out of ${questions.length}`;
      scoreHeading.focus({ preventScroll: true });
    }
  });

  retryBtn?.addEventListener("click", () => {
    qIndex = 0;
    score = 0;
    renderQuestion();
  });

  if (questions.length) {
    document.querySelector("#sample-quiz").hidden = false;
    renderQuestion();
  }
}

// Back to top
document.querySelector("#back-to-top")?.addEventListener("click", () => {
  window.scrollTo({
    top: 0,
    behavior: reducedMotion.matches ? "auto" : "smooth",
  });
});
