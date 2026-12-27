# Research Lab

| Page | What it does |
|---|---|
| `research/` | The ten datasets and the eleven guided steps. Not changed |
| `research/datasets/` | New. Register of all datasets with source, licence, variables, gaps, checksum |
| `research/reproduce/` | New. A partial reproduction of Bertrand and Mullainathan (2004) |
| Data AI Studio, Datawise Lab, Research | New. Eleven free steps with own variables, method advice, check with a second method, notebook, report, archive |

## The reproduction

Paper: Bertrand M, Mullainathan S (2004), American Economic Review 94(4), 991-1013, doi 10.1257/0002828042002561. Data: `data/episode-26/cv.csv`, OpenIntro, GPL-3, 4,870 rows.

**Partial.** Three of seven rows of Table 1 can be checked: all CVs, women's names, men's names. The other four need the city or the type of job, which the open file does not have. For the three rows, all 21 printed values (two shares, two group sizes, ratio, gap, p-value) are the same after rounding. `plus-src/reproduce.py` stops the build if this ever changes.

Beyond the paper: a permutation test in the browser, a regression with the other columns, and a look at CVs with honours, which is marked as an idea and not a finding.

Observation: for Boston the published table prints shares of 11.63 and 7.76 and a gap of 4.05. The shares give 3.87. The version of 2003 had 11.88 and 7.83, whose gap is 4.05. The page says that the old number *may* have stayed in the table. This is our reading, not a published erratum.

## Adding another paper

Take a paper whose data are open and whose licence allows it. Write the printed numbers with their table into the module, calculate the same numbers from the file, and let the build stop if they differ. Say in the first lines what cannot be compared. Never call something a replication if it uses the same data.
