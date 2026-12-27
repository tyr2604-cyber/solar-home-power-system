[← Back to README](../README.md)

# Architecture

This repository has three parts with one shared source of truth for the numbers:

| Part | Where | What it is |
|---|---|---|
| **Energy manager** | `src/solar_ems/` | Typed, dependency-free Python package: control logic, simulator, CLI |
| **Website** | `docs/` | Static GitHub Pages site, no build step, EN/DE |
| **Film** | `tools/video/` → `docs/assets/video/` | Code-generated video: TTS, robot, scenes, subtitles, music |

The charts on the website and in the film are produced by the same simulator the tests run (`tools/make_charts.py`), and the runtime shown in the film's dashboard uses the formula from `estimator.runtime_hours`. Numbers cannot drift apart between code, docs and video.

## 1. Energy manager (`src/solar_ems`)

```mermaid
flowchart LR
    S["SystemState<br/>(one measurement)"] --> EM["EnergyManager.tick()"]
    EM --> LE["LoadEstimator<br/>EMA, τ ≈ 1 h"]
    EM -->|grid on| CP["plan_charge()<br/>BALANCED / FAST / IDLE"]
    EM -->|grid off| DG["DischargeGovernor<br/>72 h reserve"]
    LE --> RT["runtime_hours()"]
    CP --> D["Decision"]
    DG --> D
    RT --> D
    SIM["simulator.simulate()"] -.drives.-> EM
    CLI["CLI (__main__)"] -.uses.-> SIM
```

**Design rules**

- **Pure functions where possible.** `plan_charge`, `runtime_hours` and `usable_energy_wh` take values and return values. Only `LoadEstimator` (its moving average) and the simulator loop carry state.
- **Frozen configuration, mutable measurements.** `BatteryConfig` and `InverterConfig` are frozen dataclasses; `SystemState` and `Decision` are plain dataclasses passed per tick.
- **Hardware stays outside.** The package never talks to an inverter or BMS directly. A driver feeds it a `SystemState` and executes the `Decision`. That keeps everything testable without hardware.
- **Enums for modes** (`ChargeMode`, `CoolingLevel`, `GridState`) instead of strings, so invalid states can't be expressed.
- **Strict typing.** `mypy --strict` passes and the package ships `py.typed`.

| Module | Responsibility | Depends on |
|---|---|---|
| `models.py` | configuration, state, decision types | — |
| `estimator.py` | load smoothing, usable energy, runtime | models |
| `charging.py` | charge strategy from the grid window and temperature | models |
| `discharge.py` | output limit that protects the 72-hour reserve | models, estimator |
| `schedule.py` | grid-on windows, time-to-outage queries | — |
| `controller.py` | one decision per tick, composes the above | all of the above |
| `simulator.py` | minute-by-minute physics for tests and charts | controller, schedule |
| `__main__.py` | `solar-ems` command line | simulator, charging, estimator |

## 2. Website (`docs/`)

```text
docs/
├── index.html              semantic HTML, English text inline (works without JS, indexable)
├── assets/css/site.css     cascade layers: reset → tokens → base → layout → components → sections → motion
├── assets/js/
│   ├── main.js             entry: boots UI, then lazy-loads motion when idle
│   ├── i18n.js             EN inline, DE loaded on demand, persisted in URL + localStorage
│   ├── locales/en.js, de.js
│   ├── ui/nav.js           progress bar, nav state, current section (IntersectionObserver)
│   ├── ui/reveal.js        entrance animations + counters, no library
│   ├── ui/interactions.js  accordion, hover preview, film button, language-aware links
│   └── motion.js           GSAP ScrollTrigger scenes (pin, scrub, horizontal gallery)
├── assets/img/r/           AVIF / WebP in two widths each, served via <picture> + srcset
└── assets/vendor/          GSAP, stored locally (no CDN dependency)
```

**Performance budget**

| Decision | Effect |
|---|---|
| Text is in the HTML, not rendered by JS | first paint does not wait for any script |
| Animation engine is loaded after `load` + `requestIdleCallback` | it never competes with the first screen |
| No animation engine for `prefers-reduced-motion` or data-saver / 2G | slow connections get a fast static page |
| Only `transform` and `opacity` are animated | scrolling never triggers layout |
| The POWER effect scales a vector overlay with the word cut out, instead of scaling clipped text | GPU-composited, no repaint per frame |
| AVIF → WebP → JPEG via `<picture>`, explicit `width`/`height`, a 1 KB inline placeholder for the hero | small files, zero layout shift |
| Phones get their own portrait crops of the two full-screen photos; the film poster is lazy | about half the image data on the first screen, same sharpness |
| Fonts self-hosted, latin subset, three files, `font-display: swap` | no third-party request, text visible at once |

Lighthouse (mobile, simulated slow 4G, local server with gzip like GitHub Pages): **Performance 99 · Accessibility 100 · Best Practices 100 · SEO 100**, LCP 2.1 s, CLS 0, TBT below 50 ms.

## 3. Film (`tools/video`)

`script.json` → `tts_chunks.py` (one TTS clip per subtitle phrase, so subtitle times are exact) → `render.py` (cairo, 1920×1080, 30 fps, one encoder process per scene) → `music.py` (synthesized 112 bpm track) → mix with side-chain ducking under the voice. The storyboard (`docs/video/storyboard.md`) is generated from the same timing data.

## 4. Quality gates (CI)

| Job | Checks |
|---|---|
| Python 3.10 / 3.11 / 3.12 | ruff, `mypy --strict`, pytest with coverage ≥ 95 % (currently 98 %), CLI smoke test |
| Website | ESLint, html-validate, Playwright on desktop and mobile (no console errors, every image asset exists, language switch, accordion, reduced-motion path) |

Decision records: [docs/adr](adr/).
