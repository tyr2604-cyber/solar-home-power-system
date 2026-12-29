/**
 * The film as a web page: `seek(scene, t)` draws exactly one frame, so the capture is repeatable.
 * It uses the same photos, renders, font, colours and energy model as the website.
 *
 * Markup: data-in / data-out give the seconds at which an element appears and leaves,
 * data-fx how (fade, rise, wipe, pop). Everything else happens in the scene's own `draw`.
 */
import { battery, planCharge, runtimeHours } from "/docs/assets/js/ems.js";

const IMG = "/docs/assets/img/";
const REPO = "github.com/tyr2604-cyber/solar-home-power-system";
const FPS = 30;

const clamp = (x) => Math.min(Math.max(x, 0), 1);
const ease = (x) => { const k = clamp(x); return k < 0.5 ? 4 * k ** 3 : 1 - (-2 * k + 2) ** 3 / 2; };
const out = (x) => 1 - (1 - clamp(x)) ** 4;
const ramp = (t, a, b) => ease((t - a) / (b - a));
const mix = (a, b, k) => a + (b - a) * k;
const $ = (s) => document.querySelector(s);
const at = (x, y, w, h) => `style="left:${x}px;top:${y}px${w ? `;width:${w}px` : ""}${h ? `;height:${h}px` : ""}"`;

const [timing, hero, anchors] = await Promise.all(["/build/timing.json", "/site/hero.json", "/docs/assets/seq/anchors.json"].map(async (u) => (await fetch(u)).json()));
const packFrames = await Promise.all(Array.from({ length: 48 }, async (_, i) => { const m = new Image(); m.src = `/build/pack/${String(i).padStart(3, "0")}.png`; await m.decode(); return m; }));

/* ---------- building blocks ---------- */
const photo = (name, x, y, w, h, attrs = "", position = "50% 50%") => `<div class="ph" ${at(x, y, w, h)} ${attrs}><img src="${IMG}${name}.jpg" style="object-position:${position}"></div>`;
const room = () => `<div class="full"><div class="cam" id="cam"><img src="${IMG}room.jpg">${["window", "display"].map((part) => { const r = hero.wide[part]; return `<img class="off" src="${IMG}r/off-wide-${part}.avif" style="left:${r.left * 100}%;top:${r.top * 100}%;width:${r.width * 100}%;height:${r.height * 100}%;opacity:0">`; }).join("")}</div></div>`;
const render = `<div class="tag">3D render</div>`;
const robot = (x, y, h) => `<img id="robot" ${at(x, y, 0, h)}>`;

/** Camera over a full-bleed picture: centre (0…1) and zoom, kept inside the frame. */
function camera(x, y, zoom) {
  const left = Math.min(0, Math.max(1920 * (1 - zoom), 960 - x * 1920 * zoom));
  const top = Math.min(0, Math.max(1080 * (1 - zoom), 540 - y * 1080 * zoom));
  $("#cam").style.transform = `translate(${left}px,${top}px) scale(${zoom})`;
}
const blackout = (on) => document.querySelectorAll(".off").forEach((el) => { el.style.opacity = on; });
/** Lights do not fade, they fail: two short flickers, then dark. */
const fail = (t, t0) => (t < t0 ? 0 : t < t0 + 0.07 ? 0.8 : t < t0 + 0.15 ? 0.25 : t < t0 + 0.2 ? 0.9 : t < t0 + 0.28 ? 0.5 : 1);
const pack = (k) => { const c = $("#pack"); c.getContext("2d").drawImage(packFrames[Math.round(clamp(k) * 47)], 0, 0, c.width, c.height); };
const path = (points) => points.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join("");
const line = (id, d, colour, width = 9) => `<path id="${id}" d="${d}" fill="none" stroke="${colour}" stroke-width="${width}" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>`;
const reveal = (id, k) => { $(`#${id}`).style.strokeDashoffset = 1 - clamp(k); };

const bat = battery(10.36);
const SCENES = {
  hook: {
    html: `${room()}<div class="chip" ${at(700, 560)} data-in="2.35" data-out="5.2" data-fx="pop">The street goes dark</div>
      <div class="chip chip--hv" ${at(700, 560)} data-in="5.6" data-fx="pop">Here, the light stays on</div>${render}`,
    draw(t) { const k = ramp(t, 0, 4.6), b = ramp(t, 5.1, 9.2); camera(mix(mix(0.5, 0.36, k), 0.48, b), mix(mix(0.5, 0.56, k), 0.62, b), mix(mix(1.02, 1.5, k), 1.22, b)); blackout(fail(t, 2.1)); },
  },
  title: {
    robot: true,
    html: `${robot(-40, 60, 930)}<h1 ${at(900, 170, 1000)} data-in="1.4" data-fx="rise">Home solar<br>power station</h1>
      <p ${at(906, 470)} data-in="4.3" data-fx="rise" style="font-size:46px">Created by <b>tyr2604-cyber</b></p>
      ${[["panels", 5.7, "Solar panels"], ["inverter-b", 6.7, "Grid"], ["modules-welded", 7.7, "Battery"]].map(([n, t, l], i) => `${photo(n, 906 + i * 232, 590, 216, 216, `data-in="${t}" data-fx="pop"`)}<p data-in="${t}" ${at(906 + i * 232, 818)}>${l}</p>`).join("")}
      <div class="ph" ${at(1602, 590, 216, 216)} data-in="8.9" data-fx="pop"><div class="term" style="height:100%;padding:28px 22px;font-size:25px;line-height:1.5"><i>def</i> tick():
  <i>if</i> grid:
    plan()
  <i>return</i></div></div><p data-in="8.9" ${at(1602, 818)}>Software</p>`,
  },
  problem: {
    html: `<h2 ${at(120, 100, 1500)} data-in=".3" data-fx="rise">One ordinary day</h2>
      <svg ${at(120, 330, 1680, 330)} viewBox="0 0 1680 330">${[[0, 4], [8, 2], [14, 4], [21, 2]].map(([h, d], i) => `<g class="win" data-n="${i}" data-d="${d}"><rect x="${h * 70}" y="60" width="${d * 70}" height="170" fill="#ffb45e"/><text x="${(h + d / 2) * 70}" y="164" text-anchor="middle" font-size="50" font-weight="640" fill="#14181b">${d} h</text></g>`).join("")}
      <rect x="0" y="60" width="1680" height="170" fill="none" stroke="#14181b" stroke-width="5"/>${[0, 4, 8, 12, 16, 20, 24].map((h) => `<text x="${h * 70}" y="286" text-anchor="${h ? h === 24 ? "end" : "middle" : "start"}" font-size="36" fill="#495359">${String(h).padStart(2, "0")}:00</text>`).join("")}<rect id="now" y="36" width="8" height="218" fill="#ff6a00"/></svg>
      <p ${at(120, 660)} data-in="2.6" data-out="9.5" style="font-size:46px"><b>Light bars:</b> the grid is on. <b>Dark:</b> it is off.</p>
      <h2 ${at(120, 700, 1650)} data-in="9.9" data-fx="rise" style="color:#a83f00">Goal: nobody notices</h2>`,
    draw(t) {
      const day = ramp(t, 2.5, 9) * 24;
      $("#now").setAttribute("x", day * 70 - 4);
      document.querySelectorAll(".win").forEach((g) => { const four = g.dataset.d === "4"; const focus = t > 5.3 && t < 9.7 ? (four === t < 8 ? 1 : 0.25) : 1; g.style.opacity = ramp(t, 0.6 + g.dataset.n * 0.2, 1.2 + g.dataset.n * 0.2) * focus; });
      if (!$("#dark")) $("svg").insertAdjacentHTML("afterbegin", '<rect id="dark" y="60" height="170" width="1680" fill="#2b2018"/>');
    },
  },
  arch: {
    html: `${room()}<div class="shade"></div>
      <h2 class="on-dark" ${at(120, 80)} data-in=".3" data-out="13" data-fx="rise">How it works</h2>
      ${photo("panels", 120, 250, 500, 310, 'data-in="2.1" data-out="6.9" data-fx="wipe"')}
      ${[["Solar panels", 120, 578, 2.2, 6.9], ["Grid", 1290, 480, 3.2, 6.9], ["Hybrid inverter", 960, 350, 4.1, 6.9], ["Lithium battery, 10 kWh", 900, 470, 5.4, 10.1], ["BMS guards every cell", 900, 560, 7.5, 10.1], ["Python controller", 830, 640, 10.4, 13]].map(([l, x, y, a, b]) => `<div class="chip" ${at(x, y)} data-in="${a}" data-out="${b}" data-fx="pop">${l}</div>`).join("")}
      <div class="chip chip--hv" ${at(120, 100)} data-in="13.3" data-fx="pop">Grid off</div>
      <div class="big on-dark" ${at(110, 200)} data-in="14.6" data-fx="rise" style="font-size:230px">~10 ms</div>
      <svg ${at(120, 470, 760, 200)} viewBox="0 0 760 200" data-in="17.2">${line("sine", path(Array.from({ length: 191 }, (_, i) => [i * 4, 100 - 84 * Math.sin((i / 190) * Math.PI * 8)])), "#fff", 10)}</svg>
      <div class="chip" ${at(120, 700)} data-in="17.4" data-fx="pop">Clean sine wave, 230 V</div>${render}`,
    draw(t) {
      const views = [[0, 0.5, 0.5, 1.03], [2, 0.6, 0.45, 1.12], [5.1, 0.6, 0.45, 1.12], [6.1, 0.62, 0.8, 1.6], [10.0, 0.62, 0.8, 1.66], [11.0, 0.3, 0.72, 1.7], [12.9, 0.3, 0.72, 1.76], [14.0, 0.5, 0.5, 1.12], [22.2, 0.52, 0.5, 1.2]];
      let i = views.findIndex((v) => v[0] > t); if (i < 0) i = views.length - 1;
      const [a, b] = [views[Math.max(i - 1, 0)], views[i]], k = ease((t - a[0]) / (b[0] - a[0] || 1));
      camera(mix(a[1], b[1], k), mix(a[2], b[2], k), mix(a[3], b[3], k));
      blackout(fail(t, 13.3)); reveal("sine", (t - 17.2) / 2.6);
    },
  },
  inverter: {
    html: `${photo("inverter-b", 0, 0, 660, 1080, "", "50% 30%")}
      <h2 ${at(760, 90, 1100)} data-in=".3" data-out="5.7" data-fx="rise">Off the shelf: gives up early</h2>
      <h2 ${at(760, 90, 1100)} data-in="6" data-fx="rise">Reworked: full power to the end</h2>
      <svg ${at(760, 340, 1080, 540)} viewBox="0 0 1080 540">${[60, 235, 410].map((y) => `<path d="M0 ${y}H1080" stroke="#c6ccce" stroke-width="3"/>`).join("")}<path id="gain" d="M640 60C720 60 760 200 900 410H980V60Z" fill="#ff6a00" opacity="0"/>
      ${line("stock", "M0 70H620C740 70 780 230 900 410", "#495359")}${line("mod", "M0 60H980V410", "#ff6a00", 13)}
      <text x="0" y="470" font-size="36" fill="#495359">58.8 V, full</text><text x="620" y="470" font-size="36" fill="#495359" text-anchor="middle">48 V</text><text x="1080" y="470" font-size="36" fill="#495359" text-anchor="end">42 V, empty</text><text x="0" y="38" font-size="36" fill="#495359">Output power, 5 kW</text></svg>
      <div class="chip" ${at(760, 640)} data-in="3.5" data-out="8.8" data-fx="pop">Stock: power fades from 48 V</div>
      <div class="chip chip--hv" ${at(760, 640)} data-in="9.3" data-fx="pop">The BMS sets the limits</div>`,
    draw(t) { reveal("stock", (t - 1.6) / 3); reveal("mod", (t - 6.2) / 3); $("#gain").setAttribute("opacity", 0.22 * ramp(t, 13.3, 14.5)); },
  },
  bms: {
    html: `<div class="full"><div class="cam" id="cam"><img src="${IMG}bms.jpg"></div></div>
      <div class="chip" ${at(120, 90)} data-in=".5" data-out="6.4" data-fx="pop">Battery management system, 14 cell groups</div>
      <div class="chip chip--hv" ${at(120, 190)} data-in="3.4" data-out="6.4" data-fx="pop">Stronger MOSFETs</div>
      <div ${at(110, 90)} data-in="6.6" data-fx="rise" style="background:rgb(232 235 236/.93);border-radius:14px;padding:38px 50px 34px"><div class="big" id="amps" style="font-size:210px"></div><p style="margin-top:18px">continuous, before: 100 A</p></div>${render}`,
    draw(t) { camera(mix(0.35, 0.62, ramp(t, 0, 10.6)), mix(0.62, 0.45, ramp(t, 0, 10.6)), mix(1.35, 1.08, ramp(t, 0, 10.6))); $("#amps").textContent = `${Math.round(mix(100, 150, ramp(t, 6.8, 8.6)))} A`; },
  },
  v1: {
    html: `${photo("pack-layout", 0, 0, 1000, 1080)}<canvas id="pack" width="920" height="920" ${at(1000, 60, 920, 920)}></canvas>
      ${[["Cells in holders", "cells", 2.7], ["Insulation", "copper", 5.5], ["Nickel plates", "nickel_top", 6.7]].map(([l, layer, a]) => `<div class="pin" data-layer="${layer}" data-in="${a}" data-out="${a < 6 ? a + 2.6 : 99}" data-fx="pop"></div><div class="chip" ${at(1080, 40)} data-in="${a}" data-out="${a === 2.7 ? 5.4 : a === 5.5 ? 6.6 : 99}" data-fx="pop">${l}</div>`).join("")}
      <div class="chip" ${at(40, 40)} data-in=".5" data-fx="pop">My photo: generation 1</div>${render}`,
    draw(t) { const k = ramp(t, 0.8, 3.4); pack(k); const a = anchors[Math.round(k * 47)]; document.querySelectorAll(".pin").forEach((p) => { const [x, y] = a[p.dataset.layer]; p.style.left = `${1000 + x * 920 - 13}px`; p.style.top = `${60 + y * 920 - 13}px`; }); },
  },
  weld: {
    html: `<div class="full"><div class="cam" id="cam"><img src="${IMG}modules-welded.jpg" style="object-position:50% 40%"></div></div>
      <div class="chip" ${at(120, 90)} data-in=".6" data-fx="pop">Spot welded, cell by cell</div>
      ${photo("copper-strip", 1240, 90, 600, 600, 'data-in="2.8" data-fx="wipe"')}<div class="chip" ${at(1240, 710)} data-in="3.4" data-fx="pop">0.30 mm copper strip</div>
      <div class="chip" ${at(120, 190)} data-in="5.6" data-fx="pop">Terminals: short, controlled heat</div>
      <div class="chip chip--hv" ${at(120, 290)} data-in="9.5" data-fx="pop">An overheated cell fails</div>`,
    draw(t, D) { camera(mix(0.4, 0.6, t / D), mix(0.35, 0.6, t / D), mix(1.05, 1.22, t / D)); },
  },
  v2: {
    html: `<div class="full"><div class="cam" id="cam"><img src="${IMG}pouch.jpg"></div></div>
      ${photo("pouch-cells", 1230, 90, 610, 760, 'data-in="2.6" data-out="7.6" data-fx="wipe"')}<div class="chip" ${at(1230, 870)} data-in="2.9" data-out="7.6" data-fx="pop">My photo: LG pouch cells</div>
      ${[["High current for longer", 7.9], ["Stays cooler", 10], ["Much smaller box", 12.1]].map(([l, a], i) => `<div class="chip" ${at(1130, 250 + i * 120)} data-in="${a}" data-fx="pop" style="font-size:54px">${l}</div>`).join("")}
      <div class="chip" ${at(120, 90)} data-in=".4" data-fx="pop">Generation 2</div>${render}`,
    draw(t) { const k = ramp(t, 0, 3); camera(mix(0.5, 0.72, k), 0.55, mix(1.1, 1.28, k)); },
  },
  software: {
    html: `<div class="term" ${at(110, 100, 850, 690)}><i>def</i> tick(self, s, dt):
    avg = self.load.update(s.load_w, dt)
    left = <u>runtime_hours</u>(bat, s.soc,
                         avg - s.pv_w)
    <i>if</i> s.grid <i>is</i> GridState.ONLINE:
        plan = <u>plan_charge</u>(bat, s.soc,
                           s.hours_left)
    limit = self.governor.step(
        s.soc, s.load_w)
    <i>return</i> Decision(left, limit)</div>
      <p ${at(1050, 96)} data-in="4.1" style="color:var(--ink-2)">Time left</p><div class="big" id="left" ${at(1040, 156)} data-in="4.1" data-fx="rise" style="font-size:170px"></div>
      <svg ${at(1050, 380, 760, 330)} viewBox="0 0 760 330" data-in="4.1"><path d="M0 300H760" stroke="#c6ccce" stroke-width="4"/><path id="cap" d="M0 120H760" stroke="#16813f" stroke-width="7" stroke-dasharray="16 14" opacity="0"/><path id="load" fill="none" stroke="#ff6a00" stroke-width="9" stroke-linejoin="round"/></svg>
      <p ${at(1050, 730)} data-in="4.3" data-out="10.8" style="color:var(--ink-2)">Consumption, watts</p>
      <div class="chip chip--ok" ${at(1050, 728)} data-in="11.4" data-fx="pop">Spike capped, 3 days stay reserved</div>`,
    draw(t) {
      const now = clamp((t - 4.2) / 11) * 760, points = [];
      for (let x = 0; x <= now; x += 5) { const spike = x > 455 ? 230 * Math.exp(-(((x - 520) / 34) ** 2)) : 0; points.push([x, Math.max(240 - 14 * Math.sin(x / 31) - 8 * Math.sin(x / 9) - spike, 120)]); }
      $("#load").setAttribute("d", path(points.length ? points : [[0, 240]]));
      $("#cap").setAttribute("opacity", ramp(t, 10.8, 11.4));
      const h = runtimeHours(bat, mix(0.86, 0.84, clamp((t - 4) / 12)), 80);
      $("#left").textContent = `${Math.floor(h / 24)} d ${Math.floor(h % 24)} h`;
    },
  },
  charging: {
    html: `<h2 ${at(120, 90)} data-in=".3" data-fx="rise">It knows the timetable</h2>
      ${[[4, 2.6, "#16813f"], [2, 7, "#ff6a00"]].map(([h, a, c], i) => `<div ${at(120 + i * 880, 270, 800, 560)} data-in="${a}" data-fx="rise"><p style="font-size:56px"><b>${h} hours of grid</b></p><div class="cell" style="margin-top:24px;width:760px;height:190px"><i id="fill${h}" style="background:${c}"></i></div><p style="margin-top:26px;display:flex;gap:40px;align-items:baseline"><span class="big" id="soc${h}" style="font-size:130px;white-space:nowrap"></span><span id="amp${h}" style="font-size:46px"></span></p></div>`).join("")}
      <div class="chip" ${at(1000, 790)} data-in="9.95" data-fx="pop" style="display:flex;gap:22px;align-items:center"><svg id="fan" width="54" height="54" viewBox="-50 -50 100 100">${[0, 120, 240].map((r) => `<path transform="rotate(${r})" d="M0 0C-22-14-24-44 4-48 22-40 14-14 0 0Z" fill="#fff"/>`).join("")}</svg>Fans and liquid cooling: maximum</div>
      <div class="chip chip--ok" ${at(120, 790)} data-in="4.9" data-fx="pop">Moderate current, cool cells</div>`,
    draw(t) {
      for (const [h, a, b, start] of [[4, 4.4, 9.4, 0.4], [2, 9.6, 13.6, 0.4]]) {
        const plan = planCharge(bat, start, h, h), soc = mix(start, plan.target, clamp((t - a) / (b - a)));
        $(`#fill${h}`).style.width = `${soc * 100}%`;
        $(`#soc${h}`).textContent = `${Math.round(soc * 100)} %`;
        $(`#amp${h}`).textContent = t < a ? "" : t < b ? `${h === 4 ? "moderate" : "fast"}, ${Math.round(plan.currentA)} A` : h === 4 ? "full" : "stops here";
      }
      $("#fan").style.transform = `rotate(${t * 700}deg)`;
    },
  },
  solar: {
    html: `<div class="full"><div class="cam" id="cam"><img src="${IMG}panels.jpg"></div></div>
      <div ${at(120, 540, 780)} data-in="1.4" data-fx="rise" style="background:rgb(232 235 236/.94);border-radius:14px;padding:36px 44px"><p id="when" style="font-size:44px;font-weight:600"></p><div class="cell" style="margin-top:20px;height:150px"><i id="fill" style="background:#16813f"></i></div></div>`,
    draw(t, D) { camera(mix(0.45, 0.55, t / D), 0.5, mix(1.04, 1.16, t / D)); $("#fill").style.width = `${mix(54, 100, ramp(t, 1.8, 4.9))}%`; $("#when").textContent = t < 4.6 ? "Sun runs the home and tops up" : "Full for the night"; },
  },
  results: {
    html: `<div class="big" ${at(110, 150)} data-in=".5" data-out="5.95" data-fx="rise" style="font-size:520px">5</div><h2 ${at(560, 300)} data-in=".9" data-out="5.95" data-fx="rise">days without<br>any charging</h2><p ${at(564, 540)} data-in="1.6" data-out="5.95" style="color:var(--ink-2);font-size:44px">Essential circuits, about 75 W on average</p>
      <h2 ${at(120, 80)} data-in="6.2" data-out="12.2" data-fx="rise">3 homes</h2><p ${at(120, 850)} data-in="8.2" data-out="12.2" style="font-size:46px">Mine, my grandmother’s and a family friend’s</p>
      ${[["inverter-a", 6.6], ["inverter-b", 6.9], ["inverter-c", 7.2]].map(([n, a], i) => `${photo(n, 120 + i * 570, 220, 540, 610, `data-in="${a}" data-out="12.2" data-fx="wipe"`, "50% 32%")}`).join("")}
      <div class="big" ${at(110, 150)} data-in="12.6" data-fx="rise" style="font-size:520px">5</div><h2 ${at(560, 300)} data-in="13.4" data-fx="rise">reworked<br>inverters sold</h2><p ${at(564, 540)} data-in="15.5" style="color:var(--ink-2);font-size:44px">to people who build their own stations</p>`,
  },
  skills: {
    robot: true,
    html: `${robot(1180, 60, 930)}${[["Power electronics", 0.35], ["Battery engineering", 1.8], ["Soldering, spot welding", 3.24], ["Python software", 5.06], ["Designing for safety", 6.4]].map(([l, a], i) => `<h2 ${at(120, 120 + i * 146, 1150)} data-in="${a}" data-fx="rise" style="font-size:80px${i === 4 ? ";color:#a83f00" : ""}">${l}</h2>`).join("")}`,
  },
  outro: {
    html: `${room()}<div class="shade" style="background:rgb(43 32 24/.55)" data-in="4.4"></div>
      <h1 class="on-dark" ${at(120, 260)} data-in="4.6" data-fx="rise">Thanks for watching</h1>
      <p class="on-dark" ${at(126, 440)} data-in="5" data-fx="rise" style="font-size:52px">Created by <b>tyr2604-cyber</b></p>
      <div class="chip chip--hv" ${at(126, 560)} data-in="5.9" data-fx="pop" style="font-size:44px">${REPO}</div>${render}`,
    draw(t) { blackout(1); camera(mix(0.42, 0.5, ramp(t, 0, 5)), 0.55, mix(1.3, 1.04, ramp(t, 0, 5))); },
  },
};

/* ---------- one frame ---------- */
let current = null;
const loaded = async () => { await Promise.all([...document.images].filter((m) => m.src).map((m) => m.decode().catch(() => { throw new Error(`missing image ${m.src}`); }))); await document.fonts.ready; };

window.seek = async (name, frame) => {
  const meta = timing.find((s) => s.name === name), scene = SCENES[name], t = frame / FPS, D = meta.dur;
  if (current !== name) { $("#scene").innerHTML = scene.html.replace(/style="([^"]*)"([^<>]*?) style="([^"]*)"/g, 'style="$1;$3"$2'); current = name; await document.fonts.load("640 90px Archivo"); }
  scene.draw?.(t, D);
  for (const el of document.querySelectorAll("[data-in],[data-out]")) {
    const a = Number(el.dataset.in ?? -9), b = Number(el.dataset.out ?? 99), k = out((t - a) / 0.55), gone = clamp((t - b) / 0.2 + 1);
    el.style.visibility = t < a || t >= b ? "hidden" : "";
    el.style.opacity = Math.min(clamp((t - a) / 0.25), 1 - gone);
    if (el.dataset.fx === "rise") el.style.transform = `translateY(${(1 - k) * 46}px)`;
    if (el.dataset.fx === "pop") el.style.transform = `scale(${mix(0.86, 1, k)})`;
    if (el.dataset.fx === "wipe") { el.style.clipPath = `inset(0 ${(1 - ramp(t, a, a + 0.8)) * 100}% 0 0 round 10px)`; el.firstElementChild.style.transform = `scale(${mix(1.18, 1.02, out((t - a) / 4))})`; }
  }
  if (scene.robot) $("#robot").src = `/build/robot/${name}/${String(frame).padStart(4, "0")}.png`;
  const cap = meta.caps.find(([a, b]) => t >= a - 0.05 && t <= b + 0.25);
  const box = $("#caption");
  box.textContent = cap?.[2] ?? "";
  box.style.visibility = cap ? "" : "hidden";
  $("#fade").style.opacity = 1 - clamp(Math.min(t / 0.25, (D - t) / 0.25));
  await loaded();
};
window.scenes = timing.map((s) => ({ name: s.name, frames: Math.round(s.dur * FPS) }));
document.documentElement.dataset.ready = "1";
