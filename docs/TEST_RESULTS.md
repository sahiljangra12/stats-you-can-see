# Test results, 26 December 2026

## Datawise

| Test | Result |
|---|---|
| Protection of the original | 554 identical, 25 on purpose, 0 problems |
| Films, data, lesson texts | 341 of 341, 33 of 33 |
| Content, links, automation | 6235 of 6235 |
| Statistics engine against SciPy | 87 of 87 calculations correct |
| Calculations of the Academy | 1088 of 1088 calculations correct |
| Numbers in clarifications, mistakes, reproduction | 54 checked, 0 wrong |
| 36 DOIs at Crossref | title and year agree |
| 29 analyses in Python, R, SQL, spreadsheet | 0 differences |
| New pages and lesson tools in the browser | 400 of 400 |
| Notes and practice | 1755 of 1755 |
| Playground, 23 tools | 435 of 435 |
| Academy in the browser | 1531 of 1531 browser checks passed |
| Old pages, links, widths, axe | 24593 of 24593 checks passed |
| Research Lab | 192 of 192 checks passed on 10 datasets |
| Coding | 56 of 56 checks passed |
| Advanced lessons | 1746 of 1746 checks passed |
| All lessons, widths and axe | 3402 of 3402 checks passed |
| Checks on GitHub, pull request 5 | passed |

## Data AI Studio

| Test | Result |
|---|---|
| Datawise Lab against Python | 950 of 950 |
| Datawise Lab in the browser, all 29 lessons from link to result and back | 94 of 94 |
| Existing suite on GitHub | every check that passed on `main` passes. The run is still red, for the same reason as on `main` since 24 December: the package scikit-learn is not installed there |
| The checks that need it, run here | 63 of 63 and 78 of 78 |

## Faults that the tests found and that were repaired

1. A press on "Tools" could switch the lesson to an unknown view.
2. The Excel course kept the old menu.
3. An error on the dataset page when it was opened without a dataset.
4. The page of the learning paths jumped while loading.
5. Wide formulas on phones could not be reached with the keyboard.
6. A long button stuck out on phones in the Studio.
7. Focus mode could end by itself in some browsers.

## Not tested

Safari, Firefox, real phones and tablets, screen readers, slow networks, SPSS, Stata, Microsoft Excel itself. The two public sites together: this is possible only after both are merged. The connection was tested with both sites on one computer.
