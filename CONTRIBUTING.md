# Contributing

```bash
make install   # Python package (editable) + website tooling
make check     # ruff · mypy --strict · pytest (coverage ≥ 95 %) · ESLint · html-validate · Playwright
make serve     # preview the website on http://localhost:8765
```

- **Python:** every public function is typed; new behaviour comes with a test. Physics or control changes should also get a simulator-level test (see `tests/test_ems.py`).
- **Website:** no build step. Content changes go into `docs/assets/js/locales/en.js` and `de.js` (and the English text in `index.html`). Animate only `transform` and `opacity`.
- **Decisions** that change behaviour or architecture get a short record in `docs/adr/`.
- Commits: imperative mood, one logical change per commit.
