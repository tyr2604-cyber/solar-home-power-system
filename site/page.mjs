/** The whole page as one function: copy + image manifest in, HTML out. */
const USER = "https://github.com/tyr2604-cyber";
const REPO = `${USER}/solar-home-power-system`;
const SITE = "https://tyr2604-cyber.github.io/solar-home-power-system/";

const EMPTY = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg'/%3E";

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const pct = (n) => `${(n * 100).toFixed(3)}%`;

export function page(t, { images, hero, css, languages }) {
  const de = t.lang === "de";
  const root = de ? "../" : "";
  const img = (name) => `${root}assets/img/r/${name}`;
  const url = de ? `${SITE}de/` : SITE;
  const docs = de ? `${REPO}/blob/main/README.de.md#dokumentation` : `${REPO}#documentation`;

  const srcset = (name, ext) => images[name].widths.map((w) => `${img(`${name}-${w}.${ext}`)} ${w}w`).join(", ");
  const picture = (name, alt, sizes, attrs = 'loading="lazy"') => {
    const { width, height, widths, color } = images[name];
    return `<picture><source type="image/avif" srcset="${srcset(name, "avif")}" sizes="${sizes}"><img src="${img(`${name}-${widths.at(-1)}.webp`)}" srcset="${srcset(name, "webp")}" sizes="${sizes}" width="${width}" height="${height}" alt="${esc(alt)}" style="background:${color}" decoding="async" ${attrs}></picture>`;
  };
  const patch = (view, part) => {
    const r = hero[view][part];
    return `<img class="patch patch--${part}" src="${EMPTY}" data-src="${img(`off-${view}-${part}.avif`)}" alt="" style="left:${pct(r.left)};top:${pct(r.top)};width:${pct(r.width)};height:${pct(r.height)}">`;
  };
  const range = (id, label, min, max, step, value, hint = "") => `
        <div class="field"><label for="${id}">${esc(label)}</label><output for="${id}" id="${id}-out"></output>
          <input type="range" id="${id}" min="${min}" max="${max}" step="${step}" value="${value}">${hint ? `<small>${esc(hint)}</small>` : ""}</div>`;

  const visual = {
    inverter: `<figure class="case__chart"><svg viewBox="0 0 520 340" role="img" aria-label="${esc(`${t.eng.chart.stock}. ${t.eng.chart.mod}.`)}">
            <path class="grid" d="M60 40H490M60 150H490M60 260H490"/>
            <path class="stock" pathLength="1" d="M60 60H305C350 62 380 215 415 260"/>
            <path class="mod" pathLength="1" d="M60 52H478V260"/>
            <text x="60" y="22">${esc(t.eng.chart.y)}, 5 kW</text><text x="60" y="288">58.8 V</text><text x="305" y="288" text-anchor="middle">48 V</text><text x="490" y="288" text-anchor="end">42 V</text><text x="275" y="318" text-anchor="middle">${esc(t.eng.chart.x)}</text>
          </svg><figcaption><span class="key key--mod">${esc(t.eng.chart.mod)}</span><span class="key key--stock">${esc(t.eng.chart.stock)}</span></figcaption></figure>`,
    bms: `<figure class="render">${picture("bms", t.eng.items[1].alt, "(max-width: 860px) 100vw, 620px")}<figcaption>${esc(t.render)}</figcaption></figure>`,
    pouch: `<figure class="render">${picture("pouch", t.eng.items[2].alt, "(max-width: 860px) 100vw, 620px")}<figcaption>${esc(t.render)}</figcaption></figure>`,
    schedule: `<div class="modes" aria-hidden="true">
            <div class="mode mode--long"><span>${esc(t.eng.modes.long)}</span><i></i><b>100 %</b></div>
            <div class="mode mode--short"><span>${esc(t.eng.modes.short)}</span><i></i><b>80 %</b></div></div>`,
  };

  const ld = {
    "@context": "https://schema.org", "@type": "SoftwareSourceCode", name: t.title, description: t.description, url,
    codeRepository: REPO, programmingLanguage: "Python", license: "https://opensource.org/license/mit", inLanguage: languages,
    image: `${SITE}assets/img/og.jpg`, author: { "@type": "Person", name: "tyr2604-cyber", url: USER },
  };

  return `<!DOCTYPE html>
<html lang="${t.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(t.title)}</title>
<meta name="description" content="${esc(t.description)}">
<meta name="author" content="tyr2604-cyber">
<meta name="theme-color" content="#3a2d20">
<link rel="canonical" href="${url}">
<link rel="alternate" hreflang="en" href="${SITE}">
<link rel="alternate" hreflang="de" href="${SITE}de/">
<link rel="alternate" hreflang="x-default" href="${SITE}">
<meta property="og:type" content="website">
<meta property="og:url" content="${url}">
<meta property="og:title" content="${esc(t.title)}">
<meta property="og:description" content="${esc(t.description)}">
<meta property="og:locale" content="${de ? "de_DE" : "en_US"}">
<meta property="og:image" content="${SITE}assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23ff6a00'/%3E%3Cpath d='M18 4 8 18h7l-1 10 10-14h-7z' fill='%23fff'/%3E%3C/svg%3E">
<link rel="preload" as="image" type="image/avif" href="${img("room-1920.avif")}" imagesrcset="${srcset("room", "avif")}" imagesizes="max(100vw, 177.8svh)" media="(min-aspect-ratio: 1/1)" fetchpriority="high">
<link rel="preload" as="image" type="image/avif" href="${img("room-portrait-1000.avif")}" imagesrcset="${srcset("room-portrait", "avif")}" imagesizes="max(100vw, 60svh)" media="not all and (min-aspect-ratio: 1/1)" fetchpriority="high">
<link rel="preload" as="font" type="font/woff2" href="${root}assets/fonts/archivo.woff2" crossorigin>
<style>@font-face{font-family:Archivo;src:url(${root}assets/fonts/archivo.woff2) format("woff2");font-weight:400 700;font-stretch:100% 125%;font-display:swap}
${css}</style>
<script>${de ? "" : 'if(/[?&]lang=de/.test(location.search))location.replace("de/"+location.hash);'}(function(c,n){c.add("js");if(!matchMedia("(prefers-reduced-motion:reduce)").matches&&!(n&&(n.saveData||/2g/.test(n.effectiveType))))c.add("pin")})(document.documentElement.classList,navigator.connection)</script>
<script type="module" src="${root}assets/js/main.js"></script>
<script type="application/ld+json">${JSON.stringify(ld)}</script>
</head>
<body>
<a class="skip" href="#main">${esc(t.skip)}</a>
<header class="bar">
  <a class="bar__name" href="#top">tyr2604-cyber</a>
  <nav aria-label="${de ? "Hauptnavigation" : "Main"}"><ul>${Object.entries({ why: "why", inside: "inside", photos: "photos", engineering: "engineering", planner: "planner", film: "film", creator: "creator" })
    .map(([key, id]) => `<li><a href="#${id}">${esc(t.nav[key])}</a></li>`).join("")}</ul></nav>
  <a class="bar__lang" href="${de ? "../" : "de/"}" hreflang="${t.other.lang}" lang="${t.other.lang}" aria-label="${t.other.short}, ${t.other.label}">${t.other.short}</a>
  <a class="bar__code" href="${REPO}" rel="noopener">GitHub</a>
</header>

<main id="main">
<section class="hero" id="top">
  <div class="hero__stage" style="--lqip:url(${images.room.lqip});--lqip-portrait:url(${images["room-portrait"].lqip})">
    <picture>
      <source media="(min-aspect-ratio: 1/1)" type="image/avif" srcset="${srcset("room", "avif")}" sizes="max(100vw, 177.8svh)">
      <source media="(min-aspect-ratio: 1/1)" type="image/webp" srcset="${srcset("room", "webp")}" sizes="max(100vw, 177.8svh)">
      <source type="image/avif" srcset="${srcset("room-portrait", "avif")}" sizes="max(100vw, 60svh)">
      <img src="${img(`room-portrait-${images["room-portrait"].widths.at(-1)}.webp`)}" width="1000" height="1900" alt="${esc(t.hero.alt)}" fetchpriority="high">
    </picture>
    <div class="patches patches--wide">${patch("wide", "window")}${patch("wide", "display")}</div>
    <div class="patches patches--tall">${patch("tall", "window")}${patch("tall", "display")}</div>
  </div>
  <div class="hero__text">
    <h1>${t.hero.title.map((l) => `<span>${esc(l)}</span>`).join(" ")}</h1>
    <p class="hero__lead">${esc(t.hero.lead)}</p>
    <p class="hero__by">${esc(t.hero.by)} <a href="${USER}" rel="author noopener">tyr2604-cyber</a></p>
  </div>
  <div class="hero__panel">
    <button class="breaker" id="breaker" type="button" aria-pressed="false" data-cut="${esc(t.hero.cut)}" data-restore="${esc(t.hero.restore)}"><i aria-hidden="true"></i><span>${esc(t.hero.cut)}</span></button>
    <p id="hero-status" role="status" data-on="${esc(t.hero.onGrid)}" data-off="${esc(t.hero.onBattery)}">${esc(t.hero.onGrid)}</p>
    <dl><div><dt>${esc(t.hero.source)}</dt><dd id="hero-source" data-on="${esc(t.hero.grid)}" data-off="${esc(t.hero.battery)}">${esc(t.hero.grid)}</dd></div><div><dt>${esc(t.hero.load)}</dt><dd>182 W</dd></div><div><dt>${esc(t.hero.left)}</dt><dd id="hero-left" data-on="${esc(t.hero.full)}" data-off="38 h">${esc(t.hero.full)}</dd></div></dl>
    <span class="tag">${esc(t.render)}</span>
  </div>
</section>

<section class="why wrap" id="why">
  <div class="why__text"><h2>${esc(t.why.title)}</h2>${t.why.text.map((p) => `<p>${esc(p)}</p>`).join("")}
    <ol class="goals">${t.why.goals.map(([a, b]) => `<li><strong>${esc(a)}</strong>${esc(b)}</li>`).join("")}</ol></div>
  <dl class="facts">${t.why.facts.map(([n, u, d]) => `<div><dt><b>${esc(n)}</b> ${esc(u)}</dt><dd>${esc(d)}</dd></div>`).join("")}</dl>
</section>

<section class="inside" id="inside" style="--steps:${t.inside.steps.length}">
  <div class="inside__pin">
    <div class="inside__stage">
      <img class="inside__still" src="${root}assets/seq/800/047.avif" width="920" height="920" alt="${esc(t.inside.alt)}" loading="lazy" decoding="async">
      <canvas id="pack" width="920" height="920" aria-hidden="true" data-base="${root}assets/seq/"></canvas>
      <i class="inside__dot" aria-hidden="true"></i>
    </div>
    <div class="inside__text"><h2>${esc(t.inside.title)}</h2>
      <ol>${t.inside.steps.map(([id, a, b], i) => `<li data-layer="${id}"${i ? "" : ' class="is-on"'}><strong>${esc(a)}</strong><p>${esc(b)}</p></li>`).join("")}</ol>
      <p class="inside__hint">${esc(t.inside.hint)}</p></div>
    <span class="tag tag--dark">${esc(t.render)}</span>
  </div>
  <p class="inside__note wrap">${esc(t.inside.note)}</p>
</section>

<section class="photos wrap" id="photos">
  <div class="head"><h2>${esc(t.photos.title)}</h2><p>${esc(t.photos.text)}</p></div>
  <ul class="photos__grid">${t.photos.items.map(([id, a, b]) => `<li class="photo photo--${id}"><button type="button" data-full="${img(`${id}-${images[id].widths.at(-1)}.avif`)}" data-w="${images[id].width}" data-h="${images[id].height}">${picture(id, `${a}. ${b}`, "(max-width: 700px) 100vw, 44vw")}<span><strong>${esc(a)}</strong>${esc(b)}</span></button></li>`).join("")}</ul>
  <dialog id="lightbox" aria-label="${esc(t.photos.title)}"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw="><p></p><button type="button">${esc(t.photos.close)}</button></dialog>
</section>

<section class="eng" id="engineering"><div class="wrap">
  <h2>${esc(t.eng.title)}</h2>
  ${t.eng.items.map((c) => `<article class="case" id="${c.id}">
    <div class="case__visual">${visual[c.id]}</div>
    <div class="case__text"><h3>${esc(c.title)}</h3><dl><dt>${esc(t.eng.problem)}</dt><dd>${esc(c.problem)}</dd><dt>${esc(t.eng.decision)}</dt><dd>${esc(c.decision)}</dd><dt>${esc(t.eng.result)}</dt><dd>${esc(c.result)}</dd></dl></div>
  </article>`).join("\n  ")}
  <div class="safety"><h3>${esc(t.eng.safetyTitle)}</h3><dl>${t.eng.safety.map(([a, b]) => `<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join("")}</dl></div>
</div></section>

<section class="planner" id="planner"><div class="wrap">
  <div class="head"><h2 id="planner-title">${esc(t.planner.title)}</h2><p>${esc(t.planner.text)}</p></div>
  <div class="planner__box" data-t="${esc(JSON.stringify(t.planner))}">
    <div class="planner__inputs" role="group" aria-labelledby="planner-title">${range("load", t.planner.load, 30, 1500, 10, 180, t.planner.loadHint)}${range("size", t.planner.size, 1, 30, 0.5, 10.5)}${range("on", t.planner.on, 0, 12, 0.5, 2)}${range("off", t.planner.off, 1, 48, 1, 6)}${range("pv", t.planner.pv, 0, 5, 0.1, 0)}
    </div>
    <div class="planner__out">
      <p class="verdict" id="verdict" role="status"></p>
      <figure><svg id="soc" viewBox="0 0 720 260" role="img" aria-label="${esc(t.planner.chart)}" preserveAspectRatio="none"></svg><figcaption><span class="key key--soc">${esc(t.planner.chart)}</span><span class="key key--grid">${esc(t.planner.gridOn)}</span><span class="key key--res">${esc(t.planner.reserve)}</span></figcaption></figure>
      <dl><div><dt>${esc(t.planner.runtime)}</dt><dd id="o-runtime"></dd></div><div><dt>${esc(t.planner.charging)}</dt><dd id="o-charge"></dd></div><div><dt>${esc(t.planner.need)}</dt><dd id="o-need"></dd></div></dl>
      <button class="btn btn--line" id="share" type="button">${esc(t.planner.share)}</button>
    </div>
  </div>
  <p class="small">${esc(t.planner.note)}</p>
</div></section>

<section class="soft wrap" id="software">
  <div><h2>${esc(t.soft.title)}</h2><p>${esc(t.soft.text)}</p>
    <dl>${t.soft.points.map(([a, b]) => `<dt>${esc(a)}</dt><dd>${esc(b)}</dd>`).join("")}</dl>
    <p class="links"><a class="btn" href="${REPO}" rel="noopener">${esc(t.soft.repo)}</a><a class="btn btn--line" href="${docs}" rel="noopener">${esc(t.soft.docs)}</a></p></div>
  <figure class="term"><figcaption>${esc(t.soft.install)}</figcaption><pre tabindex="0"><code><b>git clone</b> ${REPO}.git
<b>cd</b> solar-home-power-system
<b>pip install</b> -e .
<b>solar-ems plan</b> --soc 0.40 --window 2
{{plan-output}}</code></pre></figure>
</section>

<section class="film" id="film"><div class="wrap">
  <div class="head"><h2>${esc(t.film.title)}</h2><p>${esc(t.film.text)}</p></div>
  <div class="film__box"><video id="film-video" preload="none" playsinline controls>
      <source src="${root}assets/video/solar-story-720p.av1.mp4" type='video/mp4; codecs="av01.0.05M.08, mp4a.40.2"'>
      <source src="${root}assets/video/solar-story-720p.mp4" type="video/mp4">
      <track kind="captions" src="${root}assets/video/subtitles.en.vtt" srclang="en" label="English"></video>
    <button id="film-play" type="button" aria-label="${esc(t.film.play)}"><img src="${img("poster.webp")}" width="1280" height="720" alt="" loading="lazy" decoding="async"><span aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></svg></span></button></div>
  <p class="links"><a href="${root}assets/video/solar-story-1080p.mp4" download>${esc(t.film.full)}</a><a href="${REPO}/blob/main/docs/video/storyboard.md" rel="noopener">${esc(t.film.story)}</a></p>
</div></section>

<section class="creator wrap" id="creator">
  <div><h2>${esc(t.creator.title)}</h2><p>${esc(t.creator.text)}</p>
    <p class="links"><a class="btn" href="${USER}" rel="author noopener">${esc(t.creator.profile)}</a><a class="btn btn--line" href="${REPO}" rel="noopener">${esc(t.creator.code)}</a></p></div>
  <ul>${t.creator.skills.map(([a, b, h]) => `<li><a href="${h}"><strong>${esc(a)}</strong><span>${esc(b)}</span><em>${esc(t.creator.see)}</em></a></li>`).join("")}</ul>
</section>
</main>

<footer class="foot"><div class="wrap">
  <p class="small">${esc(t.footer.note)}</p>
  <p class="foot__row"><span>© 2026 <a href="${USER}" rel="author noopener">tyr2604-cyber</a>, ${esc(t.footer.license)}</span><a href="${docs}" rel="noopener">${esc(t.footer.docs)}</a><a href="${REPO}/blob/main/docs/assets/CREDITS.md" rel="noopener">${esc(t.footer.credits)}</a><a href="#top">${esc(t.footer.top)}</a></p>
</div></footer>
</body>
</html>
`;
}
