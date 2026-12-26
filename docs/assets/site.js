/* Home Solar Power Station: site behaviour (i18n, scroll story, interactions) */
{
const I18N = {
en: {
"brand":"Solar Station","nav.story":"Story","nav.build":"Build","nav.video":"Video","nav.sw":"Software","nav.homes":"Results",
"hero.k":"Solar · Grid · Hand-built battery · Python","hero.t1":"Blackouts happen.","hero.t2":"Nobody notices.",
"hero.p":"A home power station built from scratch: it switches to battery in about 10 ms, plans its charging around the outage schedule and keeps a fridge, router and lights running for up to five days.",
"hero.watch":"Watch the 3-minute story","hero.how":"Scroll the story","hero.scroll":"SCROLL",
"mask.t":"14 modules. Every cell welded by hand.","mask.p":"Battery generation 1, assembled: nickel plates spot-welded onto every cell, glass-epoxy insulation between the rows.",
"st.k":"01 · The problem","st.p":"Scheduled blackouts, several times a day. Sometimes the grid came back for four hours, sometimes for only two. The goal was simple: a home where a blackout is a non-event.","st.acc":["blackouts,","non-event."],
"n1.t":"From grid to battery. No flicker.","n1.p":"A hybrid inverter with a clean sine wave takes over in about ten milliseconds. Routers don't reboot, clocks don't reset.",
"n2.t":"On battery alone.","n2.p":"About ten kilowatt-hours keep the essential circuits running for up to five days with no charging at all.",
"n3.t":"More current through the BMS.","n3.p":"Stock MOSFETs desoldered by hand and replaced with stronger parts: from about 100 A to about 150 A continuous.",
"n4.t":"Built, installed, still running.","n4.p":"My home, my grandmother's apartment and a family friend's home. Plus five reworked inverters sold to other builders.",
"u.days":"days","u.homes":"homes",
"ar.k":"02 · Architecture","ar.t":"One box connects everything.","ar.p":"A hybrid inverter joins solar, grid, battery and home. The BMS protects every cell. A Python energy manager decides how to charge and how much to give.",
"d.pv":"Solar PV","d.pvsub":"~1.8 kWp","d.grid":"Grid","d.gridsub":"scheduled windows","d.inv":"Inverter","d.bat":"Battery + BMS","d.home":"Home","d.homesub":"all circuits","d.emssub":"forecast · control",
"s1.t":"GRID ON","s1.d":"The home runs from the grid. The battery charges, and the window length picks the strategy.",
"s2.t":"GRID OFF","s2.d":"The inverter switches to the battery in about 10 ms. The EMS guards a 3-day reserve.",
"s3.t":"DAYTIME","s3.d":"Solar carries the load and tops the battery up, so the stored energy is left for the night.",
"bu.k":"03 · The build","bu.t":"Every step, from cells to a working home.",
"c1.t":"Cells, insulation, nickel","c1.p":"Generation 1 laid out before assembly: cell modules in holders, glass-epoxy insulation boards and perforated nickel plates, one set per module.",
"c2.t":"14 modules, spot-welded","c2.p":"Every cell spot-welded: a few milliseconds of current, almost no heat in the cell. 14 parallel groups in series give 14S, 42–58.8 V.",
"c3.t":"Copper + nickel for current","c3.p":"0.30 mm copper strip on the high-current paths, nickel on top for clean welds. Terminals soldered in short, controlled bursts.",
"c4.t":"Inverter rework","c4.p":"Stock inverters start cutting power at about 48 V, long before a 14S pack is empty. Voltage sensing and thresholds were re-tuned so the BMS, not the inverter, sets the limits.",
"ch.stock":"stock: derates from 48 V","ch.mod":"reworked: full power to 42 V",
"c5.t":"BMS upgrade","c5.p":"Hot-air rework: stock MOSFETs out, stronger low-resistance parts in. About 1.5× the continuous current, cooler under load.",
"c6.t":"Generation 2: LG pouch cells","c6.p":"Flat lithium-polymer cells, the same family as phone batteries. High current for hours, cooler than 18650 / 21700 cells, a much smaller box.",
"c7.t":"Solar on top","c7.p":"Panels carry the daytime load and top the battery up, so the stored energy is left for the night.",
"c8.t":"Wired in and commissioned","c8.p":"Breakers, cabling, BMS setup, balancing and load tests. Then the real test: the next blackout.",
"c9.k":"Result","c9.p":"devices rebooted during an outage.",
"vi.k":"04 · The film","vi.t":"Meet Volt. He explains it in 3 minutes.","vi.lang":"English narration · English subtitles","vi.dl":"1080p file ↓","vi.sb":"Storyboard, second by second →",
"li.k":"05 · What I did",
"r1.t":"Inverter rework","r1.p":"Re-tuned the battery voltage window to 42–58.8 V so the BMS owns the limits and full power stays available to the end. Done on my own unit and five more for other builders.",
"r2.t":"BMS & power paths","r2.p":"MOSFETs replaced by hand for about 1.5× continuous current; copper + nickel on the high-current paths; terminals soldered without heating a single cell.",
"r3.t":"Battery engineering","r3.p":"Two generations: 14S cylindrical cells, spot-welded module by module, then compact LG pouch cells that run cooler in a much smaller box.",
"r4.t":"Python energy manager","r4.p":"Runtime forecast, a protected 72-hour reserve and charging planned around the outage schedule. 23 tests, CI, a simulator and a CLI.",
"sw.k":"06 · Software","sw.t":"A Python brain that knows the schedule.",
"m.b.w":"4-hour grid window","m.b.d":"Moderate current spread over the window. Cells stay cool, charge to 100 %.",
"m.f.w":"2-hour grid window","m.f.d":"Maximum current, fans + liquid cooling at full power, stop at 80 % to keep the cells cool.",
"sw.c1":"Simulated: 4-hour windows charge to 100 %, 2-hour windows stop at 80 %.","sw.c2":"Simulated: 4.9 days at ~75 W essential load with no grid and no sun.",
"ho.k":"07 · Results","ho.t":"Three homes. Three inverter platforms.",
"h1.t":"Clean wall install","h1.p":"Inverter, cable duct and breaker box: finished and running without user action.",
"h2.t":"Wired into the board","h2.p":"Hybrid inverter connected to the distribution board with separate protection.",
"h3.t":"During commissioning","h3.p":"Wiring and tests before the cover goes on. Same control logic, different hardware.",
"sx.1":"switchover, clean sine wave","sx.2":"autonomy without charging","sx.3":"homes installed","sx.4":"reworked inverters sold",
"sf.k":"08 · Safety","sf.t":"An overheated cell is how batteries fail. So nothing gets hot.",
"note":"A note on the numbers: the station was built several times and evolved along the way. Component values describe the representative generation-2 configuration; the charts come from the included simulator.",
"ft":"Home Solar Power Station · MIT License","ft.code":"Source code","ft.docs":"Documentation","ft.top":"Back to top ↑",
"play":"Play video","title":"Home Solar Power Station: blackout-proof energy, built from scratch",
"risks":[["Cell overheating","Spot welding on cells; soldering only on terminals, in short bursts."],["Over-charge / over-discharge","BMS cell-level cut-offs; the inverter cuts off below the BMS; 8 % planning reserve."],["Over-current","Upgraded MOSFETs sized above the inverter rating; fused main cable."],["Heat while fast charging","FAST only in short windows, 80 % cap, maximum cooling, derating from 35 °C, pause at 45 °C."],["Charging in the cold","Blocked below 0 °C to prevent lithium plating."],["Short circuits","Insulated tools, insulation boards, pack built with the main path open."]],
"chips":["Power electronics","Li-ion battery design","BMS integration","SMD rework & soldering","Spot welding","Thermal management","Python","Control algorithms","Simulation & testing","CI/CD","Technical writing EN/DE","Real customers"]
},
de: {
"brand":"Solar-Kraftwerk","nav.story":"Geschichte","nav.build":"Aufbau","nav.video":"Video","nav.sw":"Software","nav.homes":"Ergebnisse",
"hero.k":"Solar · Netz · Selbst gebauter Akku · Python","hero.t1":"Der Strom fällt aus.","hero.t2":"Niemand merkt es.",
"hero.p":"Ein Heimkraftwerk, von Grund auf selbst gebaut: Es schaltet in etwa 10 ms auf den Akku um, plant das Laden nach dem Abschaltplan und hält Kühlschrank, Router und Licht bis zu fünf Tage am Laufen.",
"hero.watch":"Die Geschichte in 3 Minuten","hero.how":"Geschichte scrollen","hero.scroll":"SCROLLEN",
"mask.t":"14 Module. Jede Zelle von Hand geschweißt.","mask.p":"Akku Generation 1, montiert: Nickel-Verbinder auf jede Zelle punktgeschweißt, Glas-Epoxid-Isolierung zwischen den Reihen.",
"st.k":"01 · Das Problem","st.p":"Geplante Abschaltungen, mehrmals am Tag. Mal kam das Netz für vier Stunden zurück, mal nur für zwei. Das Ziel war einfach: eine Wohnung, in der ein Stromausfall kein Ereignis ist.","st.acc":["Abschaltungen,","Ereignis"],
"n1.t":"Vom Netz auf den Akku. Ohne Flackern.","n1.p":"Ein Hybrid-Wechselrichter mit sauberem Sinus übernimmt in etwa zehn Millisekunden. Router starten nicht neu, Uhren laufen einfach weiter.",
"n2.t":"Nur mit dem Akku.","n2.p":"Etwa zehn Kilowattstunden halten die wichtigen Stromkreise bis zu fünf Tage am Laufen, ganz ohne Nachladen.",
"n3.t":"Mehr Strom durch das BMS.","n3.p":"Serien-MOSFETs von Hand ausgelötet und durch stärkere ersetzt: von etwa 100 A auf etwa 150 A Dauerstrom.",
"n4.t":"Gebaut, installiert, läuft.","n4.p":"Meine Wohnung, die meiner Großmutter und die eines Bekannten der Familie. Dazu fünf umgebaute Wechselrichter für andere Selbstbauer.",
"u.days":"Tage","u.homes":"Haushalte",
"ar.k":"02 · Architektur","ar.t":"Ein Gerät verbindet alles.","ar.p":"Ein Hybrid-Wechselrichter verbindet Solar, Netz, Akku und Wohnung. Das BMS schützt jede Zelle. Ein Python-Energiemanager entscheidet, wie geladen und wie viel abgegeben wird.",
"d.pv":"Solar-PV","d.pvsub":"~1,8 kWp","d.grid":"Netz","d.gridsub":"geplante Fenster","d.inv":"Wechselrichter","d.bat":"Akku + BMS","d.home":"Wohnung","d.homesub":"alle Stromkreise","d.emssub":"Prognose · Steuerung",
"s1.t":"NETZ AN","s1.d":"Die Wohnung läuft am Netz. Der Akku lädt, und die Fensterlänge wählt die Strategie.",
"s2.t":"NETZ AUS","s2.d":"Der Wechselrichter schaltet in ca. 10 ms auf den Akku. Das EMS schützt eine 3-Tage-Reserve.",
"s3.t":"TAGSÜBER","s3.d":"Die Sonne trägt den Verbrauch und lädt nach, damit die Energie für die Nacht bleibt.",
"bu.k":"03 · Der Aufbau","bu.t":"Jeder Schritt, von der Zelle bis zur Wohnung.",
"c1.t":"Zellen, Isolierung, Nickel","c1.p":"Generation 1 vor der Montage: Zellmodule in Haltern, Isolierplatten aus Glas-Epoxid und gelochte Nickel-Verbinder, ein Satz pro Modul.",
"c2.t":"14 Module, punktgeschweißt","c2.p":"Jede Zelle punktgeschweißt: Strom für wenige Millisekunden, kaum Wärme in der Zelle. 14 Parallelgruppen in Reihe ergeben 14S, 42–58,8 V.",
"c3.t":"Kupfer + Nickel für den Strom","c3.p":"0,30 mm Kupferband auf den Hochstrompfaden, Nickel darüber für saubere Schweißpunkte. Anschlüsse mit kurzen, kontrollierten Impulsen gelötet.",
"c4.t":"Umbau des Wechselrichters","c4.p":"Serien-Wechselrichter drosseln ab etwa 48 V, lange bevor ein 14S-Akku leer ist. Spannungserfassung und Schwellen wurden neu abgestimmt, damit das BMS die Grenzen setzt.",
"ch.stock":"Serie: drosselt ab 48 V","ch.mod":"umgebaut: volle Leistung bis 42 V",
"c5.t":"BMS-Upgrade","c5.p":"Heißluft-Rework: Serien-MOSFETs raus, stärkere mit geringem Widerstand rein. Etwa 1,5-facher Dauerstrom, kühler unter Last.",
"c6.t":"Generation 2: LG-Pouchzellen","c6.p":"Flache Lithium-Polymer-Zellen, dieselbe Familie wie Smartphone-Akkus. Stundenlang hoher Strom, kühler als 18650 / 21700, ein viel kleineres Gehäuse.",
"c7.t":"Solar obendrauf","c7.p":"Die Module tragen den Tagesverbrauch und laden den Akku nach, damit die Energie für die Nacht bleibt.",
"c8.t":"Verkabelt und in Betrieb","c8.p":"Sicherungen, Verkabelung, BMS-Einrichtung, Zellausgleich und Lasttests. Dann der echte Test: der nächste Stromausfall.",
"c9.k":"Ergebnis","c9.p":"Geräte neu gestartet während eines Ausfalls.",
"vi.k":"04 · Der Film","vi.t":"Das ist Volt. Er erklärt alles in 3 Minuten.","vi.lang":"Englischer Sprecher · englische Untertitel","vi.dl":"1080p-Datei ↓","vi.sb":"Storyboard, Sekunde für Sekunde →",
"li.k":"05 · Was ich gemacht habe",
"r1.t":"Umbau Wechselrichter","r1.p":"Das Akku-Spannungsfenster auf 42–58,8 V abgestimmt, damit das BMS die Grenzen bestimmt und die volle Leistung bis zum Ende bleibt. An meinem Gerät und fünf weiteren für andere Selbstbauer.",
"r2.t":"BMS & Strompfade","r2.p":"MOSFETs von Hand getauscht für etwa 1,5-fachen Dauerstrom; Kupfer + Nickel auf den Hochstrompfaden; Anschlüsse gelötet, ohne eine einzige Zelle zu erhitzen.",
"r3.t":"Akku-Entwicklung","r3.p":"Zwei Generationen: 14S zylindrische Zellen, Modul für Modul punktgeschweißt, dann kompakte LG-Pouchzellen, die in einem viel kleineren Gehäuse kühler laufen.",
"r4.t":"Python-Energiemanager","r4.p":"Laufzeitprognose, eine geschützte 72-Stunden-Reserve und Laden nach dem Abschaltplan. 23 Tests, CI, ein Simulator und eine Kommandozeile.",
"sw.k":"06 · Software","sw.t":"Ein Python-Gehirn, das den Abschaltplan kennt.",
"m.b.w":"4-Stunden-Netzfenster","m.b.d":"Moderater Strom über das ganze Fenster. Die Zellen bleiben kühl, Laden bis 100 %.",
"m.f.w":"2-Stunden-Netzfenster","m.f.d":"Maximaler Strom, Lüfter + Wasserkühlung auf voller Leistung, Stopp bei 80 %, damit die Zellen kühl bleiben.",
"sw.c1":"Simuliert: 4-Stunden-Fenster laden bis 100 %, 2-Stunden-Fenster stoppen bei 80 %.","sw.c2":"Simuliert: 4,9 Tage bei ~75 W Grundlast ohne Netz und ohne Sonne.",
"ho.k":"07 · Ergebnisse","ho.t":"Drei Haushalte. Drei Wechselrichter-Plattformen.",
"h1.t":"Saubere Wandmontage","h1.p":"Wechselrichter, Kabelkanal und Sicherungskasten: fertig und läuft ohne Bedienung.",
"h2.t":"Am Verteiler angeschlossen","h2.p":"Hybrid-Wechselrichter am Verteilerkasten mit eigener Absicherung.",
"h3.t":"Bei der Inbetriebnahme","h3.p":"Verkabelung und Tests, bevor die Abdeckung draufkommt. Gleiche Steuerlogik, andere Hardware.",
"sx.1":"Umschaltung, sauberer Sinus","sx.2":"Autonomie ohne Laden","sx.3":"Haushalte installiert","sx.4":"umgebaute Wechselrichter verkauft",
"sf.k":"08 · Sicherheit","sf.t":"Überhitzte Zellen lassen Akkus versagen. Also wird nichts heiß.",
"note":"Hinweis zu den Zahlen: Die Anlage wurde mehrfach gebaut und hat sich weiterentwickelt. Die Bauteilwerte beschreiben die repräsentative Konfiguration der Generation 2; die Diagramme stammen aus dem enthaltenen Simulator.",
"ft":"Solar-Heimkraftwerk · MIT-Lizenz","ft.code":"Quellcode","ft.docs":"Dokumentation","ft.top":"Nach oben ↑",
"play":"Video abspielen","title":"Solar-Heimkraftwerk: stromausfallsichere Energie, selbst gebaut",
"risks":[["Überhitzung der Zellen","Punktschweißen an Zellen; Löten nur an Anschlüssen, mit kurzen Impulsen."],["Über- / Tiefentladung","Zellgenaue BMS-Abschaltung; der Wechselrichter schaltet unter dem BMS ab; 8 % Planungsreserve."],["Überstrom","Aufgerüstete MOSFETs über der Wechselrichterleistung ausgelegt; abgesichertes Hauptkabel."],["Wärme beim Schnellladen","FAST nur in kurzen Fenstern, Grenze 80 %, maximale Kühlung, Drosselung ab 35 °C, Pause bei 45 °C."],["Laden bei Kälte","Unter 0 °C gesperrt, um Lithium-Plating zu verhindern."],["Kurzschlüsse","Isoliertes Werkzeug, Isolierplatten, Aufbau mit offenem Hauptpfad."]],
"chips":["Leistungselektronik","Li-Ionen-Akkudesign","BMS-Integration","SMD-Rework & Löten","Punktschweißen","Thermomanagement","Python","Regelalgorithmen","Simulation & Tests","CI/CD","Technische Doku DE/EN","Echte Kunden"]
}
};

const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const hasGsap = !!(window.gsap && window.ScrollTrigger);
const animate = hasGsap && !reduce;
if (!animate) document.documentElement.classList.add("no-anim");

// Repository link, derived from the GitHub Pages address (owner.github.io/repo)
const REPO = (() => {
  const h = location.hostname, p = location.pathname.split("/").filter(Boolean);
  return h.endsWith(".github.io") ? `https://github.com/${h.split(".")[0]}/${p[0] || ""}`.replace(/\/$/, "") : "https://github.com/OWNER/REPO";
})();
$$("a.repo-link").forEach(a => a.href = a.href.replace("https://github.com/OWNER/REPO", REPO));

let revealST = null;
function buildReveal() {
  if (revealST) revealST.kill();
  const ws = $$("#reveal .w");
  revealST = ScrollTrigger.create({
    trigger: "#reveal", start: "top 82%", end: "bottom 45%", scrub: true,
    onUpdate: s => { const n = s.progress * ws.length; ws.forEach((w, i) => w.style.opacity = Math.min(1, Math.max(.14, .14 + (n - i) * .86))); }
  });
}

function setLang(l) {
  if (!I18N[l]) l = "en";
  const d = I18N[l];
  document.documentElement.lang = l;
  $$("[data-i18n]").forEach(el => { const v = d[el.dataset.i18n]; if (typeof v === "string") el.textContent = v; });
  const acc = d["st.acc"] || [];
  $("#reveal").innerHTML = d["st.p"].split(" ").map(w => `<span class="w${acc.includes(w) ? " a" : ""}">${esc(w)}</span>`).join(" ");
  $("#risks").innerHTML = d.risks.map(r => `<div class="risk"><b>${esc(r[0])}</b><span>${esc(r[1])}</span></div>`).join("");
  $("#chips").innerHTML = d.chips.map(c => `<span>${esc(c)}</span>`).join("");
  $$(".lang button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.lang === l)));
  const play = $("#play"); if (play) play.setAttribute("aria-label", d.play);
  $("#docslink").href = REPO + "/tree/main/docs/" + l;
  document.title = d.title;
  try { localStorage.setItem("lang", l); } catch (e) {}
  try { const u = new URL(location.href); if (l === "en") u.searchParams.delete("lang"); else u.searchParams.set("lang", l); history.replaceState(null, "", u); } catch (e) {}
  if (animate) { buildReveal(); ScrollTrigger.refresh(); }
}
$$(".lang button").forEach(b => b.addEventListener("click", () => setLang(b.dataset.lang)));

// Video: big play button, removed once playback starts
const film = $("#film"), play = $("#play");
play.addEventListener("click", () => { play.remove(); film.play().catch(() => {}); });
film.addEventListener("play", () => { if (play.isConnected) play.remove(); });

// "What I did" list: accordion + floating preview image
const peek = $("#peek"), peekImg = $("#peekImg");
$$(".row").forEach(r => {
  const b = r.querySelector("button");
  b.addEventListener("click", () => {
    const open = !r.classList.contains("open");
    $$(".row").forEach(x => { x.classList.remove("open"); x.querySelector("button").setAttribute("aria-expanded", "false"); });
    if (open) { r.classList.add("open"); b.setAttribute("aria-expanded", "true"); }
  });
  r.addEventListener("mouseenter", () => { peekImg.src = r.dataset.img; peek.classList.add("on"); });
  r.addEventListener("mouseleave", () => peek.classList.remove("on"));
});
addEventListener("mousemove", e => { peek.style.left = Math.min(e.clientX + 190, innerWidth - 160) + "px"; peek.style.top = e.clientY + "px"; }, { passive: true });

// Progress bar, solid nav, active section
const nav = $("#nav"), bar = $("#bar"), links = $$("nav ul a"), secs = links.map(a => $(a.getAttribute("href")));
function onScroll() {
  const y = scrollY, h = document.documentElement.scrollHeight - innerHeight;
  bar.style.transform = `scaleX(${h > 0 ? y / h : 0})`;
  nav.classList.toggle("solid", y > 40);
  let cur = -1; secs.forEach((s, i) => { if (s && s.getBoundingClientRect().top < innerHeight * .45) cur = i; });
  links.forEach((a, i) => a.classList.toggle("on", i === cur));
}
addEventListener("scroll", onScroll, { passive: true });

let start = "en";
const q = new URLSearchParams(location.search).get("lang");
if (q) start = q; else { try { start = localStorage.getItem("lang") || "en"; } catch (e) {} }

if (animate) {
  gsap.registerPlugin(ScrollTrigger);
  if (window.Lenis) {
    const lenis = new Lenis({ lerp: .1, smoothWheel: true });
    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a => a.addEventListener("click", e => {
      const t = a.getAttribute("href");
      if (t.length > 1 && $(t)) { e.preventDefault(); lenis.scrollTo(t === "#top" ? 0 : t); }
    }));
  }
  setLang(start);

  // Hero: intro and parallax
  gsap.from(".hero h1 .l>*", { yPercent: 110, duration: 1.2, ease: "expo.out", stagger: .12, delay: .1 });
  gsap.from(".hero .kicker,.hero p,.hero .cta", { opacity: 0, y: 24, duration: 1, ease: "power3.out", stagger: .1, delay: .45 });
  gsap.to("#heroBg", { scale: 1.18, yPercent: 8, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
  gsap.to(".hero .in", { yPercent: -30, opacity: 0, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "80% top", scrub: true } });

  // Masked word: zoom through the letters into the photo
  gsap.timeline({ scrollTrigger: { trigger: "#mask", start: "top top", end: "+=220%", pin: true, scrub: 1 } })
    .fromTo(".mask .word", { scale: 1 }, { scale: 26, ease: "power2.in", duration: 1 })
    .to(".mask .full", { opacity: 1, duration: .25 }, .72)
    .to(".mask .word", { opacity: 0, duration: .1 }, .9)
    .fromTo(".mask .cap", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .3 }, 1);

  ScrollTrigger.matchMedia({
    "(min-width: 901px)": function () {
      // Big numbers, pinned, one after another
      const items = $$(".nitem"), media = $$(".nmedia>*"), dots = $$(".ndots i");
      const nt = gsap.timeline({ scrollTrigger: { trigger: "#nums", start: "top top", end: "+=300%", pin: true, scrub: 1,
        onUpdate: s => { const k = Math.min(3, Math.floor(s.progress * 4)); dots.forEach((d, i) => d.classList.toggle("on", i === k)); } } });
      for (let i = 1; i < items.length; i++) {
        nt.to(items[i - 1], { opacity: 0, y: -60, duration: .4 }, i)
          .fromTo(items[i], { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .4 }, i + .25)
          .to(media[i - 1], { opacity: 0, scale: 1.06, duration: .5 }, i)
          .fromTo(media[i], { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, duration: .6 }, i + .1);
      }
      nt.to({}, { duration: .6 });

      // Build gallery scrolls sideways
      const track = $("#track");
      const dist = () => track.scrollWidth - innerWidth;
      const ht = gsap.to(track, { x: () => -dist(), ease: "none",
        scrollTrigger: { trigger: "#hz", start: "top top", end: () => "+=" + dist(), pin: true, scrub: 1, invalidateOnRefresh: true } });
      $$(".card img,.card .art").forEach(im => gsap.to(im, { scale: 1, ease: "none",
        scrollTrigger: { trigger: im.closest(".card"), containerAnimation: ht, start: "left right", end: "right left", scrub: true } }));
    }
  });

  // Architecture: lines draw themselves, then energy starts flowing
  const diagram = $("#diagram");
  gsap.set(".diagram .ln", { strokeDasharray: "1 1", strokeDashoffset: 1 });
  gsap.timeline({ scrollTrigger: { trigger: diagram, start: "top 75%", end: "center 50%", scrub: 1 } })
    .to(".diagram .ln", { strokeDashoffset: 0, stagger: .15, ease: "none" })
    .from(".diagram .nodes>g", { opacity: 0, y: 20, stagger: .08 }, 0);
  ScrollTrigger.create({ trigger: diagram, start: "center 55%", onEnter: () => diagram.classList.add("on") });

  // Gentle fade-up for the rest
  $$(".arch .kicker,.arch .big,.lead,.step,.build .top>*,.vid .head>*,.vbox,.list .kicker,.row,.sw .kicker,.sw .big,pre,.mode,.charts figure,.homes .kicker,.homes .big,.hcard,.stat,.safe .kicker,.safe .big,.risk,.chips,.note").forEach(el =>
    gsap.from(el, { opacity: 0, y: 40, duration: 1, ease: "power3.out", scrollTrigger: { trigger: el, start: "top 90%", once: true } }));
  gsap.from(".giant", { yPercent: 40, opacity: 0, ease: "none", scrollTrigger: { trigger: "footer", start: "top bottom", end: "top 40%", scrub: true } });
  addEventListener("load", () => ScrollTrigger.refresh());
} else {
  setLang(start);
  $("#diagram").classList.add("on");
}
onScroll();
}
