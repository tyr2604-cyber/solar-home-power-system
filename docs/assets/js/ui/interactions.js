/** Small, independent UI behaviours: accordion list with hover preview, film play button, repository links. */

export function initRows() {
  const rows = [...document.querySelectorAll(".row")];
  const peek = document.querySelector(".peek");
  const peekImg = peek?.querySelector("img");

  for (const row of rows) {
    const head = row.querySelector(".row__head");
    head.addEventListener("click", () => {
      const open = !row.classList.contains("is-open");
      for (const r of rows) { r.classList.remove("is-open"); r.querySelector(".row__head").setAttribute("aria-expanded", "false"); }
      if (open) { row.classList.add("is-open"); head.setAttribute("aria-expanded", "true"); }
    });
    if (!peek) continue;
    row.addEventListener("pointerenter", () => { peekImg.src = row.dataset.peek; peek.classList.add("is-on"); });
    row.addEventListener("pointerleave", () => peek.classList.remove("is-on"));
  }
  if (peek && matchMedia("(hover: hover)").matches) {
    addEventListener("pointermove", (e) => {
      peek.style.translate = `${Math.min(e.clientX + 40, innerWidth - 320)}px ${e.clientY - 110}px`;
    }, { passive: true });
  }
}

export function initFilm() {
  const video = document.getElementById("film-video");
  const button = document.getElementById("film-play");
  if (!video || !button) return;
  const hide = () => button.remove();
  button.addEventListener("click", () => { hide(); video.play().catch(() => {}); });
  video.addEventListener("play", hide, { once: true });
}

/** On GitHub Pages (owner.github.io/repo) every [data-repo] link points to the matching repository path. */
export function initRepoLinks() {
  const { hostname, pathname } = location;
  if (!hostname.endsWith(".github.io")) return;
  const owner = hostname.split(".")[0];
  const repo = pathname.split("/").filter(Boolean)[0] ?? "";
  const base = `https://github.com/${owner}/${repo}`;
  const update = () => {
    const lang = document.documentElement.lang || "en";
    for (const a of document.querySelectorAll("[data-repo]")) a.href = base + (a.dataset.repo || "").replace("{lang}", lang);
  };
  update();
  document.addEventListener("langchange", update);
}
