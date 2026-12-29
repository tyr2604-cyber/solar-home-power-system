/** The breaker: swaps two small image patches (window, inverter display) over the hero picture. */
export function initHero() {
  const hero = document.querySelector(".hero");
  const button = document.getElementById("breaker");
  const texts = ["hero-status", "hero-source", "hero-left"].map((id) => document.getElementById(id));
  let touched = false;

  async function loadPatches() {
    const wide = matchMedia("(min-aspect-ratio: 1/1)").matches;
    const images = [...document.querySelectorAll(`.patches--${wide ? "wide" : "tall"} img`)];
    await Promise.all(images.map((img) => { img.src = img.dataset.src; return img.decode(); }));
  }
  async function toggle() {
    const off = !hero.classList.contains("is-off");
    await loadPatches().catch(() => {});
    hero.classList.toggle("is-off", off);
    button.setAttribute("aria-pressed", String(off));
    button.querySelector("span").textContent = off ? button.dataset.restore : button.dataset.cut;
    for (const el of texts) el.textContent = off ? el.dataset.off : el.dataset.on;
  }
  button.addEventListener("click", () => { touched = true; toggle(); });
  matchMedia("(min-aspect-ratio: 1/1)").addEventListener("change", () => loadPatches().catch(() => {}));

  // Show the point once by itself if the visitor is still looking at the hero.
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches || navigator.connection?.saveData;
  if (!calm) addEventListener("load", () => setTimeout(() => {
    if (!touched && scrollY < 80 && !document.hidden) toggle();
  }, 4000), { once: true });
}
