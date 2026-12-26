# Maintenance

## Build

```
python3 redesign/build.py
git checkout -q -- "learn/excel/*.xlsx"   # the workbook gets a new date inside, its content is the same
python3 academy-src/build.py
python3 academy-src/build.py     # twice: the version number depends on the search list
```

| Folder | Holds |
|---|---|
| `redesign/` | frame, home, curriculum, playground, research, coding, resources |
| `notes-src/` | notes and practice sheets |
| `academy-src/` | Academy, automation, protection |
| `plus-src/` | clarifications, mistakes, paths, recipes, register, reproduction, editorial plan |

Pages are results. Change the sources, never the pages.

## Where to change what

| I want to | File |
|---|---|
| add a correction | `plus-src/deep.py`: lesson, kind, title, what the lesson says, text, formula, sources. Then `plus-src/tests/check_numbers.py --doi` |
| add a mistake | `plus-src/mistakes.py` (words) and `SIM` in `sl/js/mistakes.js` (calculation) |
| change a path | `plus-src/paths.py` |
| add a tool | `redesign/content/playground.py` and `sl/js/tools-d.js`, plus a winning setting in `redesign/tests/tools.py` |
| change an analysis for the Studio | see INTEGRATION_GUIDE.md |

## Tests

```
python3 academy-src/preserve.py            # the original is untouched
python3 redesign/protect.py                # films, data, lesson texts
python3 academy-src/validate.py
node    redesign/tests/stats.test.mjs
python3 academy-src/tests/maths.py
python3 plus-src/verify.py                 # Python, SQL, spreadsheet, and R with --r
python3 plus-src/tests/check_numbers.py --doi
AXE=... python3 plus-src/tests/site.py     # new pages in a browser, needs a server that supports byte ranges
AXE=... python3 redesign/tests/{site,tools,research,coding,advanced,lessons}.py
AXE=... python3 academy-src/tests/site.py
python3 notes-src/tests/notes.py $AXE
```

## Rhythm

- Weekly: read new issues, answer reported mistakes.
- Monthly: the automatic audit tests addresses and the whole site.
- Yearly: check licences and the software versions in the shared file.

An episode is never edited. If something in it is wrong, it gets an entry in the register.
