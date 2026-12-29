# Contributing

```bash
make install   # Python package (editable) + website tooling
make check     # ruff · mypy --strict · pytest (coverage ≥ 95 %) · ESLint · html-validate · Playwright
make serve     # preview the website on http://localhost:8765
```

- **Python:** every public function is typed; new behaviour comes with a test. Physics or control changes should also get a simulator-level test (see `tests/test_ems.py`).
- **Website:** text lives in `site/locales/`, layout in `site/page.mjs` and `site/styles.css`. Run `npm run build` after a change; CI compares the pages in `docs/` with the source.
- **Planning formulas:** change them in Python first, then in `docs/assets/js/ems.js`, and run `make site`. The parity test shows any difference.
- **Decisions** that change behaviour or architecture get a short record in `docs/adr/`.
- Commits: imperative mood, one logical change per commit.
