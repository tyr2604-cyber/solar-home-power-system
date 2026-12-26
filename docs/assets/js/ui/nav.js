/** Scroll progress bar, solid navigation after the hero, current-section highlight. */
export function initNav() {
  const nav = document.querySelector(".nav");
  const bar = document.querySelector(".progress");
  const links = [...document.querySelectorAll(".nav__links a")];

  let ticking = false;
  const update = () => {
    ticking = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
    nav.classList.toggle("is-solid", scrollY > innerHeight * 0.75);
  };
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener("resize", update, { passive: true });
  update();

  // highlight the section in the middle of the viewport
  const byId = new Map(links.map((a) => [a.hash.slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      for (const a of links) a.removeAttribute("aria-current");
      byId.get(e.target.id)?.setAttribute("aria-current", "true");
    }
  }, { rootMargin: "-45% 0px -50% 0px" });
  for (const id of byId.keys()) { const s = document.getElementById(id); if (s) io.observe(s); }
}
