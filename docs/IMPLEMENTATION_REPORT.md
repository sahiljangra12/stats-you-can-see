# Implementation report, 26 December 2026

Published in two steps on 26 December 2026: pull request 5 (branch `upgrade`) and the branch `leftovers`.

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
| Dataset register | 99 files with source, licence, variables, gaps, checksum | `research/datasets/` |
| Reproduction of a paper | Bertrand and Mullainathan (2004), partial, 21 of 21 comparable values equal | `research/reproduce/` |
| Data AI Studio | Datawise Lab with Learn, Practice, Research for all 29 lessons, two-way links, shared file | other repository |
| Academy, second round | Six lessons (s11, c3, d7, e2, p2, t3), each with three levels, experiment, notes, practice, questions, notebook | `academy-src/content/lessons2.py`, `academy/assets/sims-b.js`, `notes-src/part4.py` |
| Academy films | Nine films of 2 to 3 minutes, 1920 by 1080, with captions, transcript and sources. Pictures drawn by our own programs (Blender, Cairo), computer voice (Kokoro), music from recorded instruments (VSCO 2 Community Edition, CC0) | `academy-src/films/`, `assets/video/academy-*.mp4` |
| Academy, third round | Nine lessons (m7, s10, r10, c6, d5, a4, e7, p1, t4) with experiments, notes, practice, questions, notebooks and films | `academy-src/content/lessons3.py`, `academy/assets/sims-c.js`, `notes-src/part5.py`, `academy-src/films/films2.py` |
| Offline | A lesson is saved on request, without film and without Python. The tools show the space used and remove it again | `sl/js/offline.js`, `sw.js` |
| Swipe | One finger, left or right, to the next step. Can be turned off. Never on charts, tables, sliders or from the edge | `sl/js/work.js` |
| Comparing experiments | Two saved experiments side by side, with differences | `sl/js/notebook.js` |
| Search engines | Structured data and breadcrumbs | `redesign/shell.py` |
| Editorial plan | 145 drafts, none posted | `docs/editorial/pieces.csv` |

## Not built, or only in part

- **71 of 90 Academy lessons** are still planned and are shown as planned. Of the 19 finished lessons, 18 have a film, notes and a practice sheet. The lesson on regression has neither yet.
- **Space.** The site has about 0.9 GB with all films. GitHub Pages asks for less than 1 GB. Films for further lessons need another free place or smaller files.
- **Side columns in the lesson.** Notes, prerequisites and clarifications are in tabs and a menu instead of permanent columns, so that the lesson stays the main thing.
- **Running code offline** is not possible: Python and R are loaded from the internet when they are used.
- **SQL exercises** are in the Studio (code for each suitable lesson), not in Datawise.
- **The Research Lab with its eleven steps** was kept as it is. Free variables and method advice are in the Studio.
- **Safari itself and real phones** were not tested. The engines of Safari (WebKit) and Firefox are tested on GitHub with every change.
- **SPSS and Stata** were not available. See `TEST_RESULTS.md` for what PSPP could check.
- **No outside expert has reviewed the texts.**

## Costs

0 dollars. No new service, account, key, database or subscription.
