# Changelog

## 2.2.0
- New website: a living room where you cut the grid yourself, the battery opening while you scroll, a planner that runs the station's formulas in the browser, separate pages for English and German
- 3D scenes of the station, scripted in Blender from the build photos and labelled as renders
- New picture for the film in the style of the website; narration and subtitles unchanged; a smaller AV1 file for slow connections
- No animation library any more: CSS scroll-driven animations and View Transitions
- New checks: planner results equal to Python, pages equal to their source, no text outside the screen from 320 px up
- README rewritten around the goal, the decisions and how to use the project

## 2.1.1
- Creator credited everywhere it matters: website, README, license, package metadata and the film (title and end card)
- README badges are local SVG files, so they load without a third-party service
- Link previews: absolute share image, canonical URL and structured data
- Website: creator section with the skills list; layout fits small laptops; phone header, footer and end card fixed; German labels in the diagrams
- CI on Python 3.10–3.14 with current GitHub Actions (Node 24)
- Faster first screen: portrait photo crops for phones, lazy film poster (Lighthouse mobile 93 → 99, accessibility 96 → 100)

## 2.1.0
- Charge strategy decided by the full grid-window length (fixes a switch to FAST mode at the end of long windows)
- Discharge governor redesigned around a protected 72 h reserve with a smooth ramp
- Simulator, charts, CLI, CI, bilingual documentation, website and video

## 2.0.0 — battery generation 2
- LG lithium-polymer pouch cells, smaller enclosure, liquid cooling for fast charging

## 1.0.0 — first installation
- 14S cylindrical-cell pack, reworked inverter, upgraded BMS, first Python control script
