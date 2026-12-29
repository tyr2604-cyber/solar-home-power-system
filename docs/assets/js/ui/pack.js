/**
 * Scroll-scrubbed battery: 48 rendered frames on a canvas.
 * Frames arrive coarse to fine (first, last, middle, quarters …) and the nearest loaded one is drawn,
 * so scrolling works from the first two files on, however slow the connection is.
 */
const FRAMES = 48;

/** 0, 47, 24, 12, 36, 6 … every frame once */
export function loadOrder(count) {
  const order = [0, count - 1];
  for (let step = count / 2; step >= 1; step /= 2)
    for (let i = step; i < count; i += step) if (!order.includes(Math.round(i))) order.push(Math.round(i));
  for (let i = 0; i < count; i++) if (!order.includes(i)) order.push(i);
  return order;
}

export async function initPack() {
  if (!document.documentElement.classList.contains("pin")) return; // reduced motion or data saver: the still image stays
  const section = document.querySelector(".inside");
  const canvas = document.getElementById("pack");
  const context = canvas.getContext("2d", { alpha: false });
  const dot = section.querySelector(".inside__dot");
  const steps = [...section.querySelectorAll("li")];
  const size = canvas.clientWidth * Math.min(devicePixelRatio, 2) > 700 ? 800 : 520;
  const base = `${canvas.dataset.base}${size}/`;
  const anchors = await (await fetch(`${canvas.dataset.base}anchors.json`)).json();
  const frames = new Array(FRAMES);
  let shown = -1, wanted = 0;

  function draw() {
    let best = -1;
    for (let i = 0; i < FRAMES; i++) if (frames[i] && (best < 0 || Math.abs(i - wanted) < Math.abs(best - wanted))) best = i;
    if (best < 0 || best === shown) return;
    if (canvas.width !== frames[best].width) canvas.width = canvas.height = frames[best].width;
    context.drawImage(frames[best], 0, 0, canvas.width, canvas.height);
    shown = best;
    section.classList.add("is-live");
  }

  let queued = false, current = -1;
  function update() {
    queued = false;
    const track = section.offsetHeight - innerHeight;
    const progress = Math.min(Math.max(-section.getBoundingClientRect().top / track, 0), 1);
    wanted = Math.round(Math.min(progress / 0.72, 1) * (FRAMES - 1));
    draw();
    const step = Math.min(steps.length - 1, Math.floor(progress * steps.length));
    if (step !== current) {
      current = step;
      steps.forEach((li, i) => li.classList.toggle("is-on", i === step));
    }
    section.classList.toggle("has-moved", progress > 0.03);
    const [x, y] = anchors[Math.max(shown, 0)][steps[step].dataset.layer];
    dot.style.transform = `translate(${x * canvas.clientWidth}px, ${y * canvas.clientHeight}px)`;
    dot.classList.toggle("is-on", progress > 0.03);
  }
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener("scroll", queue, { passive: true });
  addEventListener("resize", queue, { passive: true });

  const pending = loadOrder(FRAMES);
  async function worker() {
    for (let i = pending.shift(); i !== undefined; i = pending.shift()) {
      const response = await fetch(`${base}${String(i).padStart(3, "0")}.avif`).catch(() => null);
      if (!response?.ok) continue;
      frames[i] = await createImageBitmap(await response.blob()).catch(() => undefined);
      queue();
    }
  }
  await Promise.all(Array.from({ length: 6 }, worker));
}
