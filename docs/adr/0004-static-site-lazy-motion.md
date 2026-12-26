# 4. Static site with lazily loaded motion, no framework, no build step

**Status:** accepted

## Context
The site must load fast on poor connections, be reviewable as plain files, and still feel like a premium scroll-driven product page.

## Decision
- Plain HTML/CSS/ES modules served by GitHub Pages; English text inline.
- GSAP + ScrollTrigger only for pinned and scrubbed scenes, loaded after `load` when the browser is idle, and skipped for reduced motion and data-saver.
- Simple entrance animations use IntersectionObserver + CSS.

## Consequences
- The first screen depends on HTML, one stylesheet, two fonts and one image.
- Tooling (ESLint, html-validate, Playwright) lives in `package.json` for development and CI only.
