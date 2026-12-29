/** Interactive planner: five sliders in, runtime, charge strategy and a four-day curve out. State lives in the URL. */
import { battery, planCharge, RESERVE_SOC, runtimeHours, simulate, smallestBattery } from "../ems.js";

const FIELDS = ["load", "size", "on", "off", "pv"];
const HOURS = 96, W = 720, H = 260;

export async function initPlanner() {
  const box = document.querySelector(".planner__box");
  const t = JSON.parse(box.dataset.t);
  const lang = document.documentElement.lang;
  const number = (n, digits = 0) => n.toLocaleString(lang, { maximumFractionDigits: digits });
  const inputs = Object.fromEntries(FIELDS.map((id) => [id, document.getElementById(id)]));
  const byId = (id) => document.getElementById(id);

  const duration = (h) => {
    if (!Number.isFinite(h)) return "∞";
    if (h < 48) return `${number(h, h < 10 ? 1 : 0)} ${t.h}`;
    const days = Math.floor(h / 24), rest = Math.round(h - days * 24);
    return rest === 24 ? `${days + 1} ${t.d}` : `${days} ${t.d} ${rest} ${t.h}`;
  };
  const show = {
    load: (v) => `${number(v)} W`, size: (v) => `${number(v, 1)} kWh`, off: (v) => `${number(v)} ${t.hours}`,
    on: (v) => (v ? `${number(v, 1)} ${t.hours}` : t.noGrid), pv: (v) => (v ? `${number(v, 1)} kWp` : t.none),
  };

  function render() {
    const v = Object.fromEntries(FIELDS.map((id) => [id, Number(inputs[id].value)]));
    for (const id of FIELDS) {
      const el = inputs[id];
      byId(`${id}-out`).textContent = show[id](v[id]);
      el.setAttribute("aria-valuetext", show[id](v[id]));
      el.style.setProperty("--p", `${((v[id] - el.min) / (el.max - el.min)) * 100}%`);
    }
    const input = { loadW: v.load, onH: v.on, offH: v.off, pvW: v.pv * 1000, hours: HOURS };
    const bat = battery(v.size);
    const result = simulate({ ...input, kwh: v.size });
    const ok = result.emptyAt === null;

    byId("o-runtime").textContent = duration(runtimeHours(bat, 1, v.load));
    const plan = v.on > 0 ? planCharge(bat, RESERVE_SOC, v.on, v.on) : { mode: "idle" };
    byId("o-charge").textContent = t.modes[plan.mode].replace("{a}", number(plan.currentA ?? 0));
    const need = smallestBattery(input);
    byId("o-need").textContent = need === null ? t.over : `${number(need, 1)} kWh`;
    byId("verdict").textContent = ok ? t.ok : t.bad.replace("{t}", duration(result.emptyAt));
    box.querySelector(".planner__out").classList.toggle("is-bad", !ok);

    const x = (h) => ((h / HOURS) * W).toFixed(1), y = (soc) => ((1 - soc) * (H - 12) + 6).toFixed(1);
    let bands = "";
    for (let start = 0; v.on > 0 && start < HOURS; start += v.on + v.off)
      bands += `<rect x="${x(start)}" width="${x(Math.min(v.on, HOURS - start))}" height="${H}" fill="#c8d6dd"/>`;
    const line = result.points.map((p, i) => `${i ? "L" : "M"}${x(p.t)} ${y(p.soc)}`).join("");
    const colour = ok ? "#16813f" : "#a83f00";
    byId("soc").innerHTML = `${bands}<path d="${line}V${H}H0Z" fill="${colour}" opacity=".14"/><path d="${line}" fill="none" stroke="${colour}" stroke-width="3" vector-effect="non-scaling-stroke"/><path d="M0 ${y(RESERVE_SOC)}H${W}" stroke="#14181b" stroke-dasharray="5 4" vector-effect="non-scaling-stroke"/>`;
    return v;
  }

  const saved = new URLSearchParams(location.search);
  for (const id of FIELDS) if (saved.has(id) && Number.isFinite(Number(saved.get(id)))) inputs[id].value = saved.get(id);
  let queued = false;
  box.addEventListener("input", () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; render(); }); } });
  byId("share").addEventListener("click", async (e) => {
    const url = new URL(location.href);
    url.search = new URLSearchParams(render()).toString();
    url.hash = "planner";
    history.replaceState(null, "", url);
    await navigator.clipboard?.writeText(url.href).catch(() => {});
    e.target.textContent = t.copied;
    setTimeout(() => { e.target.textContent = t.share; }, 2000);
  });
  render();
}
