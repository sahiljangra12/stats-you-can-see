# Stats You Can See: the new platform around the 29 episodes

Work in progress for review on branch `redesign`. The live site (branch `main`) is unchanged until it is merged.

## What is where

| Path | What it is |
|---|---|
| `index.html`, `curriculum/`, `playground/`, `research/`, `coding/`, `resources/`, `my-learning/`, `about/`, `data-ai-studio/`, `404.html` | 102 new pages. **Generated, do not edit by hand.** |
| `sl/` | Everything the new pages load: `css/sl.css`, `js/`, `json/`, `fonts/`, `downloads/`, icons |
| `redesign/build.py`, `shell.py`, `illus.py`, `tex.mjs`, `content/` | The generator and all texts |
| `redesign/protect.py`, `protected.json` | Checksums of the 375 protected files |
| `redesign/tests/` | Automatic tests |
| `episodes/`, `learn/`, `data/`, `assets/` | **Protected. Not touched.** |

## Architecture

- Static files on GitHub Pages under `/stats-you-can-see/`. No server, account, key, tracker or paid service.
- All links are relative (only `404.html` uses full paths). All new CSS is inside `body.sl {}`, and all new files live in `sl/`, so nothing can reach an episode.
- JavaScript modules: `app.js` (theme, search, shortcuts, profile), `store.js` (saving), `stats.js` (calculations), `viz.js` (drawing), then one file for each area.
- Saving: `localStorage` under `sl:*`. Episode progress (`sycs:*`) is only read. Two actions of the learner write or delete it: restoring a backup and deleting everything.
- The coding playground uses the existing Python worker unchanged (Pyodide) and webR from r-wasm.org.
- `sw.js` keeps opened new pages for offline use. It ignores episodes, courses, data and `assets/`.
- Formulas are turned into HTML when the pages are built. Worked examples in the reference library are recalculated by code at every build, which stops if a number is wrong.

## Build and check

```
python3 redesign/build.py                  # needs numpy, scipy, pandas, node
python3 redesign/protect.py check          # 375 protected files unchanged?
node redesign/tests/stats.test.mjs         # calculations against SciPy, statsmodels, scikit-learn
# serve the parent folder on port 8123 first, then (Playwright and Chrome):
python3 redesign/tests/tools.py            # all 19 tools
python3 redesign/tests/research.py         # all 10 datasets
python3 redesign/tests/coding.py           # all exercises with real Python and R
python3 redesign/tests/site.py             # links, saving, widths, accessibility
python3 redesign/tests/browsers.py webkit  # and: firefox
python3 redesign/preview.py /some/folder   # private preview copy
```

## Results, 25 December 2026

| Check | Result |
|---|---|
| Protected files unchanged (29 episode pages included) | 375 of 375 |
| Calculations against SciPy, statsmodels and scikit-learn | 87 of 87 |
| Playground: controls at their limits, reset, export, challenge can be solved, known numbers | 349 of 349 |
| Research: every pair of variables against SciPy and statsmodels, and a full study for each dataset | 192 of 192 |
| Coding: 8 exercises in every mode with real Python and R, solutions, errors, stop button | 41 of 41 |
| Links and files (7,000 checks), saving, search, filters, backup, every path of the test chooser, accessibility rules in light and dark | 8,272 of 8,272 |
| Layout at 12 widths from 320 to 2560 px, 60 pages each | 720 of 720 |
| WebKitGTK 2.52 and Firefox 162: 105 pages, all tools, saving | no failure |
| Lighthouse 7 page types, phone and computer, on a local server | 100 in performance, accessibility, best practices, SEO |

## Limits

- Real iPhones, iPads and Safari on a Mac were not available. WebKitGTK is the same engine family, not the same browser.
- Lighthouse on a local server is faster than the internet. Values on the live site can be lower.
- The accessibility check is automatic. Nobody has tested with a screen reader yet.
- Stata was not available, so the do-files are untested. The page says so. The SPSS files ran in GNU PSPP.
- Everything is saved in one browser only. A backup file moves it to another device.
- The episodes keep their old look and menu, because they may not be changed. Their links to the old front page lead to the right place.
- Data AI Studio opens in its own tab. Data is not handed over automatically.

## Files changed

Changed: `index.html`, `404.html`. New: everything else named above, `sitemap.xml`, `manifest.webmanifest`, `sw.js`. Deleted: nothing.

Going live: merge `redesign` into `main`. Going back: revert that merge.
