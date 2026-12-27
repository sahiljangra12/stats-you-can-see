# Datawise Academy: how it works

The Academy lives in `academy/`. It is added to the original Datawise and changes nothing in it except the menu, one section on the front page and the search index.

| Path | What it is |
|---|---|
| `academy/` | The pages. Generated, do not edit by hand, except `academy/assets/` (styles and scripts) |
| `academy-src/content/` | All texts: `curriculum.py` (9 schools, 90 episodes, 15 pathways), `lessons.py`, `concepts.py`, `books.py`, `papers.py`, `datasets.py`, `quiz.py`, `labs.py`, `code/` |
| `academy-src/build.py`, `pages.py` | Build the pages. Output of code comes from a real run and is stored in `data/outputs.json` |
| `academy-src/preserve.py` | Proves that all 579 original files are still there and unchanged |
| `academy-src/validate.py` | Structure, links, every worked number, honest counts, security of the workflows |
| `academy-src/tests/` | `maths.py` (experiments against NumPy and statsmodels), `site.py` (browser) |
| `academy-src/automation/` | The nightly job, book check, limits |
| `academy-src/docs/` | Guide for the owner, quality rules, roadmap |

```
pip install -r academy-src/requirements.txt
python3 redesign/build.py && git checkout learn/excel     # only after a change to the shared frame
python3 academy-src/build.py     # after a change to the shared frame run it twice: the first run changes the search index, and with it the version number
python3 academy-src/preserve.py && python3 academy-src/validate.py && python3 academy-src/tests/maths.py
# serve the parent folder on port 8123, then
AXE=path/to/axe.min.js python3 academy-src/tests/site.py
```

## Adding a lesson
1. Write it in `lessons.py` with three levels, a film plan and at least two papers. Put its code in `content/code/`, its four questions in `quiz.py`.
2. Add its id to `WRITTEN` in `curriculum.py`, its code to `CODE` in `build.py` and, if it has one, its experiment to `SIM` and `academy/assets/sim.js`. New data files also belong in `FILES` of `academy/assets/run.js`.
3. Add every number in the text to `F` or `T` in `validate.py`.
4. If the lesson gets a film, see `films/README.md`. Without one the page says that there is none.
5. Build, run all checks, look at it on a phone. Then ask a second person to read it.
