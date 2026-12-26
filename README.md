# Datawise

Home of the film series **Stats You Can See**, by Sahil Lab.

Learn statistics from zero, with films, real data, and code that runs in your browser.

**Website:** https://sahiljangra12.github.io/stats-you-can-see/

Each lesson has seven steps: watch, understand, build the formula, ask a good question, do real research, do it in code (Python, R or Excel), and check yourself. There are also three short courses: Python, R and Excel for data science.

## Datawise Academy

Nine schools go on where the 29 films end. The pages are in `academy/`, the sources, tests and the nightly job in [`academy-src/`](academy-src/README.md). Nothing in the original course was changed for it, and a test proves that.

## Notes and practice sheets

Every lesson has two pages of notes (formulas, a calculated figure, a worked example) and a practice sheet with 12 mixed questions and answers, on screen and as PDF. Pages and PDF files are in `notes/`, sources in [`notes-src/`](notes-src/README.md).

## How it is built

Plain HTML, CSS and JavaScript, with no server. Python runs through [Pyodide](https://pyodide.org) and R through [webR](https://docs.r-wasm.org/webr/latest/), inside the reader's browser.

| Folder | What is in it |
|---|---|
| `tools/tracks.py` | the Python, R and Excel lessons, and the list of episodes |
| `tools/episode1.py` | the text of Episode 1 |
| `tools/lessons_a.py` to `lessons_d.py` | Episodes 2 to 17 |
| `tools/lesson.py` | turns a lesson into its seven-step page |
| `tools/build.py` | builds every page |
| `tools/workbooks.py` | builds the Excel workbooks (with `lesson_books.py`) |
| `assets/` | styles, scripts, fonts, pictures and films |
| `data/` | the datasets |

To change a lesson, edit its file in `tools/`, then run:

```
pip install pandas openpyxl
python3 tools/build.py
python3 tools/workbooks.py
```

To see it on your computer, run `python3 -m http.server` in this folder and open http://localhost:8000.

Every dataset keeps its own licence. See `data/index.html` for sources and credits.
