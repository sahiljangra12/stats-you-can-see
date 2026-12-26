# Notes and practice sheets

For all 29 episodes and the three finished Academy lessons.

| Path | What it is |
|---|---|
| `part1.py`, `part2.py`, `part3.py` | All texts, formulas and questions. `chk` recalculates the numbers of each lesson |
| `figs.py` | One calculated figure for each lesson |
| `make.py` | Checks the numbers, draws the figures (`fig/`), sets the PDF files with LaTeX |
| `web.py` | The pages in `notes/`. Called by `redesign/build.py` |
| `../sl/js/notes.js`, `../sl/css/notes.css` | Switch “Lesson, Notes, Practice” inside the lessons, and the practice sheet on screen |
| `tests/notes.py` | Browser test |

```
python3 notes-src/make.py            # all, or: make.py 11 eigen
python3 redesign/build.py && git checkout learn/excel && python3 academy-src/build.py
python3 notes-src/tests/notes.py path/to/axe.min.js     # serve the parent folder on port 8123 first
```

- The lessons themselves are unchanged. The script adds the switch when the page opens and hides the lesson while the notes are open.
- Answers are saved only in the browser, under `sl:nt:<lesson>`.
- Answer options are mixed by a fixed rule, the same on screen and in the PDF.
- The texts, questions and answers are new and have been checked by calculation and by reading, not by a second person.
- Typeface: Latin Modern, GUST Font License (`sl/fonts/lm-LICENSE.txt`).
