/** Small, independent UI behaviours: accordion list with hover preview, film play button, language-aware links. */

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
  const hide = () => {
    video.poster = button.querySelector("img").src; // keep the picture until the first frame arrives
    button.remove();
  };
  button.addEventListener("click", () => { hide(); video.play().catch(() => {}); });
  video.addEventListener("play", hide, { once: true });
}

/** Links with a German counterpart (data-href-de) follow the active language. */
export function initLangLinks() {
  const links = [...document.querySelectorAll("[data-href-de]")].map((a) => ({ a, en: a.href, de: a.dataset.hrefDe }));
  const update = () => {
    for (const link of links) link.a.href = link[document.documentElement.lang] ?? link.en;
  };
  update();
  document.addEventListener("langchange", update);
}
