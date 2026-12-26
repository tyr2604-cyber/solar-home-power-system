/**
 * Entry point. Order matters for speed:
 *   1. content is already in the HTML (English) → visible immediately
 *   2. light UI modules (nav, reveals, interactions) run right away
 *   3. the animation engine is fetched only after the page has loaded and the browser is idle,
 *      and never for reduced-motion or data-saver users
 */
import { initialLang, setLang, bindSwitch } from "./i18n.js";
import { initNav } from "./ui/nav.js";
import { observeReveals } from "./ui/reveal.js";
import { initRows, initFilm, initRepoLinks } from "./ui/interactions.js";

const prefersReducedMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
const conn = navigator.connection;
const saveData = Boolean(conn && (conn.saveData || /(^|-)2g$/.test(conn.effectiveType || "")));

async function boot() {
  bindSwitch();
  initNav();
  initRows();
  initFilm();
  initRepoLinks();
  await setLang(initialLang());
  observeReveals();
  document.addEventListener("langchange", () => observeReveals());

  const disableMotion = () => document.documentElement.classList.add("no-motion");
  if (prefersReducedMotion || saveData) return disableMotion();
  const start = () => import("./motion.js").then((m) => m.loadMotion()).catch((err) => { disableMotion(); console.warn("motion disabled:", err); });
  const idle = window.requestIdleCallback || ((cb) => setTimeout(cb, 200));
  if (document.readyState === "complete") idle(start, { timeout: 1500 });
  else addEventListener("load", () => idle(start, { timeout: 1500 }), { once: true });
}

boot();
