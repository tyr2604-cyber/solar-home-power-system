/**
 * Scroll-driven scenes (GSAP + ScrollTrigger).
 * Loaded lazily after first paint, so the page is readable and interactive before any animation code arrives.
 * Every scene animates only transform / opacity / stroke-dashoffset — no layout work while scrolling.
 */
const VENDOR = ["assets/vendor/gsap.min.js", "assets/vendor/ScrollTrigger.min.js"];

const loadScript = (src) => new Promise((resolve, reject) => {
  const s = document.createElement("script");
  s.src = src; s.async = false; s.onload = resolve; s.onerror = reject;
  document.head.append(s);
});

export async function loadMotion() {
  for (const src of VENDOR) await loadScript(src);
  const { gsap, ScrollTrigger } = window;
  gsap.registerPlugin(ScrollTrigger);
  gsap.defaults({ ease: "none" });

  heroScene(gsap);
  powerScene(gsap);
  let storyTrigger = storyScene(gsap, ScrollTrigger);
  diagramScene(gsap, ScrollTrigger);
  footerScene(gsap);

  // pinned scenes need room; narrow or very low windows get the plain, swipeable layout
  ScrollTrigger.matchMedia({ "(min-width: 901px) and (min-height: 600px)": () => desktopScenes(gsap, ScrollTrigger) });

  document.addEventListener("langchange", () => {
    storyTrigger.kill();
    storyTrigger = storyScene(gsap, ScrollTrigger);
    ScrollTrigger.refresh();
  });
  if (document.fonts?.ready) document.fonts.ready.then(() => ScrollTrigger.refresh());
}

/* Hero: text drifts up and fades, photo slowly settles */
function heroScene(gsap) {
  const st = { trigger: ".hero", start: "top top", end: "bottom top", scrub: true };
  gsap.to(".hero__in", { yPercent: -28, autoAlpha: 0, scrollTrigger: st });
  gsap.to(".hero__media", { yPercent: 12, scrollTrigger: st });
}

/* POWER: zoom through the cut-out word into the photo, then show the caption */
function powerScene(gsap) {
  gsap.set(".reveal-word__cap", { autoAlpha: 0, y: 40 });
  gsap.timeline({ scrollTrigger: { trigger: "#power", start: "top top", end: "+=170%", pin: true, scrub: 0.5, anticipatePin: 1 } })
    .fromTo(".reveal-word__photo", { scale: 1.18 }, { scale: 1, duration: 1 }, 0)
    .fromTo(".reveal-word__mask", { scale: innerWidth < 700 ? 1.2 : 1 }, { scale: 32, duration: 1, ease: "power3.in" }, 0)
    .to(".reveal-word__mask", { autoAlpha: 0, duration: 0.18 }, 0.78)
    .to(".reveal-word__cap", { autoAlpha: 1, y: 0, duration: 0.25, ease: "power2.out" }, 0.95);
}

/* Story: words light up as they cross the viewport. Unlit words stay readable (contrast ≥ 3:1). */
function storyScene(gsap, ScrollTrigger) {
  const words = gsap.utils.toArray("#story-text .w");
  const unlit = words.map((w) => (w.classList.contains("w--accent") ? 0.85 : 0.5));
  gsap.set(words, { opacity: (i) => unlit[i] });
  return ScrollTrigger.create({
    trigger: "#story-text", start: "top 82%", end: "bottom 45%", scrub: true,
    onUpdate: ({ progress }) => {
      const lit = progress * words.length;
      words.forEach((w, i) => { w.style.opacity = String(gsap.utils.clamp(unlit[i], 1, unlit[i] + (lit - i) * (1 - unlit[i]))); });
    },
  });
}

/* Architecture: lines draw themselves, then energy starts flowing */
function diagramScene(gsap, ScrollTrigger) {
  const diagram = document.getElementById("diagram");
  gsap.set(".diagram .ln", { strokeDasharray: "1 1", strokeDashoffset: 1 });
  gsap.timeline({ scrollTrigger: { trigger: diagram, start: "top 80%", end: "center 55%", scrub: 0.6 } })
    .to(".diagram .ln", { strokeDashoffset: 0, stagger: 0.12 })
    .from(".diagram .nodes > g", { autoAlpha: 0, y: 24, stagger: 0.08, ease: "power2.out" }, 0);
  ScrollTrigger.create({ trigger: diagram, start: "center 60%", once: true, onEnter: () => diagram.classList.add("is-live") });
}

function footerScene(gsap) {
  gsap.from(".footer__word", { yPercent: 45, autoAlpha: 0, scrollTrigger: { trigger: ".footer", start: "top bottom", end: "bottom bottom", scrub: true } });
}

/* Desktop only: pinned big numbers and the horizontal build gallery */
function desktopScenes(gsap, ScrollTrigger) {
  const numbers = document.getElementById("numbers");
  const gallery = document.getElementById("build");
  numbers.classList.add("is-pinned");
  gallery.classList.add("is-pinned");

  const items = gsap.utils.toArray(".num");
  const media = gsap.utils.toArray(".numbers__media > *");
  const dots = gsap.utils.toArray(".numbers__dots i");
  gsap.set([...items.slice(1), ...media.slice(1)], { autoAlpha: 0 });
  const tl = gsap.timeline({ scrollTrigger: {
    trigger: numbers, start: "top top", end: `+=${items.length * 85}%`, pin: true, scrub: 0.6,
    onUpdate: ({ progress }) => { const k = Math.min(items.length - 1, Math.floor(progress * items.length)); dots.forEach((d, i) => d.classList.toggle("is-on", i === k)); },
  } });
  for (let i = 1; i < items.length; i++) {
    tl.to(items[i - 1], { autoAlpha: 0, y: -50, duration: 0.24, ease: "power2.in" }, i)
      .fromTo(items[i], { autoAlpha: 0, y: 50 }, { autoAlpha: 1, y: 0, duration: 0.3, ease: "power2.out" }, i + 0.24)
      .to(media[i - 1], { autoAlpha: 0, scale: 1.06, duration: 0.5 }, i)
      .fromTo(media[i], { autoAlpha: 0, scale: 1.12 }, { autoAlpha: 1, scale: 1, duration: 0.6, ease: "power2.out" }, i + 0.1);
  }
  tl.to({}, { duration: 0.6 });

  const track = document.getElementById("gallery-track");
  // travel until the last card lines up with the page margin
  const distance = () => {
    const last = track.lastElementChild;
    return Math.max(0, last.offsetLeft + last.offsetWidth + parseFloat(getComputedStyle(track).paddingRight) - innerWidth);
  };
  gsap.to(track, { x: () => -distance(), scrollTrigger: {
    trigger: gallery, start: "top top", end: () => `+=${distance()}`, pin: true, scrub: 0.6, invalidateOnRefresh: true,
  } });

  ScrollTrigger.refresh();
  return () => {
    numbers.classList.remove("is-pinned");
    gallery.classList.remove("is-pinned");
    gsap.set([...items, ...media, track], { clearProps: "all" });
  };
}
