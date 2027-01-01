// MEDVED Homepage Interactions — Progressive, lightweight, accessible, reduced-motion aware.

document.body.classList.add("js-ready");

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const finePointer = window.matchMedia("(pointer: fine)");

const sectionLinks = [...document.querySelectorAll(".hv-nav a")];
const sections = sectionLinks.map((link) => document.querySelector(link.hash));
const header = document.querySelector(".site-header");
let currentSection;

function updateSection() {
  const headerBottom = header.getBoundingClientRect().bottom;
  const threshold = headerBottom + (window.innerHeight - headerBottom) * 0.25;
  const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 1;
  let next = sectionLinks[0];
  for (const [index, section] of sections.entries()) {
    const top = section.getBoundingClientRect().top;
    if (!atBottom && top > threshold) break;
    next = sectionLinks[index];
    // On tall screens the last two anchors can share the same scroll position.
    if (atBottom && top >= headerBottom - 1 && next.hash === location.hash) break;
  }
  if (currentSection === next) return;
  currentSection?.removeAttribute("aria-current");
  next.setAttribute("aria-current", "location");
  currentSection = next;
}

window.addEventListener("scroll", updateSection, { passive: true });
window.addEventListener("resize", updateSection);
window.addEventListener("hashchange", updateSection);
updateSection();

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

const revealItems = [...document.querySelectorAll(".hv-reveal")];
revealItems.forEach((el) => {
  const delay = Number(el.dataset.delay) || 0;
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

// Atlas counts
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
