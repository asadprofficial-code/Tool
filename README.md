# CalcoloFacile – calcolatori online (Italia)

Static site (HTML/CSS/vanilla JS) with 16 Italian calculators. No build step needed on the host.

- `site/` – the website: upload its **contents** to `public_html` (cPanel)
- `src/` – page content (`pages.py`) and generator (`build.py`) → `python3 src/build.py`
- `tests/` – `node tests/core.test.js` (formulas) · `python3 tests/qa.py` (browser QA)
- Setup and launch steps: see **START-HERE.md**
