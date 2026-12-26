/**
 * Minimal i18n: English is rendered in the HTML (works without JS, good for SEO);
 * German is loaded on demand. Elements opt in with:
 *   data-i18n="key"          → textContent
 *   #story-text              → split into words for the scroll reveal
 *   #marquee, #risks, #skills → rendered from arrays
 */
import en from "./locales/en.js";

const SUPPORTED = ["en", "de"];
const STORAGE_KEY = "lang";
const cache = { en };

const escapeHtml = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

async function load(lang) {
  if (!cache[lang]) cache[lang] = (await import(`./locales/${lang}.js`)).default;
  return cache[lang];
}

function renderWords(dict) {
  const el = document.getElementById("story-text");
  const accent = new Set(dict["story.accent"]);
  el.innerHTML = dict["story.text"]
    .split(" ")
    .map((w) => `<span class="w${accent.has(w) ? " w--accent" : ""}">${escapeHtml(w)}</span>`)
    .join(" ");
}

function renderLists(dict) {
  // marquee content is doubled so the CSS loop (-50%) is seamless
  const items = dict.marquee.map((m) => `<span>${escapeHtml(m)}</span>`).join("");
  document.getElementById("marquee").innerHTML = items + items;
  document.getElementById("risks").innerHTML = dict.risks
    .map(([t, d]) => `<article class="risk" data-reveal><h3>${escapeHtml(t)}</h3><p>${escapeHtml(d)}</p></article>`)
    .join("");
  document.getElementById("skills").innerHTML = dict.skills.map((s) => `<span class="chip">${escapeHtml(s)}</span>`).join("");
}

export function initialLang() {
  const fromUrl = new URLSearchParams(location.search).get("lang");
  if (SUPPORTED.includes(fromUrl)) return fromUrl;
  try {
    const saved = localStorage.getItem(STORAGE_KEY);
    if (SUPPORTED.includes(saved)) return saved;
  } catch { /* storage can be blocked */ }
  return "en";
}

export async function setLang(lang) {
  if (!SUPPORTED.includes(lang)) lang = "en";
  const dict = await load(lang);

  document.documentElement.lang = lang;
  document.title = dict.meta.title;
  for (const el of document.querySelectorAll("[data-i18n]")) {
    const value = dict[el.dataset.i18n];
    if (typeof value === "string") el.textContent = value;
  }
  document.getElementById("film-play")?.setAttribute("aria-label", dict.meta.play);
  renderWords(dict);
  renderLists(dict);
  for (const b of document.querySelectorAll(".lang button")) b.setAttribute("aria-pressed", String(b.dataset.lang === lang));

  try { localStorage.setItem(STORAGE_KEY, lang); } catch { /* ignore */ }
  const url = new URL(location.href);
  lang === "en" ? url.searchParams.delete("lang") : url.searchParams.set("lang", lang);
  history.replaceState(null, "", url);

  document.dispatchEvent(new CustomEvent("langchange", { detail: { lang } }));
}

export function bindSwitch() {
  for (const b of document.querySelectorAll(".lang button")) b.addEventListener("click", () => setLang(b.dataset.lang));
}
