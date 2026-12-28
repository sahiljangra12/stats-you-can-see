# Datawise: the platform around the 29 episodes

Live since 25 December 2026. The design before it is commit `0760586`.

## Reels (28 Dec 2026)
`content/reels.py` has the texts, questions and answers and writes `reels/`. `sl/js/reels.js` and `sl/css/reels.css` are the feed. `reels-text/` has the spoken words, `reels/img/` the covers. The films are in the repository `datawise-reels`. Test with the real films: `redesign/tests/reels.py`; it also recalculates the numbers in the answers.

## What is where

| Path | What it is |
|---|---|
| `index.html`, `curriculum/`, `playground/`, `research/`, `coding/`, `resources/`, `my-learning/`, `about/`, `data-ai-studio/`, `404.html` | 103 pages around the course. **Generated, do not edit by hand.** |
| `sl/` | Everything the new pages load: `css/sl.css`, `js/`, `json/`, `fonts/`, `downloads/`, icons |
| `redesign/build.py`, `shell.py`, `illus.py`, `tex.mjs`, `content/` | The generator and all texts |
| `redesign/lessons.py` | Gives the 29 episodes, 3 courses and the data page the same frame and look. Their content is copied letter by letter from commit `0760586` |
| `redesign/content/words.py` | 135 words and 76 signs, with the rules that find them in the lessons |
| `redesign/protect.py`, `protected.json` | Proof that films, data and lesson content did not change |
| `redesign/tests/` | Automatic tests |
| `episodes/`, `learn/`, `data/index.html` | Generated frame, unchanged content |
| `assets/`, data files | **Protected.** Only four lines of `assets/js/site.js` changed (menu, scrolling, step labels) |

## Architecture

- Static files on GitHub Pages, at the root of `learn.sahillab.com`. The former address `sahiljangra12.github.io/stats-you-can-see/` leads there by itself. No server, account, key, tracker or paid service.
- All links are relative (only `404.html` uses full paths). All CSS is inside `body.sl {}`: `sl.css` for everything, `lesson.css` for lessons, `ide.css` for code. `words.js` explains words in the lessons, `ide.js` dresses their code boxes and sheets.
- JavaScript modules: `app.js` (theme, search, shortcuts, profile), `store.js` (saving), `stats.js` (calculations), `viz.js` (drawing), then one file for each area.
- Saving: `localStorage` under `sl:*`. Episode progress (`sycs:*`) is only read. Two actions of the learner write or delete it: restoring a backup and deleting everything.
- The coding playground has its own Python session (`sl/js/py.js`, Pyodide) and webR from r-wasm.org. Both remember their variables between console lines. The lessons use the older worker unchanged.
- `sw.js` keeps opened new pages for offline use. It ignores episodes, courses, data and `assets/`.
- Formulas are turned into HTML when the pages are built. Worked examples in the reference library are recalculated by code at every build, which stops if a number is wrong.

## Build and check

```
python3 redesign/build.py                  # needs numpy, scipy, pandas, node
python3 redesign/protect.py                # content of the lessons unchanged?
node redesign/tests/stats.test.mjs         # calculations against SciPy, statsmodels, scikit-learn
# serve the parent folder on port 8123 first, then (Playwright and Chrome):
python3 redesign/tests/tools.py            # all 19 tools
python3 redesign/tests/research.py         # all 10 datasets
python3 redesign/tests/lessons.py          # all episodes and courses: steps, words, sheets, quizzes, widths
python3 redesign/tests/coding.py           # all exercises with real Python and R
python3 redesign/tests/site.py             # links, saving, widths, accessibility
python3 redesign/tests/browsers.py webkit  # and: firefox
python3 redesign/preview.py /some/folder   # private preview copy
```

## Results, 25 December 2026

| Check | Result |
|---|---|
| Films, pictures, data and lesson scripts unchanged | 341 of 341 |
| Text inside the 33 lesson, course and data pages identical | 33 of 33 |
| Lessons: every step, about 970 word cards, 254 signs, all practice sheets and quizzes, saved progress | 1,029 of 1,029 |
| Lessons at ten widths, 320 to 2560 px | 2,070 of 2,070 |
| Calculations against SciPy, statsmodels and scikit-learn | 87 of 87 |
| Playground: controls at their limits, reset, export, challenge can be solved, known numbers | 349 of 349 |
| Research: every pair of variables against SciPy and statsmodels, and a full study for each dataset | 192 of 192 |
| Coding: 8 exercises in every mode with real Python and R, solutions, errors, console, variables, tables, stop button | 56 of 56 |
| Links and files, saving, search, filters, backup, every path of the test chooser, accessibility rules in light and dark | 9,557 of 9,557 |
| Layout at 12 widths from 320 to 2560 px, 60 pages each | 720 of 720 |
| WebKitGTK 2.52 and Firefox 162: 105 pages, all tools, saving | no failure |
| Lighthouse 7 page types, phone and computer, on a local server | 100 in performance, accessibility, best practices, SEO |

## Limits

- Real iPhones, iPads and Safari on a Mac were not available. WebKitGTK is the same engine family, not the same browser.
- Lighthouse on a local server is faster than the internet. Values on the live site can be lower.
- The accessibility check is automatic. Nobody has tested with a screen reader yet.
- Stata was not available, so the do-files are untested. The page says so. The SPSS files ran in GNU PSPP.
- Everything is saved in one browser only. A backup file moves it to another device.
- Data AI Studio opens in its own tab. Data is not handed over automatically.

Going back to the old design: `git checkout 0760586 -- .` and commit.

## Advanced courses (26 Dec 2026)
- `learn/python/advanced/` (22 lessons), `learn/r/advanced/` (21), `learn/excel/advanced/` (18 and a workbook). Content in `content/adv_python.py`, `adv_r.py`, `adv_excel.py`; pages in `content/advanced.py`; workbook in `workbook.py`. Level 1 (the first 12 lessons) is unchanged.
- `sl/js/formula-plus.js` adds LINEST, T.TEST, CHISQ.TEST, F.DIST.RT and text functions to the practice sheet. All 278 formula cells were compared with LibreOffice: no difference.
- `sl/js/track.js` shows the two levels and the progress. `sl/logo/`: official logos from Devicon. Excel, SPSS and Stata have our own signs, because their logos may not be used freely.
- SPSS: `sl/downloads/multiple-analysis.sps` was run in GNU PSPP and agrees with Python. The Stata file was not run in Stata.
- Test: `python3 redesign/tests/advanced.py [python|r|excel|look]`.

## New look (26 Dec 2026)
- One typeface, Inter (`sl/fonts/inter-latin-opsz-normal.woff2`, SIL Open Font License), true black in the dark look, glass bars, floating bar on phones, capsule bar on tablets, sheets that can be pulled down. The styles are the last blocks of `sl/css/sl.css`.
- `sl/js/universe.js` draws the first screen of the front page and of the Academy with WebGL. The numbers beside each shape are counted from the points or calculated. Without WebGL a flat drawing appears, with reduced motion nothing moves, and a button stops the show.
- Lessons, films, data, addresses and saved progress did not change: `python3 redesign/protect.py` and `python3 academy-src/preserve.py`.
- Logo (26 Dec 2026): a D drawn as a bell curve. `redesign/logo.py` writes the still and the moving version, the icons and the share picture. The light on the Sahil Lab star is in `sl.css`; that logo file is not changed. Both stand still when the device asks for less movement.
- Pictures of the "Everything" sheet (26 Dec 2026): `sl/js/apps.js`, one drawing for each page, loaded when the sheet is opened. Python and Data AI Studio are their original logos, About is the Datawise sign.
- What can be pressed (27 Dec 2026): the last part of `sl/css/sl.css`. A round arrow opens a page, an arrow into a tray saves a file, an arrow down opens in place, blue words are links. New lists of links get it from their class (`clist`, `tlist`, `schools`, `fl`, `lst`, `rlist`, `tc`).
- Liquid glass (27 Dec 2026): the last part of `sl/css/sl.css`. One clear material for what floats or can be pressed: bars, menus, sheets, switches, round arrows, buttons on pictures. What is read stays solid. `bar()` at the end of `sl/js/app.js` turns the floating bar on phones dark over dark parts of a page. It becomes solid when the device asks for less transparency or more contrast.
- Sliding glass (27 Dec 2026): `glide()` at the end of `sl/js/app.js`. One drop lies under the chosen part of the floating bar, the row of the Academy and every switch (`.seg`). It slides on springs, can be pushed with a finger, and chooses where it is let go. More than 90 pixels away from the bar, letting go changes nothing. With reduced motion it jumps. Without the script the chosen part keeps its own plate.
- App and profile (27 Dec 2026): a slim strip on the first page of Datawise and of the Academy offers "Download app" and "Set up profile". Closed means closed for 30 days (`sl:wel`). Both are also in "Everything" and in the profile menu. `getApp()` in `sl/js/app.js` installs the site where the browser offers it, and otherwise shows the steps for that device, also from inside Instagram.
