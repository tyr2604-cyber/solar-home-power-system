/**
 * Library-free entrance animations: [data-reveal] fades up, [data-reveal="clip"] wipes in,
 * [data-count] counts up. Uses one IntersectionObserver; CSS does the animation.
 */
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

function countUp(el) {
  const to = Number(el.dataset.count);
  if (reduce || !Number.isFinite(to)) return;
  const start = performance.now(), dur = 1100;
  const step = (now) => {
    const k = Math.min(1, (now - start) / dur);
    el.textContent = String(Math.round(to * (1 - (1 - k) ** 3)));
    if (k < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

let io;
export function observeReveals(root = document) {
  io ??= new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      e.target.classList.add("is-in");
      e.target.querySelectorAll("[data-count]").forEach(countUp);
      io.unobserve(e.target);
    }
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  root.querySelectorAll("[data-reveal]:not(.is-in)").forEach((el) => io.observe(el));
}
