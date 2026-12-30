// MEDVED Homepage Interactions — Progressive, lightweight, accessible, reduced-motion aware.
// All essential links and poster fallbacks work seamlessly even without WebGL or JS.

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

// ── 3. Sliding Pill Helper ───────────────────────────────────────────────────
function movePill(container, activeEl, pill) {
  if (!container || !activeEl || !pill) return;
  const cRect = container.getBoundingClientRect();
  const aRect = activeEl.getBoundingClientRect();
  pill.style.width = `${aRect.width}px`;
  pill.style.transform = `translateX(${aRect.left - cRect.left + container.scrollLeft}px)`;
}

// ── 4. Hero Interactive 3D Anatomy Showcase ──────────────────────────────────
const hero = document.querySelector(".hv-hero");
const display = document.querySelector(".hv-display");
const canvas = document.querySelector("#organ");
const poster = document.querySelector("#poster");
const hotspotLayer = document.querySelector("#hotspots");
const leaders = document.querySelector(".hv-leaders");
const stageHint = document.querySelector(".hv-stage-hint");
const posterHint = document.querySelector(".hv-poster-hint");
const showLabels = window.matchMedia("(min-width: 1100px)");
const pinCard = document.querySelector("#pin-card");
const pinTag = document.querySelector("#pin-tag");
const pinTitle = document.querySelector("#pin-title");
const pinDesc = document.querySelector("#pin-desc");
const pinLink = document.querySelector("#pin-link");
const pinClose = document.querySelector("#pin-close");
const switcher = document.querySelector(".hv-model-switcher");
const switchPill = document.querySelector(".hv-switch-pill");
const modelLinks = [...document.querySelectorAll(".hv-model-switcher a")];
const motionBtn = document.querySelector("#motion");
const resetBtn = document.querySelector("#reset-view");
const openAtlasBtn = document.querySelector("#open-atlas");
const announceEl = document.querySelector("#announcement");

const HOTSPOTS = {
  heart: [
    {
      id: "FJ3411",
      name: "Aortic arch",
      tag: "Arterial outflow",
      label: [6, 16],
      fallback: [0.51, 0.2],
      desc: "Major curved artery leaving the heart that distributes oxygenated blood to the head, arms, and descending body.",
    },
    {
      id: "FJ2966",
      name: "Pulmonary trunk",
      tag: "Pulmonary vessel",
      label: [94, 24],
      fallback: [0.6, 0.34],
      desc: "Carries deoxygenated blood from the right ventricle and branches toward the left and right lungs.",
    },
    {
      id: "FJ2428",
      name: "Ventricular wall",
      tag: "Myocardium",
      label: [95, 91],
      fallback: [0.64, 0.67],
      desc: "Thick muscular myocardium driving high-pressure contraction to pump blood through the systemic circuit.",
    },
  ],
  brain: [
    {
      id: "FJ1788",
      name: "Frontal gyrus",
      tag: "Cerebral cortex",
      label: [94, 18],
      fallback: [0.56, 0.27],
      desc: "Folded anterior cortical ridge involved in executive planning, decision making, and motor control.",
    },
    {
      id: "FJ1836",
      name: "Parietal lobule",
      tag: "Sensory integration",
      label: [6, 16],
      fallback: [0.34, 0.25],
      desc: "Coordinates spatial awareness, touch perception, and multisensory orientation.",
    },
    {
      id: "FJ1830",
      name: "Cerebellum",
      tag: "Posterior fossa",
      label: [6, 78],
      fallback: [0.3, 0.69],
      desc: "Sits beneath the cerebral hemispheres to refine balance, posture, and smooth voluntary movement.",
    },
  ],
  skull: [
    {
      id: "FJ3200",
      name: "Frontal bone",
      tag: "Cranium",
      label: [94, 19],
      fallback: [0.58, 0.26],
      desc: "Forms the forehead and superior orbital rims while shielding the anterior frontal lobes.",
    },
    {
      id: "FJ3380",
      name: "Parietal bone",
      tag: "Cranial vault",
      label: [6, 16],
      fallback: [0.33, 0.23],
      desc: "Paired vault bones meeting at the sagittal suture to shape the sides and roof of the cranium.",
    },
    {
      id: "FJ3289",
      name: "Mandible",
      tag: "Facial skeleton",
      label: [94, 83],
      fallback: [0.55, 0.78],
      desc: "The sole movable bone of the skull, articulating at the temporomandibular joint to form the lower jaw.",
    },
  ],
};

let currentKey = "heart";
let playing = !reducedMotion.matches;
let pinHovered = false;
let heroVisible = true;
let scene = null;
let specimenPromise = null;
let rafId = 0;
let lastFrameTime = 0;
let elapsed = 0;
let activePinId = null;
let pinButtons = [];

function positionSwitchPill() {
  const active = modelLinks.find((a) => a.dataset.key === currentKey);
  movePill(switcher, active, switchPill);
}

function closePinCard() {
  const trigger = pinButtons.find(({meta}) => meta.id === activePinId)?.btn;
  if (pinCard.contains(document.activeElement)) trigger?.focus({preventScroll: true});
  activePinId = null;
  syncHeroLoop();
  if (pinCard) pinCard.hidden = true;
  pinButtons.forEach(({ btn }) => btn.setAttribute("aria-expanded", "false"));
}

function openPinCard(meta, btn) {
  if (!pinCard) return;
  if (activePinId === meta.id) {
    closePinCard();
    return;
  }
  activePinId = meta.id;
  pinTag.textContent = meta.tag;
  pinTitle.textContent = meta.name;
  pinDesc.textContent = meta.desc;
  const atlasUrl = modelLinks.find((a) => a.dataset.key === currentKey)?.href;
  if (atlasUrl) pinLink.href = atlasUrl;
  pinButtons.forEach(({ btn: b }) => b.setAttribute("aria-expanded", b === btn ? "true" : "false"));
  pinCard.hidden = false;
  pinClose.focus({preventScroll: true});
  syncHeroLoop();
}

function buildHotspots() {
  if (!hotspotLayer) return;
  pinHovered = false;
  leaders.replaceChildren();
  hotspotLayer.replaceChildren(leaders);
  const defs = HOTSPOTS[currentKey] || [];
  pinButtons = defs.map((meta) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `hv-hotspot ${meta.label[0] < 50 ? "is-left" : "is-right"}`;
    btn.setAttribute("aria-controls", "pin-card");
    btn.setAttribute("aria-label", `Inspect ${meta.name}`);
    btn.setAttribute("aria-expanded", "false");
    const line = document.createElementNS("http://www.w3.org/2000/svg", "path");
    leaders.append(line);

    const tip = document.createElement("span");
    tip.className = "hv-hotspot-label";
    tip.textContent = meta.name;
    btn.append(tip);

    btn.addEventListener("pointerenter", (e) => {
      if (e.pointerType === "touch") return;
      pinHovered = true;
      syncHeroLoop();
    });
    btn.addEventListener("pointerleave", () => {
      pinHovered = false;
      syncHeroLoop();
    });
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      openPinCard(meta, btn);
    });
    hotspotLayer.append(btn);
    return { meta, btn, line };
  });
  updateHotspots();
}

function updateHotspots(project) {
  if (!display.classList.contains("live")) project = null;
  const labels = showLabels.matches && !display.classList.contains("turned");
  for (const { meta, btn, line } of pinButtons) {
    const projected = project?.(meta.id);
    const [px, py] = projected ?? meta.fallback;
    const x = px * 100;
    const y = py * 100;
    const hidden = projected?.[2] < -0.18;
    btn.classList.toggle("is-back", hidden);
    btn.style.left = x + "%";
    btn.style.top = y + "%";
    if (!labels) continue;
    const [lx, ly] = meta.label;
    btn.style.setProperty("--dx", (lx - x) + "cqw");
    btn.style.setProperty("--dy", (ly - y) + "cqw");
    line.setAttribute("d", hidden ? "" : `M${lx} ${ly} H${lx < 50 ? 22 : 78} L${x} ${y}`);
  }
}

function syncHeroLoop() {
  cancelAnimationFrame(rafId);
  lastFrameTime = 0;
  const running = heroVisible && playing && !activePinId && !pinHovered && !document.hidden && display.classList.contains("live");
  hero?.classList.toggle("is-paused", !running);
  if (motionBtn) {
    motionBtn.dataset.playing = String(playing);
    motionBtn.title = playing ? "Pause animation" : "Play animation";
    motionBtn.setAttribute("aria-label", motionBtn.title);
  }
  if (running) rafId = requestAnimationFrame(heroTick);
}

function heroTick(now) {
  if (!lastFrameTime) lastFrameTime = now;
  const dt = now - lastFrameTime;
  if (dt > 24) {
    elapsed += Math.min(dt, 100) / 1000;
    lastFrameTime = now;
    scene?.draw(elapsed);
  }
  rafId = requestAnimationFrame(heroTick);
}

async function loadSpecimen() {
  if (!canvas || !display) return;
  const requested = currentKey;
  if (navigator.connection?.saveData) return;
  display.classList.add("is-loading");
  try {
    specimenPromise ??= import("./specimen.bundle.js?v=2").then(({ createSpecimen }) => {
      const manifest = JSON.parse(document.querySelector("#preview-manifest").textContent);
      return createSpecimen(canvas, manifest, updateHotspots);
    });
    scene = await specimenPromise;
    if (requested !== currentKey) return;
    const ok = await scene.show(requested);
    if (!ok || requested !== currentKey) return;
    display.classList.remove("is-loading");
    display.classList.add("live");
    display.classList.remove("is-switching");
    posterHint.hidden = true;
    stageHint.hidden = motionBtn.hidden = false;
    syncHeroLoop();
    canvas.tabIndex = 0;
    scene.draw(elapsed);
  } catch {
    if (requested === currentKey) {
      usePoster();
    }
  }
}

function usePoster() {
  display.classList.remove("live", "turned", "is-switching", "is-loading");
  posterHint.hidden = false;
  stageHint.hidden = motionBtn.hidden = true;
  canvas.tabIndex = -1;
  updateHotspots();
  syncHeroLoop();
}

function selectModel(link) {
  const nextKey = link.dataset.key;
  if (nextKey === currentKey) return;
  currentKey = nextKey;
  modelLinks.forEach((a) => {
    if (a === link) a.setAttribute("aria-current", "true");
    else a.removeAttribute("aria-current");
  });
  positionSwitchPill();
  closePinCard();
  usePoster();
  display.classList.add("is-switching");
  display.dataset.model = nextKey;
  poster.src = link.dataset.image;
  poster.alt = `${link.dataset.title} anatomy model`;
  canvas.setAttribute(
    "aria-label",
    `Interactive ${link.dataset.title.toLowerCase()} model. Drag or use arrow keys to rotate. Home resets view.`,
  );
  if (openAtlasBtn) openAtlasBtn.href = link.href;
  if (announceEl) announceEl.textContent = `${link.dataset.title} model selected`;
  buildHotspots();
  setTimeout(() => {
    if (!display.classList.contains("live")) display.classList.remove("is-switching");
  }, 240);
  loadSpecimen();
}

modelLinks.forEach((link) => {
  link.addEventListener("click", (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    selectModel(link);
  });
});

pinClose?.addEventListener("click", closePinCard);
document.addEventListener("keydown", (e) => {
  if (activePinId && e.key === "Escape") closePinCard();
});
document.addEventListener("pointerdown", (e) => {
  if (activePinId && !pinCard.contains(e.target) && !hotspotLayer.contains(e.target)) closePinCard();
});
resetBtn?.addEventListener("click", () => {
  scene?.resetView();
  closePinCard();
});

if (motionBtn) {
  motionBtn.addEventListener("click", () => {
    playing = !playing;
    syncHeroLoop();
  });
}

// Mouse-responsive gentle tilt over hero stage
if (hero && finePointer.matches) {
  hero.addEventListener("pointermove", (e) => {
    if (!playing || !scene || activePinId || pinHovered) return;
    const rect = hero.getBoundingClientRect();
    const nx = ((e.clientX - rect.left) / rect.width - 0.5) * 2;
    const ny = ((e.clientY - rect.top) / rect.height - 0.5) * 2;
    scene.setPointerTilt(nx, ny);
  });
  hero.addEventListener("pointerleave", () => {
    scene?.setPointerTilt(0, 0);
  });
}

posterHint.hidden = false;
buildHotspots();
requestAnimationFrame(positionSwitchPill);
window.addEventListener("resize", () => {
  positionSwitchPill();
  positionRoleIndicator();
});

if (hero) {
  new IntersectionObserver(
    ([entry]) => {
      heroVisible = entry.isIntersecting;
      syncHeroLoop();
    },
    { threshold: 0.05 },
  ).observe(hero);
}
document.addEventListener("visibilitychange", syncHeroLoop);
reducedMotion.addEventListener("change", () => {
  playing = !reducedMotion.matches;
  syncHeroLoop();
});

loadSpecimen();
canvas?.addEventListener("webglcontextlost", usePoster);
showLabels.addEventListener("change", () => {
  if (display.classList.contains("live")) scene.draw(elapsed);
  else updateHotspots();
});
canvas?.addEventListener("webglcontextrestored", loadSpecimen);

// ── 5. Scroll Reveals & Staggered Delays ─────────────────────────────────────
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

// Trigger section-level visual animations (analytics bars, CTA contours)
const sectionAnimTargets = document.querySelectorAll(".hv-bento-analytics, .hv-cta");
const sectionObserver = new IntersectionObserver(
  (entries, obs) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("is-visible");
      obs.unobserve(entry.target);
    }
  },
  { threshold: 0.2 },
);
sectionAnimTargets.forEach((el) => sectionObserver.observe(el));

// ── 6. Animated Numerical Counters (Real Database Values) ────────────────────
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

// ── 7. Section E Scroll-Drawn SVG Connector Path ─────────────────────────────
const stepsPath = document.querySelector("#steps-draw-path");
const stepsWrap = document.querySelector(".hv-steps-wrap");
if (stepsPath && stepsWrap) {
  const pathLength = stepsPath.getTotalLength();
  stepsPath.style.strokeDasharray = `${pathLength}`;
  stepsPath.style.strokeDashoffset = reducedMotion.matches ? "0" : `${pathLength}`;

  if (!reducedMotion.matches) {
    const pathObserver = new IntersectionObserver(
      ([entry]) => {
        if (!entry.isIntersecting) return;
        stepsPath.style.strokeDashoffset = "0";
        pathObserver.disconnect();
      },
      { threshold: 0.3 },
    );
    pathObserver.observe(stepsWrap);
  }
}

// ── 8. Section D Interactive Bento Micro-Demos ───────────────────────────────
document.querySelectorAll(".hv-layer-toggles button").forEach((btn) => {
  btn.addEventListener("click", () => {
    const next = btn.getAttribute("aria-pressed") !== "true";
    btn.setAttribute("aria-pressed", String(next));
    const layer = document.querySelector(`.hv-layer-${btn.dataset.layer}`);
    if (layer) layer.classList.toggle("is-off", !next);
  });
});

document.querySelectorAll(".hv-plane-btns button").forEach((btn) => {
  btn.addEventListener("click", () => {
    const chosen = btn.dataset.plane;
    document.querySelectorAll(".hv-plane-btns button").forEach((other) => {
      other.setAttribute("aria-pressed", String(other === btn));
    });
    document.querySelectorAll(".hv-plane-svg [data-cut]").forEach((el) => {
      el.setAttribute("opacity", el.dataset.cut === chosen ? "1" : "0");
    });
  });
});

const AI_PRESETS = {
  plane: {
    q: "Which anatomical plane divides the upper and lower parts of the body?",
    a: "The transverse (horizontal) plane separates the body into superior (upper) and inferior (lower) portions.",
    cite: "Source: Anatomical planes · Public sample lesson",
  },
  heart: {
    q: "Which chamber pumps oxygenated blood into the systemic circulation?",
    a: "The left ventricle ejects oxygenated blood through the aortic valve into the aorta to supply the systemic circulation.",
    cite: "Source: Heart study guide · 3D Atlas & Foundations course",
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

// ── 9. Section F Role Switcher Tabs ──────────────────────────────────────────
const roleTabList = document.querySelector(".hv-role-tabs");
const roleIndicator = document.querySelector(".hv-tab-indicator");
const roleTabs = [...document.querySelectorAll(".hv-role-tabs [role='tab']")];
const rolePanels = [...document.querySelectorAll(".hv-role-panel")];

function positionRoleIndicator() {
  const active = roleTabs.find((t) => t.getAttribute("aria-selected") === "true");
  movePill(roleTabList, active, roleIndicator);
}

function activateRoleTab(tab, focusTab = false) {
  roleTabs.forEach((t) => {
    const selected = t === tab;
    t.setAttribute("aria-selected", String(selected));
    t.tabIndex = selected ? 0 : -1;
  });
  rolePanels.forEach((panel) => {
    panel.hidden = panel.id !== tab.getAttribute("aria-controls");
  });
  positionRoleIndicator();
  if (focusTab) tab.focus();
}

roleTabs.forEach((tab, idx) => {
  tab.addEventListener("click", () => activateRoleTab(tab));
  tab.addEventListener("keydown", (e) => {
    if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
    e.preventDefault();
    const nextIdx =
      e.key === "ArrowRight"
        ? (idx + 1) % roleTabs.length
        : (idx - 1 + roleTabs.length) % roleTabs.length;
    activateRoleTab(roleTabs[nextIdx], true);
  });
});
document.querySelectorAll("[data-role-tab]").forEach((link) => {
  link.addEventListener("click", () => activateRoleTab(document.getElementById(link.dataset.roleTab)));
});
requestAnimationFrame(positionRoleIndicator);
document.fonts.ready.then(() => {
  positionSwitchPill();
  positionRoleIndicator();
});

// ── 10. Section G Interactive Sample Anatomy Quiz ────────────────────────────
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
    statusEl.textContent = "Select an answer to check your understanding.";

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

// ── 11. Animated Back to Top ─────────────────────────────────────────────────
document.querySelector("#back-to-top")?.addEventListener("click", () => {
  window.scrollTo({
    top: 0,
    behavior: reducedMotion.matches ? "auto" : "smooth",
  });
});
