# Test results, 26 December 2026

## Datawise

| Test | Result |
|---|---|
| Protection of the original | 549 identical, 30 on purpose, 0 problems |
| Films, data, lesson texts | 341 of 341, 33 of 33 |
| Content, links, automation, films of the Academy (files, checksums, length, captions) | 8580 of 8580 |
| Statistics engine against SciPy | 87 of 87 calculations correct |
| Calculations of the Academy | 1440 of 1440 calculations correct |
| Numbers in clarifications, mistakes, reproduction | 54 checked, 0 wrong |
| 36 DOIs at Crossref | title and year agree |
| 20 DOIs of the six new Academy lessons at Crossref | title and year agree |
| 29 analyses in Python, R, SQL, spreadsheet | 0 differences |
| New pages and lesson tools in the browser | 400 of 400 |
| Notes and practice | 2015 of 2015 |
| Offline lessons, swiping, comparing experiments | 84 of 84. The connection was really cut |
| Main ways through the site in the engine of Firefox | all passed, on GitHub |
| The same in WebKit, the engine of Safari | all passed, on GitHub. The play button and the transcript of the Academy films were checked there, not the playing itself |
| SPSS syntax in PSPP 2.0.0 | 16 of 29 files run without an error and show expected numbers. 13 use commands that PSPP does not have |
| Playground, 23 tools | 435 of 435 |
| Academy in the browser | 2262 of 2262. All nine films were really played, moved with the transcript, and the place was kept |
| Old pages, links, widths, axe | 27757 of 27757 checks passed |
| Research Lab | 192 of 192 checks passed on 10 datasets |
| Coding | 56 of 56 checks passed |
| Advanced lessons | 1746 of 1746 checks passed |
| All lessons, widths and axe | 3402 of 3402 checks passed |
| Checks on GitHub, pull requests 5 and 6 | passed |

## The nine Academy lessons of 27 December 2026

| Test | Result |
|---|---|
| Content, links, films (files, checksums, length, captions) | 11980 of 11980 |
| Calculations of all experiments against NumPy, SciPy, scikit-learn and the open files | 1616 of 1616 |
| Protection of the original | 549 identical, 30 on purpose, 0 problems; films, data and lesson texts 341 of 341, 33 of 33 |
| Academy in the browser: ways through it, all 18 films really played | 870 of 870 |
| Accessibility, light and dark, 90 pages | 180 of 180 |
| 90 pages in 12 widths | 2161 of 2161 |
| All pieces of code in the lessons and the code of the concept pages in the browser | 142 of 142 |
| Notes and practice sheets | 2465 of 2465 |
| 21 papers | compared with publisher pages, Crossref records or arXiv |

Found and repaired: the page for today would have shown only 6 of 30 concepts, because 30 can be divided by the step of 5. Two pieces of code gave other numbers when they were run in another order.

Not done: nobody outside the lab has read the texts, and nobody has listened to the voice and the music from beginning to end.

## Data AI Studio

| Test | Result |
|---|---|
| Datawise Lab against Python | 950 of 950 |
| Datawise Lab in the browser, all 29 lessons from link to result and back | 80 of 80 against the files, and all 29 on the two public sites |
| Existing suite on GitHub | green since pull request 6 there. It had been red since 24 December, because the package scikit-learn was not installed |
| The checks that need it, run here | 63 of 63 and 78 of 78 |

## Faults that the tests found and that were repaired

1. A press on "Tools" could switch the lesson to an unknown view.
2. The Excel course kept the old menu.
3. An error on the dataset page when it was opened without a dataset.
4. The page of the learning paths jumped while loading.
5. Wide formulas on phones could not be reached with the keyboard.
6. A long button stuck out on phones in the Studio.
7. Focus mode could end by itself in some browsers.
8. SPSS syntax of episodes 12 and 27 and Stata syntax of episode 27 could not have worked.
9. Learners who came from a lesson to the Studio for the first time met a question for their name in front of the lesson.
10. A very early press on "Save note" reloaded the page instead of saving.
11. A worked example was cut off on the smallest phones.

## Not tested

The films of the Academy were checked by pictures from every scene, by measured loudness (about −15 LUFS) and by file. No person has listened to the computer voice and the music from beginning to end yet.

Safari itself, real phones and tablets, screen readers, slow networks, SPSS itself, Stata, Microsoft Excel itself. No outside expert has reviewed the texts.
