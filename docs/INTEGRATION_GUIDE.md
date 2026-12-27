# Datawise and Data AI Studio

## Idea

Datawise teaches. Data AI Studio analyses. Both work without the other. The link between them carries only public things.

```
Datawise lesson  ->  preview for the learner  ->  https://studio.sahillab.com/#/datawise/16/practice
Data AI Studio   ->  consent, then the public CSV of Datawise, compared with its SHA-256  ->  calculation in the browser
Result           ->  file "datawise-result-16.json", opened by the learner in Datawise
```

## Address

`#/datawise` is the list, `#/datawise/<1-29>/<learn|practice|research>` one lesson. Anything else is refused or opens the list. There is no free text, no file address and no private information in the link.

## The shared file

`integration/datawise-v1.json` in Datawise, with an identical copy in the Studio at `docs/data/datawise-v1.json`.

| Field | Meaning |
|---|---|
| `spec`, `version` | `datawise-integration`, semantic version. The Studio accepts `1.x` and refuses others |
| `episodes[].id, n, title, concept, prerequisites, lesson, notes, tool` | the lesson |
| `episodes[].dataset` | id, path, source, licence, unit, population, `observed` or `simulated`, variables with meaning and unit, rows, gaps, SHA-256 |
| `episodes[].question, predict` | question and prediction |
| `episodes[].method, roles, formulas` | method, reason, conditions, limits, which variable does what |
| `episodes[].expected` | results of a real Python run, with the tolerance for random methods |
| `episodes[].code, output, verified` | code in Python, R, Excel, SQL, SPSS, Stata, real output, and the programs in which it was run |

Results travel back as `{"spec":"datawise-result","version":"1.x","episode":n,"title","question","results":[{"label","value"}],"notes"}`. Datawise checks the shape, cuts long texts and saves them as a note. Projects of the Studio are saved as `datawise-project`.

## Changing something

1. Edit `plus-src/recipes.py`.
2. `python3 plus-src/verify.py --r <folder with the npm package webr>/node_modules`. It must report 0 differences.
3. Build the site.
4. Copy `integration/datawise-v1.json` to the Studio (`docs/data/`) and run `node tools/data-ai-studio/check_datawise.mjs ../stats-you-can-see`.
5. Release Datawise first, then the Studio. A CSV must never be changed without step 2, because the checksum would no longer fit and the Studio would refuse it.

## If one side is missing

- Studio not reachable: the preview offers "Download the project", a zip with data, code for all programs, README and the expected results.
- Datawise not reachable: the Studio still shows question and method, says that the site cannot be reached and accepts the same CSV from the device.

## Storage

The two sites have their own addresses: `learn.sahillab.com` and `studio.sahillab.com`. The Studio reads the address of Datawise from `origin` and `base` in the shared file, so both copies must carry the new one: a browser refuses data that are first sent on from the old address. Neither reads the browser storage of the other.
