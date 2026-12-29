# 4. Static pages from one small build script, motion without a library

**Status:** accepted (replaces the first version, which used GSAP and translated the page in the browser)

## Context
The site must open at once on a poor connection, work on every phone, exist in two languages and still show how the station works. The first version loaded an animation library and switched the language with JavaScript, so the German text was invisible to search engines and link previews.

## Decision
- `site/build.mjs` (Node, no dependencies) writes one HTML file per language. CSS is inlined. The generated files are committed, because GitHub Pages serves them as they are, and CI checks that they match the source.
- Motion uses the platform: CSS scroll-driven animations and the View Transitions API. Browsers without them show the finished state.
- The opening battery is a sequence of 48 rendered frames on a canvas, loaded coarse to fine.
- The planner runs the station's formulas in the browser and is tested against the Python package.

## Consequences
- The first screen needs the HTML, one font and one picture.
- `/de/` has its own address, title and preview.
- After a change in `site/`, `npm run build` must run. CI fails if it was forgotten.
