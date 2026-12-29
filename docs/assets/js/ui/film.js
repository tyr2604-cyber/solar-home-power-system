/** Film: poster button, and the first bytes are fetched as soon as the section is close (not on data saver). */
export function initFilm() {
  const video = document.getElementById("film-video");
  const button = document.getElementById("film-play");
  const start = () => {
    video.poster = button.querySelector("img").currentSrc; // keep the picture until the first frame arrives
    button.remove();
  };
  button.addEventListener("click", () => { start(); video.play().catch(() => {}); video.focus(); });
  const slow = navigator.connection?.saveData || /2g/.test(navigator.connection?.effectiveType ?? "");
  if (slow) return;
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); video.preload = "metadata"; } }, { rootMargin: "60% 0px" });
  io.observe(button);
}
