/** Entry point: the page works without any of this. Each feature loads only when its section comes near. */
import { initBar } from "./ui/bar.js";
import { initHero } from "./ui/hero.js";
import { initGallery } from "./ui/gallery.js";
import { initFilm } from "./ui/film.js";

/** Runs `load` once, when the element is within `margin` of the viewport. */
function near(id, margin, load) {
  const io = new IntersectionObserver((entries) => {
    if (!entries.some((e) => e.isIntersecting)) return;
    io.disconnect();
    load().catch((err) => console.warn(`${id}:`, err));
  }, { rootMargin: margin });
  io.observe(document.getElementById(id));
}

initBar();
initHero();
initGallery();
initFilm();
near("inside", "120% 0px", () => import("./ui/pack.js").then((m) => m.initPack()));
near("planner", "80% 0px", () => import("./ui/planner.js").then((m) => m.initPlanner()));
