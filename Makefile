.PHONY: install check test lint typecheck web charts cards site serve

install:            ## Python package + dev tools, and the website tooling
	pip install -e ".[dev]"
	npm ci

check: lint typecheck test web   ## everything CI runs

lint:
	ruff check src tests tools

typecheck:
	mypy --strict src

test:
	pytest -q --cov=solar_ems --cov-fail-under=95

web:                ## ESLint + html-validate + Playwright (desktop & mobile)
	npm run check

charts:             ## regenerate the simulation charts used in the docs
	python tools/make_charts.py

site:               ## rebuild docs/index.html and docs/de/index.html from site/
	python tools/site_golden.py
	npm run build

cards:              ## regenerate the README badges, the banner and the link-preview image
	python tools/make_badges.py
	npm run cards

serve:              ## preview the website on http://localhost:8765
	npm run serve
