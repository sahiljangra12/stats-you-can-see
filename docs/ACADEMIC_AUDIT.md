# Academic audit of the 29 episodes

Done on 26 December 2026 by the project itself. This is an internal check and not a peer review.

## Method

1. The text of all 29 lessons was read: Understand, Formula, Research and Check. The answers of the quizzes were included.
2. Statements were compared with textbooks' definitions and with the original papers named in the register.
3. Every number in the new notes was recalculated (`plus-src/tests/check_numbers.py`).
4. All 36 DOIs were looked up at Crossref. Title and year agree. Three are shortened by Crossref, one is the first part of a larger report and is cited as such.
5. The films were not heard again. Their words were read in the captions only where a note needed it.

## Result

71 notes: 12 corrections, 46 conditions, 13 additions. Full list in `ACADEMIC_CORRECTIONS.md`.

The most important corrections:

| Episode | Point |
|---|---|
| 1 | Drawing at random removes bias of the selection, not of people who refuse to answer |
| 11 | The averages need a finite spread. Not every shape works |
| 16 | "Significant" does not mean "probably not luck" |
| 16 | Chance makes groups alike on average, not in every single trial |
| 20 | A fifth reason for a link was missing: the way the cases were selected |
| 21 | 928 children come from 205 families, so the printed standard error is too small |
| 29 | The simple slope of the last neuron holds for cross-entropy with a sigmoid, not for every loss |

The three points that the brief named:

- **Episode 1**: about 10 million questionnaires, about 2.4 million answers, and the four kinds of bias.
- **Episode 12**: independence, t values and degrees of freedom, where the simple interval for a share fails, and the Wilson interval beside it.
- **Episode 15**: 1 − 0.95²⁰ needs independent tests, all without an effect, each at exactly 5%. Bonferroni, Holm and the false discovery rate are explained and can be tried in the Playground.

## Analyses

For each lesson one analysis with real data was written in up to six programs. Python is the reference. R (4.6.0 in WebAssembly) gave the same results for all 29, SQL (SQLite) and spreadsheet formulas (LibreOffice) wherever they apply. SPSS and Stata code was written from the documentation as we know it and **was not run**. The pages say so.

## Open

- The program code printed inside the episodes was run in earlier releases and not again for this one.
- An expert should read the register before it is quoted elsewhere.
