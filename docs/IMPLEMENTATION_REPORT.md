# Implementation report, 26 December 2026

Release candidate on the branch `upgrade`. Not merged. The public site has not changed.

## Built

| Part of the brief | What exists now | Where |
|---|---|---|
| Home page | Supporting sentence, three actions, counted facts, own actions for returning learners. Headline, picture and logos unchanged | `redesign/build.py`, `sl/js/home.js` |
| Navigation | Five groups: Learn, Experiment, Research, Academy, My Learning. Coding, resources and every old page are still one press away. Phone bar unchanged, five new entries under "More" | `redesign/shell.py`, `sl/js/app.js` |
| Search | Tolerates typing mistakes, knows synonyms and symbols (σ, χ², "ci"), finds datasets, mistakes, clarifications, paths. `/`, Ctrl+K, Cmd+K | `sl/js/app.js` |
| Learning paths | 13 aims, four levels, a reason for every lesson, removable, nothing locked | `my-learning/paths/` |
| Lesson tools | Focus, text size, film speed, small window, place in the film, transcript with search, notes with time, prerequisites, copy a formula, keys | `sl/js/work.js` |
| Academic clarifications | 71 notes for 29 episodes, as a fourth tab "Deeper" and as a public register | `plus-src/deep.py`, `about/corrections/` |
| Mistakes laboratory | 12 mistakes: predict, experiment, reason, real case, transfer | `mistakes/` |
| Playground | Four new tools: many tests, Simpson's paradox, calibration, regularisation. 23 in total | `sl/js/tools-d.js` |
| Dataset register | 98 files with source, licence, variables, gaps, checksum | `research/datasets/` |
| Reproduction of a paper | Bertrand and Mullainathan (2004), partial, 21 of 21 comparable values equal | `research/reproduce/` |
| Data AI Studio | Datawise Lab with Learn, Practice, Research for all 29 lessons, two-way links, shared file | other repository, branch `datawise-lab` |
| Search engines | Structured data and breadcrumbs | `redesign/shell.py` |
| Editorial plan | 145 drafts, none posted | `docs/editorial/pieces.csv` |

## Not built, or only in part

- **No new Academy lessons.** 3 of 90 are ready, as before. Writing them carefully needs far more time than one release.
- **No new datasets.** The register documents the existing 98 files.
- **Side columns in the lesson.** Notes, prerequisites and clarifications are in tabs and a menu instead of permanent columns, so that the lesson stays the main thing.
- **Comparing two saved experiments, swipe gestures and saving a lesson for offline use** are not there.
- **SQL exercises** are in the Studio (code for each suitable lesson), not in Datawise.
- **The Research Lab with its eleven steps** was kept as it is. Free variables and method advice are in the Studio.
- **Safari and Firefox** were not tested. Only Chromium was available.
- **No outside expert has reviewed the texts.**

## Costs

0 dollars. No new service, account, key, database or subscription.
