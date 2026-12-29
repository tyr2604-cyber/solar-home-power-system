/** Navigation bar: solid after the hero, marks the current section. */
export function initBar() {
  const bar = document.querySelector(".bar");
  const title = document.querySelector(".hero__text");
  new IntersectionObserver(([e]) => bar.classList.toggle("is-solid", !e.isIntersecting), { rootMargin: "-62px 0px 0px" }).observe(title);

  const links = new Map([...bar.querySelectorAll("li a")].map((a) => [a.hash.slice(1), a]));
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      const link = links.get(e.target.id);
      if (e.isIntersecting) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  }, { rootMargin: "-45% 0px -54% 0px" });
  for (const id of links.keys()) io.observe(document.getElementById(id));
}
