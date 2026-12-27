# Academy roadmap

The nine schools, their names and their order were kept. The plan is public on the site. 9 of 90 lessons are finished, at least one in each school. 81 are planned and are shown as planned.

## Where the subjects of the brief live

| Subject | School |
|---|---|
| Mathematical foundations, linear algebra, calculus | Mathematics and Mathematical Thinking |
| Probability theory, mathematical statistics, advanced inference | Statistics and Probability |
| Research methodology, causal inference, reproducible research | Scientific Research and Causal Inference |
| Econometrics | Applied Scientific Research, with causal methods in Scientific Research |
| Computational methods | Computer Science and Scientific Programming |
| Machine learning | Data Science and Machine Learning |
| Artificial intelligence | Artificial Intelligence and AI Research |
| Data engineering | Data Engineering and AI Systems |
| Scientific communication | The Scientific Mind, Scientific Research |

## Rule for every new lesson

1. Understand: story, everyday example, interactive picture, core idea.
2. Master: definitions, derivation, worked example, code with real output, exercises.
3. Investigate: open data, limits, own study, further reading.

A lesson is only marked as ready when it has all three parts, its numbers are recalculated by `academy-src/tests/maths.py`, its sources are confirmed and the owner has asked for it to be published. The daily job may prepare drafts. It cannot publish.

## Order of work

The order follows the prerequisites in `academy-src/content/curriculum.py`. Suggested next: lessons that the learning paths of 26 December already point to (causal research, mathematics for machine learning, data engineering).

### Mathematics and Mathematical Thinking

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| m1 | Logic: what follows from what | 1 |  | planned |
| m2 | Proof: how to be certain | 1 | m1 | planned |
| m3 | Sets, functions and relations | 1 | m1 | planned |
| m4 | Discrete mathematics | 2 | m2, m3 | planned |
| m5 | Vectors and matrices: moving space | 1 | m3 | planned |
| m6 | Eigenvectors: the directions that survive | 2 | m5 | ready |
| m7 | Singular value decomposition | 3 | m6 | planned |
| m8 | Calculus of one variable | 1 | m3 | planned |
| m9 | Calculus of many variables | 2 | m5, m8 | planned |
| m10 | Differential equations and mathematical models | 3 | m6, m8 | planned |
| m11 | Optimization | 3 | m9 | planned |
| m12 | Information, entropy and KL divergence | 3 | s2, m8 | planned |

### Statistics and Probability

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| s1 | Looking before testing | 1 |  | planned |
| s2 | Probability and Bayes’ theorem | 1 | m3 | planned |
| s3 | Random variables and distributions | 2 | s2, m8 | planned |
| s4 | Large numbers and the bell curve | 2 | s3 | planned |
| s5 | Sampling and estimation | 2 | s4 | planned |
| s6 | Maximum likelihood | 3 | s3, m9 | planned |
| s7 | Hypothesis tests, power and many tests | 2 | s5 | planned |
| s8 | Regression, one family | 3 | s6, m5 | planned |
| s9 | Bias, variance and regularization | 3 | s8, m11 | planned |
| s10 | Bayesian modelling and Monte Carlo | 4 | s6, s2 | planned |
| s11 | Missing data and survival | 4 | s8 | ready |
| s12 | Data in time and space | 4 | s8 | planned |

### Scientific Research and Causal Inference

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| r1 | How science works, and which problems matter | 1 |  | planned |
| r2 | From curiosity to a hypothesis | 1 | r1 | planned |
| r3 | Reviewing what is known | 3 | r2, s7 | planned |
| r4 | Observational design and measurement | 2 | r2, s1 | planned |
| r5 | Experiments | 2 | r4, s7 | planned |
| r6 | Potential outcomes | 3 | r5, s2 | planned |
| r7 | Causal graphs: when controlling makes things worse | 3 | r4, s8 | ready |
| r8 | Matching and propensity scores | 4 | r6, r7 | planned |
| r9 | Accidents that work like experiments | 4 | r7 | planned |
| r10 | Before, after and elsewhere | 4 | r6, s8 | planned |
| r11 | Robust, reproducible, ethical | 3 | r7 | planned |
| r12 | Writing, review and funding | 2 | r2 | planned |

### Computer Science and Scientific Programming

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| c1 | Thinking in steps, with Python | 1 |  | planned |
| c2 | One analysis, six tools | 2 | c1, s1 | planned |
| c3 | SQL and reshaping data | 1 | c1 | ready |
| c4 | Data structures, algorithms and cost | 2 | c1, m4 | planned |
| c5 | Building with objects and functions | 3 | c4 | planned |
| c6 | Numbers inside a machine | 3 | c4, m5 | planned |
| c7 | Showing data honestly | 1 | s1 | planned |
| c8 | The scientist’s workbench | 1 | c1 | planned |
| c9 | Code you can trust | 2 | c8 | planned |
| c10 | Speed: C++, parallel work and measurement | 4 | c4, c6 | planned |

### Data Science and Machine Learning

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| d1 | The whole path of a data project | 1 | s1, c1 | planned |
| d2 | Cleaning and exploring | 1 | d1 | planned |
| d3 | Features and leaks | 2 | d2 | planned |
| d4 | Learning from examples | 3 | d3, s9 | planned |
| d5 | Trees, forests and boosting | 3 | d4 | planned |
| d6 | Support vector machines | 4 | d4, m11 | planned |
| d7 | Finding groups and strangers | 3 | d2, m5 | ready |
| d8 | Fewer dimensions | 3 | m6, s9 | planned |
| d9 | Choosing a model honestly | 3 | d4 | planned |
| d10 | Is it right, and does it know when it is not? | 3 | d9, s2 | planned |
| d11 | Forecasts and recommendations | 3 | d9, s12 | planned |
| d12 | When models meet the world | 4 | d10 | planned |

### Artificial Intelligence and AI Research

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| a1 | Reasoning machines | 2 | c4, m1 | planned |
| a2 | How a network learns | 3 | m9, d4 | planned |
| a3 | How machines see | 3 | a2 | planned |
| a4 | Turning language into numbers | 3 | a2, m5 | planned |
| a5 | Attention: how a word decides where to look | 3 | a4, m5 | ready |
| a6 | Building a language model | 4 | a5, m12 | planned |
| a7 | Making models fit | 4 | a6, m7 | planned |
| a8 | Models that look things up and act | 4 | a6 | planned |
| a9 | Learning by trying, creating from noise | 5 | a2, s10 | planned |
| a10 | Can we trust it? Evaluation, interpretability, safety | 5 | a6, r11 | planned |

### Data Engineering and AI Systems

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| e1 | Tables that do not contradict themselves | 2 | c3 | planned |
| e2 | Inside a database | 3 | e1, c4 | ready |
| e3 | Warehouses, lakes and lakehouses | 3 | e1 | planned |
| e4 | Pipelines | 3 | e3, c9 | planned |
| e5 | One job, a thousand machines | 4 | e2 | planned |
| e6 | Data that never stops | 4 | e5 | planned |
| e7 | Data people can rely on | 3 | e4 | planned |
| e8 | Services, containers, cloud | 3 | c9 | planned |
| e9 | Designing for failure | 4 | e8, e5 | planned |
| e10 | Models in production | 4 | e9, d12 | planned |

### Applied Scientific Research

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| p1 | Climate, environment and energy | 3 | s12, r7 | planned |
| p2 | Health and disease | 3 | r7, s11 | ready |
| p3 | Bioinformatics | 4 | d8, s7 | planned |
| p4 | Economics, policy, finance and business | 3 | r10 | planned |
| p5 | Maps, land and food | 3 | s12 | planned |
| p6 | People and schools | 3 | r6 | planned |

### The Scientific Mind

| No. | Lesson | Level | Needs | Status |
|---|---|---|---|---|
| t1 | Starting from the ground | 1 |  | planned |
| t2 | Doubt as a tool | 1 |  | planned |
| t3 | How we fool ourselves | 1 | t2 | ready |
| t4 | How knowledge changes | 2 | t2 | planned |
| t5 | Having ideas worth testing | 2 | t1 | planned |
| t6 | Explaining, leading, answering for it | 2 | t4 | planned |
