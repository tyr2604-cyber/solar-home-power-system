<div align="center">

**English** · [Deutsch](README.de.md)

# ☀️ Home Solar Power Station

### Blackout-proof energy for an apartment: solar, grid, a hand-built lithium battery and a Python brain that plans ahead

Created by **[tyr2604-cyber](https://github.com/tyr2604-cyber)**

[![CI](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml/badge.svg)](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-35%20%2B%2014%20browser-2ea44f)
![License](https://img.shields.io/badge/license-MIT-blue)
![Installs](https://img.shields.io/badge/installed-3%20homes-f5b82e)

**[▶ Watch the 3-minute story](https://tyr2604-cyber.github.io/solar-home-power-system/#film)** · **[🌐 Project website](https://tyr2604-cyber.github.io/solar-home-power-system/)** · **[📐 Hardware](docs/en/hardware.md)** · **[🧠 Software](docs/en/software.md)** · **[🛠 Build log](docs/en/build-log.md)**

<img src="docs/assets/img/banner.jpg" alt="Blackouts happen. Nobody notices. Home Solar Power Station, created by tyr2604-cyber: photos of the panels, the battery parts, the copper strip and an installed inverter" width="900">

</div>

### Build photos

| | | |
|---|---|---|
| <img src="docs/assets/img/pack-layout.jpg" width="260" alt="Generation 1 parts laid out: cell modules, insulation boards, nickel plates"><br><sub>Gen 1: cells, insulation, nickel</sub> | <img src="docs/assets/img/modules-welded.jpg" width="260" alt="Fourteen spot-welded battery modules"><br><sub>Gen 1: 14 modules, spot-welded</sub> | <img src="docs/assets/img/copper-strip.jpg" width="260" alt="0.30 mm copper strip under a caliper"><br><sub>0.30 mm copper for the current paths</sub> |
| <img src="docs/assets/img/pouch-cells.jpg" width="260" alt="LG pouch cells in a transport tray"><br><sub>Gen 2: LG pouch cells</sub> | <img src="docs/assets/img/inverter-b.jpg" width="260" alt="Inverter wired into the distribution board"><br><sub>Installed: wired into the board</sub> | <img src="docs/assets/img/inverter-c.jpg" width="260" alt="Installed inverter above its breaker box"><br><sub>Installed: clean wall mount</sub> |

---

## The problem

Scheduled power cuts, several times a day. Sometimes the grid came back for **four hours**, sometimes for only **two**. Fridge, router, lights, laptop: everything died with it.

**Goal:** an outage you don't notice. No flicker, no reboot, no counting hours.

## The result

| | |
|---|---|
| ⚡ **0 noticeable interruption** | the hybrid inverter switches to battery in about 10 ms with a clean sine wave |
| 🔋 **up to 5 days** | of autonomy at normal essential load, with no charging at all |
| 🏠 **3 installations** | my home, my grandmother's apartment, a family friend's home |
| 🔧 **5 inverters** | reworked for custom voltage windows and sold to DIY builders |
| 🧠 **Python EMS** | forecasts runtime, protects a 3-day reserve, plans charging around the outage schedule |

## How it works

```mermaid
flowchart LR
    PV["☀️ Solar PV<br/>~1.8 kWp"] --> INV
    GRID["🔌 Grid<br/>scheduled windows"] --> INV
    INV["⚡ Hybrid inverter<br/>5 kW · pure sine<br/>reworked voltage window"] --> HOME["🏠 Home"]
    INV <--> BAT["🔋 Li-ion battery<br/>14S · ~10 kWh"]
    BMS["🛡️ Smart BMS<br/>upgraded MOSFETs"] --- BAT
    EMS["🧠 Python EMS"] -. reads / controls .-> INV
    EMS -. reads .-> BMS
```

1. **Grid on:** the house runs from the grid, the battery charges, with a strategy chosen from the length of the grid window.
2. **Grid off:** the inverter switches to the battery within milliseconds. The EMS watches consumption and guarantees a 3-day reserve for the essential circuits.
3. **Daytime:** solar covers the load and tops the battery up, so stored energy is left for the night.

## Engineering highlights

<table>
<tr><td width="50%" valign="top">

### 🔧 Inverter rework
Stock smart inverters start reducing power far above the real "empty" point of a Li-ion pack. The voltage sensing and cut-off thresholds were reworked, which moved the battery window down to **42–58.8 V**. Now the **BMS decides the limits**, and full power stays available almost to the end of the charge.

</td><td width="50%" valign="top">

### 🛡️ BMS upgrade
The stock MOSFETs on the BMS boards were desoldered by hand and replaced with stronger parts: about **1.5× continuous current** (≈100 A → ≈150 A) at lower losses and lower temperature.

</td></tr>
<tr><td valign="top">

### 🔋 Two battery generations
**v1:** cylindrical Li-ion cells in holders, insulation boards, nickel bus plates, 14 spot-welded modules (photo above).
**v2:** compact **LG lithium-polymer pouch cells**, the same family of technology as phone batteries. They deliver high current for longer, stay cooler and fit in a much smaller box.

</td><td valign="top">

### 🔥 Assembly without overheating
**Spot welding** for every cell connection, **copper + nickel** on the high-current paths, and connectors and power terminals **soldered in short, controlled heat bursts**. The cell surface never got near a dangerous temperature.

</td></tr>
<tr><td valign="top">

### 🧠 Runtime forecast and 3-day reserve
The EMS smooths the load (EMA, τ ≈ 1 h), forecasts hours and days of runtime, and splits the battery into a **protected 72-hour reserve** and free energy. A kettle can't eat the reserve.

</td><td valign="top">

### 📅 Outage-aware charging
**4 h grid window → BALANCED:** moderate current spread over the window, up to 100 %.
**2 h window → FAST:** maximum current, **fans + liquid cooling at full power**, and a **stop at 80 %** to keep the cells cool.

</td></tr>
</table>

<div align="center">
<img src="docs/assets/img/chart-schedule.png" alt="Simulated state of charge over three days with 4 h and 2 h grid windows" width="860">
<br><sub>Generated by the included simulator: <code>python tools/make_charts.py</code></sub>
</div>

## Quick start (software)

```bash
git clone https://github.com/tyr2604-cyber/solar-home-power-system.git && cd solar-home-power-system
pip install -e ".[dev]"        # or: make install  (also installs the website tooling)

solar-ems status --soc 0.65 --load 180       # runtime forecast
solar-ems plan --soc 0.40 --window 2         # charge plan for a 2 h grid window
solar-ems simulate --days 7 --csv week.csv   # a week of blackouts
solar-ems autonomy                           # days on battery alone
make check                                   # ruff, mypy --strict, pytest, ESLint, Playwright
```

```text
$ solar-ems plan --soc 0.40 --window 2
FAST: 100.0 A -> 80%, cooling MAX
short grid window (2.0 h): fast charge to 80%

$ solar-ems autonomy
No grid, no sun, essential loads: 4.9 days
```

## Repository structure

```text
├── src/solar_ems/            typed energy-management package (mypy --strict, py.typed)
│   ├── models.py             config / state / decision types
│   ├── estimator.py          load smoothing and runtime forecast
│   ├── charging.py           outage-aware charge planner (BALANCED / FAST / thermal limits)
│   ├── discharge.py          discharge governor with the protected 3-day reserve
│   ├── schedule.py           outage schedule model
│   ├── controller.py         EnergyManager: one decision per tick
│   ├── simulator.py          battery + PV + household simulation
│   └── __main__.py           solar-ems CLI
├── tests/                    pytest (35 tests, 98 %+ coverage)
│   └── web/                  Playwright browser tests (desktop + mobile)
├── docs/                     GitHub Pages site + documentation
│   ├── index.html            static, scroll-driven site (no build step)
│   ├── assets/css/site.css   cascade layers, design tokens
│   ├── assets/js/            ES modules: main, i18n, ui/*, motion (lazy GSAP)
│   ├── architecture.md       how the parts fit together, performance budget
│   ├── adr/                  architecture decision records
│   ├── en/  de/              hardware, software, build log, safety
│   └── video/                storyboard (generated from the film's timing data)
├── tools/                    chart generator, share cards, film pipeline (TTS, robot, renderer, music)
├── Makefile                  make check = everything CI runs
└── .github/workflows/ci.yml  Python 3.10–3.14 + website job
```

## Documentation

| | English | Deutsch |
|---|---|---|
| Hardware: inverter, BMS, batteries, cooling | [hardware.md](docs/en/hardware.md) | [hardware.md](docs/de/hardware.md) |
| Software: algorithms and design | [software.md](docs/en/software.md) | [software.md](docs/de/software.md) |
| Build log: every step, in order | [build-log.md](docs/en/build-log.md) | [build-log.md](docs/de/build-log.md) |
| Safety: what can go wrong and how it's prevented | [safety.md](docs/en/safety.md) | [safety.md](docs/de/safety.md) |
| Video storyboard (second by second) | [storyboard.md](docs/video/storyboard.md) | |
| Architecture and performance budget | [architecture.md](docs/architecture.md) | |
| Decision records (why, not just what) | [docs/adr](docs/adr/) | |

## Engineering quality

| | |
|---|---|
| **Python** | `mypy --strict` clean · 35 tests · 98 %+ branch-aware coverage (CI gate 95 %) · ruff |
| **Website** | ESLint · html-validate · 14 Playwright tests on desktop and mobile |
| **Performance** | Lighthouse mobile: 99 performance · 100 accessibility · 100 best practices · 100 SEO · CLS 0 |
| **Process** | CI on every push · pre-commit hooks · `make check` · decision records |

## Skills demonstrated

`Power electronics` · `Li-ion battery design` · `BMS integration` · `SMD rework and soldering` · `Spot welding` · `Thermal management` · `Python` · `Control algorithms` · `Simulation and testing` · `CI/CD` · `Technical documentation (EN/DE)` · `Working with real customers`

## A note on the numbers

The station was built several times and evolved along the way. The values in this repository (14S, ~10 kWh, 5 kW, ~1.8 kWp, ≈150 A) describe the **representative generation-2 configuration**. The charts are produced by the included simulator and are labelled as simulated. The control logic was rewritten as a clean, tested Python package for this repository.

> ⚠️ Lithium batteries and mains voltage can kill. This project is documentation of personal engineering work, not a building guide. See [safety.md](docs/en/safety.md).

## Author

**[tyr2604-cyber](https://github.com/tyr2604-cyber)** designed the station, welded the battery, reworked the inverters and BMS boards by hand and wrote the control software.

<div align="center"><sub>© 2026 <a href="https://github.com/tyr2604-cyber">tyr2604-cyber</a> · <a href="LICENSE">MIT License</a> · Made with a soldering iron, a spot welder and Python</sub></div>
